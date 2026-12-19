"""01.05 worked example: decorators that keep signatures, take arguments, and register functions.

Run the tests:
    uv run pytest 03-MODULES/01-python-for-ai/code/01.05-decorators
"""

import functools
import inspect
import time
from collections.abc import Callable
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# 1. A plain decorator, typed with ParamSpec (PEP 612) using PEP 695 syntax.
#    [**P, R] means "whatever parameters fn takes (P) and whatever it returns (R)".
#    The wrapper promises the exact same signature, so type checkers and editors
#    still see the real parameters of the decorated function.
# ---------------------------------------------------------------------------


@dataclass
class CallStats:
    calls: int = 0
    failures: int = 0
    total_seconds: float = 0.0


TIMINGS: dict[str, CallStats] = {}


def timed[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Record call count, failures and total wall time for `fn` in TIMINGS."""
    # getattr: a Callable type doesn't promise __qualname__ (a functools.partial has none), so ask defensively
    stats = TIMINGS.setdefault(getattr(fn, "__qualname__", repr(fn)), CallStats())

    @functools.wraps(fn)  # copies __name__, __doc__, __qualname__, __module__, __wrapped__
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        except Exception:
            stats.failures += 1
            raise  # never swallow: the decorator observes, it doesn't decide
        finally:
            stats.calls += 1
            stats.total_seconds += time.perf_counter() - start

    return wrapper


# ---------------------------------------------------------------------------
# 2. A decorator WITH arguments: three levels.
#    retry(...)            -> returns a decorator
#    decorator(fn)         -> returns a wrapper
#    wrapper(*args, ...)   -> runs fn with retries
# ---------------------------------------------------------------------------


def retry[**P, R](
    *,
    attempts: int = 3,
    on: tuple[type[Exception], ...] = (Exception,),
    delay_seconds: float = 0.0,
    sleep: Callable[[float], None] = time.sleep,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Retry the decorated function when it raises one of `on`.

    `sleep` is injectable so tests don't actually wait.
    """
    if attempts < 1:
        raise ValueError("attempts must be >= 1")

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except on:
                    if attempt == attempts:
                        raise  # out of attempts: let the caller see the real error
                    sleep(delay_seconds * attempt)  # simple linear backoff
            raise AssertionError("unreachable")  # keeps type checkers happy

        return wrapper

    return decorator


# ---------------------------------------------------------------------------
# 3. Registration: a decorator that does NOT wrap. It records metadata and
#    returns the original function unchanged. This is the core idea behind
#    @tool in agent frameworks (the full schema version is lab 01.L2).
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ToolInfo:
    name: str
    description: str
    signature: inspect.Signature
    func: Callable[..., object]


REGISTRY: dict[str, ToolInfo] = {}


def register[F: Callable[..., object]](fn: F) -> F:
    """Add `fn` to REGISTRY under its name. Returns fn itself, so calling it is unaffected."""
    name = getattr(fn, "__name__", repr(fn))
    if name in REGISTRY:
        raise ValueError(f"a tool named {name!r} is already registered")
    REGISTRY[name] = ToolInfo(
        name=name,
        description=inspect.getdoc(fn) or "",
        signature=inspect.signature(fn),
        func=fn,
    )
    return fn


# Example tools (synthetic MDM data) ----------------------------------------

_DEVICES = {"dev-001": {"platform": "ios", "compliant": True}, "dev-002": {"platform": "android", "compliant": False}}


@register
@timed
def get_device(device_id: str) -> dict[str, object]:
    """Look up one managed device by its ID."""
    if device_id not in _DEVICES:
        raise KeyError(device_id)
    return {"device_id": device_id, **_DEVICES[device_id]}


@register
def list_noncompliant(platform: str | None = None, limit: int = 10) -> list[str]:
    """List IDs of non-compliant devices, optionally for one platform."""
    ids = [d for d, info in _DEVICES.items() if not info["compliant"] and (platform is None or info["platform"] == platform)]
    return ids[:limit]
