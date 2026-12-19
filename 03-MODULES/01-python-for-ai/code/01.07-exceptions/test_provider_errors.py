import pytest

from provider_errors import (
    AuthError,
    BadRequestError,
    CourseError,
    FakeProviderClient,
    ProviderError,
    RateLimitError,
    ServerError,
    ValidationFailed,
    backoff_seconds,
    call_with_retries,
    from_status,
    should_retry,
    to_observation,
)


@pytest.mark.parametrize(
    ("status", "cls"),
    [(401, AuthError), (403, AuthError), (400, BadRequestError), (404, BadRequestError), (429, RateLimitError), (503, ServerError)],
)
def test_from_status_maps_codes(status: int, cls: type[ProviderError]) -> None:
    err = from_status("openai", status, "boom")
    assert type(err) is cls
    assert err.status == status and err.provider == "openai"
    assert isinstance(err, CourseError)  # everything can be caught with one base class


def test_rate_limit_reads_retry_after_header() -> None:
    err = from_status("gemini", 429, "slow down", {"retry-after": "7", "x-request-id": "req-1"})
    assert isinstance(err, RateLimitError)
    assert err.retry_after == 7.0 and err.request_id == "req-1"
    assert backoff_seconds(err, attempt=1) == 7.0
    assert "request_id=req-1" in str(err)


def test_backoff_is_exponential_and_capped() -> None:
    err = ServerError("down", provider="x")
    assert [backoff_seconds(err, a) for a in (1, 2, 3)] == [0.5, 1.0, 2.0]
    assert backoff_seconds(err, 20) == 30.0


def test_retries_transient_errors_then_succeeds() -> None:
    client = FakeProviderClient("openai", [503, 429, "summary text"])
    sleeps: list[float] = []
    result = call_with_retries(lambda: client.complete("hi"), max_attempts=3, sleep=sleeps.append)
    assert result == "summary text"
    assert client.calls == 3
    assert sleeps == [0.5, 2.0]  # exponential for 503, Retry-After for 429


def test_auth_error_fails_fast_with_note() -> None:
    client = FakeProviderClient("openai", [401, "never reached"])
    with pytest.raises(AuthError) as info:
        call_with_retries(lambda: client.complete("hi"), sleep=lambda s: None)
    assert client.calls == 1
    assert "gave up after attempt 1 of 3" in (info.value.__notes__ or [])


def test_gives_up_after_max_attempts() -> None:
    client = FakeProviderClient("gemini", [500, 500, 500])
    with pytest.raises(ServerError):
        call_with_retries(lambda: client.complete("hi"), max_attempts=3, sleep=lambda s: None)
    assert client.calls == 3


def test_network_error_is_chained() -> None:
    client = FakeProviderClient("openai", [ConnectionResetError("reset by peer")])
    with pytest.raises(ServerError) as info:
        client.complete("hi")
    assert isinstance(info.value.__cause__, ConnectionResetError)


def test_should_retry_ignores_unknown_exceptions() -> None:
    assert should_retry(ValueError("bug"), attempt=1, max_attempts=3) is False
    assert should_retry(ServerError("x", provider="p"), attempt=3, max_attempts=3) is False


def test_to_observation_is_model_safe() -> None:
    obs = to_observation(ValidationFailed("output did not match schema", errors=["priority: invalid value"]))
    assert obs == {
        "ok": False,
        "error_type": "ValidationFailed",
        "message": "output did not match schema",
        "retryable": True,
        "details": ["priority: invalid value"],
    }


def test_exception_group_split_by_type() -> None:
    def call_all() -> None:
        raise ExceptionGroup(
            "2 providers failed",
            [RateLimitError("slow", provider="openai"), AuthError("bad key", provider="gemini")],
        )

    retry_later: list[BaseException] = []
    with pytest.raises(ExceptionGroup) as info:
        try:
            call_all()
        except* RateLimitError as group:
            retry_later.extend(group.exceptions)  # handled; the AuthError still propagates
    assert len(retry_later) == 1
    remaining = info.value.exceptions
    assert len(remaining) == 1 and isinstance(remaining[0], AuthError)
