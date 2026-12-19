import inspect

import pytest

from tool_registry import REGISTRY, TIMINGS, get_device, list_noncompliant, register, retry, timed


def test_timed_preserves_metadata_and_counts_calls() -> None:
    @timed
    def add(a: int, b: int = 1) -> int:
        """Add two numbers."""
        return a + b

    assert add(2, 3) == 5
    assert add(2) == 3
    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."
    # functools.wraps sets __wrapped__, so inspect.signature sees the real parameters
    assert list(inspect.signature(add).parameters) == ["a", "b"]
    stats = TIMINGS[add.__qualname__]
    assert stats.calls == 2 and stats.failures == 0


def test_timed_counts_failures_and_reraises() -> None:
    @timed
    def boom() -> None:
        raise RuntimeError("nope")

    with pytest.raises(RuntimeError, match="nope"):
        boom()
    stats = TIMINGS[boom.__qualname__]
    assert stats.calls == 1 and stats.failures == 1


def test_retry_succeeds_after_transient_failures() -> None:
    calls = {"n": 0}
    sleeps: list[float] = []

    @retry(attempts=3, on=(ConnectionError,), delay_seconds=0.5, sleep=sleeps.append)
    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError("temporary")
        return "ok"

    assert flaky() == "ok"
    assert calls["n"] == 3
    assert sleeps == [0.5, 1.0]  # linear backoff between attempts 1->2 and 2->3


def test_retry_gives_up_and_raises_last_error() -> None:
    @retry(attempts=2, on=(ConnectionError,), sleep=lambda s: None)
    def always_down() -> None:
        raise ConnectionError("down")

    with pytest.raises(ConnectionError, match="down"):
        always_down()


def test_retry_does_not_retry_other_exceptions() -> None:
    calls = {"n": 0}

    @retry(attempts=5, on=(ConnectionError,), sleep=lambda s: None)
    def bad_input() -> None:
        calls["n"] += 1
        raise ValueError("bad input is not transient")

    with pytest.raises(ValueError):
        bad_input()
    assert calls["n"] == 1


def test_retry_rejects_zero_attempts() -> None:
    with pytest.raises(ValueError):
        retry(attempts=0)


def test_register_records_name_doc_and_signature() -> None:
    info = REGISTRY["list_noncompliant"]
    assert info.description.startswith("List IDs of non-compliant devices")
    params = info.signature.parameters
    assert list(params) == ["platform", "limit"]
    assert params["limit"].default == 10
    # register returns the original function, so it still works normally
    assert list_noncompliant() == ["dev-002"]
    assert get_device("dev-001")["platform"] == "ios"


def test_register_rejects_duplicates() -> None:
    def get_device() -> None:  # same name as an already registered tool
        """Duplicate."""

    with pytest.raises(ValueError, match="already registered"):
        register(get_device)
