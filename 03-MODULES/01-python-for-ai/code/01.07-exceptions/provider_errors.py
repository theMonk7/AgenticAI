"""01.07 worked example: an error taxonomy for calling unreliable things (LLM providers, APIs, tools).

Run the tests:
    uv run pytest 03-MODULES/01-python-for-ai/code/01.07-exceptions
"""

import time
from collections.abc import Callable, Mapping
from typing import ClassVar


# ---------------------------------------------------------------------------
# 1. The hierarchy. One base class per "who's at fault", subclasses per action.
#    Callers can catch broadly (CourseError) or precisely (RateLimitError).
# ---------------------------------------------------------------------------


class CourseError(Exception):
    """Base class for every error raised by our own code."""

    retryable: ClassVar[bool] = False


class ProviderError(CourseError):
    """A call to an external provider failed. Carries the context you need to debug it."""

    def __init__(
        self,
        message: str,
        *,
        provider: str,
        status: int | None = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(message)
        self.provider = provider
        self.status = status
        self.request_id = request_id

    def __str__(self) -> str:
        parts = [super().__str__(), f"provider={self.provider}"]
        if self.status is not None:
            parts.append(f"status={self.status}")
        if self.request_id:
            parts.append(f"request_id={self.request_id}")
        return " | ".join(parts)


class AuthError(ProviderError):
    """401/403: wrong, expired or unauthorised key. Retrying won't help."""


class BadRequestError(ProviderError):
    """400/404/422: our request is wrong (bad model ID, bad arguments). Fix the code, don't retry."""


class RateLimitError(ProviderError):
    """429: too many requests or out of quota. Retry after a pause."""

    retryable = True

    def __init__(
        self,
        message: str,
        *,
        provider: str,
        status: int | None = None,
        request_id: str | None = None,
        retry_after: float | None = None,
    ) -> None:
        super().__init__(message, provider=provider, status=status, request_id=request_id)
        self.retry_after = retry_after  # seconds the provider asked us to wait, if it said


class ServerError(ProviderError):
    """5xx or network failure on their side. Usually transient."""

    retryable = True


class ValidationFailed(CourseError):
    """The provider answered, but the output didn't match our schema (e.g. invalid JSON).

    Retryable in a different way: ask again with the validation errors (a "repair" prompt, module 07).
    """

    retryable = True

    def __init__(self, message: str, *, errors: list[str]) -> None:
        super().__init__(message)
        self.errors = errors


# ---------------------------------------------------------------------------
# 2. Translate low-level failures into our taxonomy at the boundary.
# ---------------------------------------------------------------------------


def from_status(provider: str, status: int, message: str, headers: Mapping[str, str] | None = None) -> ProviderError:
    """Map an HTTP status code to the right exception class (doesn't raise; returns it)."""
    headers = headers or {}
    request_id = headers.get("x-request-id")
    if status in (401, 403):
        return AuthError(message, provider=provider, status=status, request_id=request_id)
    if status == 429:
        raw = headers.get("retry-after")
        retry_after = float(raw) if raw and raw.replace(".", "", 1).isdigit() else None
        return RateLimitError(message, provider=provider, status=status, request_id=request_id, retry_after=retry_after)
    if status >= 500:
        return ServerError(message, provider=provider, status=status, request_id=request_id)
    return BadRequestError(message, provider=provider, status=status, request_id=request_id)


class FakeProviderClient:
    """Simulates a provider: each call pops the next scripted outcome.

    An int is an HTTP status to fail with, an Exception is raised as a network error,
    anything else is returned as the successful result.
    """

    def __init__(self, provider: str, script: list[object]) -> None:
        self.provider = provider
        self._script = list(script)
        self.calls = 0

    def complete(self, prompt: str) -> str:
        self.calls += 1
        outcome = self._script.pop(0)
        if isinstance(outcome, int):
            raise from_status(self.provider, outcome, f"HTTP {outcome}", {"retry-after": "2"} if outcome == 429 else None)
        if isinstance(outcome, OSError):
            # Chain: keep the original network error as __cause__ for debugging.
            raise ServerError("network failure", provider=self.provider) from outcome
        return str(outcome)


# ---------------------------------------------------------------------------
# 3. Decide: retry, or fail fast?
# ---------------------------------------------------------------------------


def should_retry(exc: BaseException, attempt: int, max_attempts: int) -> bool:
    """Retry only errors that are marked retryable, and only while attempts remain."""
    return isinstance(exc, CourseError) and exc.retryable and attempt < max_attempts


def backoff_seconds(exc: BaseException, attempt: int, base: float = 0.5, cap: float = 30.0) -> float:
    """Honour Retry-After when the provider sends it, otherwise exponential backoff."""
    if isinstance(exc, RateLimitError) and exc.retry_after is not None:
        return min(exc.retry_after, cap)
    return min(base * 2 ** (attempt - 1), cap)


def call_with_retries(
    fn: Callable[[], str],
    *,
    max_attempts: int = 3,
    sleep: Callable[[float], None] = time.sleep,
) -> str:
    """Run fn, retrying retryable CourseErrors. Non-retryable errors surface immediately."""
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except CourseError as exc:
            if not should_retry(exc, attempt, max_attempts):
                exc.add_note(f"gave up after attempt {attempt} of {max_attempts}")
                raise
            sleep(backoff_seconds(exc, attempt))
    raise AssertionError("unreachable")


# ---------------------------------------------------------------------------
# 4. Errors as data: what an agent should send back to the model instead of crashing.
# ---------------------------------------------------------------------------


def to_observation(exc: BaseException) -> dict[str, object]:
    """Convert an exception into a structured, model-readable tool result.

    Never include secrets, stack traces or raw request bodies: the model (and logs) will see this.
    """
    observation: dict[str, object] = {
        "ok": False,
        "error_type": type(exc).__name__,
        "message": str(exc.args[0]) if exc.args else type(exc).__name__,
        "retryable": isinstance(exc, CourseError) and exc.retryable,
    }
    if isinstance(exc, ValidationFailed):
        observation["details"] = exc.errors
    return observation
