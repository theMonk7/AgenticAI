"""01.06 worked example: context managers for timing, tracing-style spans and cleanup.

Run the tests:
    uv run pytest 03-MODULES/01-python-for-ai/code/01.06-context-managers
"""

import logging
import time
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from types import TracebackType

logger = logging.getLogger(__name__)


@dataclass
class Span:
    """What happened inside one `with timed_span(...)` block."""

    name: str
    attributes: dict[str, object] = field(default_factory=dict)
    duration_ms: float | None = None
    error: str | None = None

    def set(self, key: str, value: object) -> None:
        """Attach a fact discovered inside the block (e.g. token counts, row counts)."""
        self.attributes[key] = value


@contextmanager
def timed_span(name: str, **attributes: object) -> Iterator[Span]:
    """Time a block of code and log the result, success or failure.

        with timed_span("summarise_logs", device_id="dev-001") as span:
            ...
            span.set("lines", 412)

    The exception (if any) is recorded and then RE-RAISED: a span observes, it never hides errors.
    """
    span = Span(name=name, attributes=dict(attributes))
    start = time.perf_counter()
    try:
        yield span  # the body of the `with` block runs here
    except Exception as exc:
        span.error = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        span.duration_ms = (time.perf_counter() - start) * 1000
        extra = {"span": name, "duration_ms": round(span.duration_ms, 2), **span.attributes}
        if span.error is None:
            logger.info("span %s ok in %.1f ms", name, span.duration_ms, extra=extra)
        else:
            logger.error("span %s failed after %.1f ms: %s", name, span.duration_ms, span.error, extra=extra)


class Stopwatch:
    """The same idea written as a class, to show the protocol that `with` uses.

        with Stopwatch() as sw:
            work()
        print(sw.elapsed)
    """

    def __init__(self) -> None:
        self.elapsed: float = 0.0
        self._start: float | None = None

    def __enter__(self) -> "Stopwatch":
        self._start = time.perf_counter()
        return self  # this is what `as sw` receives

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        assert self._start is not None
        self.elapsed = time.perf_counter() - self._start
        return False  # False (or None) = don't suppress exceptions; True would swallow them


class FakeConnection:
    """Stands in for an HTTP client or DB session that must always be closed."""

    def __init__(self, name: str, opened: list[str]) -> None:
        self.name = name
        self._log = opened
        self.closed = False
        self._log.append(f"open {name}")

    def close(self) -> None:
        self.closed = True
        self._log.append(f"close {self.name}")
