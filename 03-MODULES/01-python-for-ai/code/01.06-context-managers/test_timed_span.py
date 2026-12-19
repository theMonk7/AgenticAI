import logging
from contextlib import ExitStack, closing, suppress

import pytest

from timed_span import FakeConnection, Stopwatch, timed_span


def test_span_success_logs_info_with_attributes(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO, logger="timed_span")
    with timed_span("summarise", device_id="dev-001") as span:
        span.set("lines", 3)
    assert span.error is None
    assert span.duration_ms is not None and span.duration_ms >= 0
    record = caplog.records[-1]
    assert record.levelno == logging.INFO
    assert "span summarise ok" in record.getMessage()
    assert getattr(record, "device_id") == "dev-001"
    assert getattr(record, "lines") == 3


def test_span_records_error_and_reraises(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO, logger="timed_span")
    with pytest.raises(TimeoutError):
        with timed_span("call_provider") as span:
            raise TimeoutError("provider did not answer")
    assert span.error == "TimeoutError: provider did not answer"
    assert span.duration_ms is not None
    assert caplog.records[-1].levelno == logging.ERROR


def test_stopwatch_does_not_suppress_exceptions() -> None:
    sw = Stopwatch()
    with pytest.raises(ValueError):
        with sw:
            raise ValueError("boom")
    assert sw.elapsed >= 0


def test_exitstack_closes_everything_even_on_error() -> None:
    log: list[str] = []
    with pytest.raises(RuntimeError):
        with ExitStack() as stack:
            conns = [stack.enter_context(closing(FakeConnection(n, log))) for n in ("db", "http", "cache")]
            raise RuntimeError("failed halfway")
    assert all(c.closed for c in conns)
    # closed in reverse order of opening, like nested with-blocks
    assert log == ["open db", "open http", "open cache", "close cache", "close http", "close db"]


def test_suppress_swallows_only_the_named_exception() -> None:
    with suppress(FileNotFoundError):
        raise FileNotFoundError("optional cache file missing")
    with pytest.raises(PermissionError):
        with suppress(FileNotFoundError):
            raise PermissionError("not this one")
