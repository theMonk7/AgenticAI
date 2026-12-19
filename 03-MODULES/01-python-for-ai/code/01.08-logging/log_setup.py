"""01.08 worked example: structured JSON logging with run IDs and secret/PII redaction.

Run the tests:
    uv run pytest 03-MODULES/01-python-for-ai/code/01.08-logging

Use in an application entry point (once, at startup):
    configure_logging("INFO")                      # JSON to stderr
    configure_logging("DEBUG", json_format=False)  # readable text while developing
"""

import json
import logging
import re
import sys
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import TextIO

# The current agent run / request ID. ContextVar keeps a separate value per thread and per asyncio task,
# so concurrent runs don't overwrite each other's IDs (a global variable would).
run_id_var: ContextVar[str | None] = ContextVar("run_id", default=None)

# Attributes every LogRecord has. Anything else on a record came from `extra={...}` (or our filters).
_STANDARD_ATTRS: frozenset[str] = frozenset(
    vars(logging.LogRecord("x", logging.INFO, "x", 0, "x", None, None))
) | {"message", "asctime"}

# Patterns for things that must never reach a log line. Extend this list for your own systems.
_REDACTIONS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"), "[REDACTED_KEY]"),  # OpenAI-style keys (sk-..., sk-proj-...)
    (re.compile(r"\bAIza[0-9A-Za-z_-]{30,}"), "[REDACTED_KEY]"),  # Google API keys
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"), "[REDACTED_KEY]"),  # GitHub tokens
    (re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{8,}"), "Bearer [REDACTED]"),  # Authorization headers
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[REDACTED_EMAIL]"),  # email addresses
]


def redact(text: str) -> str:
    """Replace secrets and email addresses in `text`."""
    for pattern, replacement in _REDACTIONS:
        text = pattern.sub(replacement, text)
    return text


class ContextFilter(logging.Filter):
    """Copy the current run ID onto every record that passes through the handler."""

    def filter(self, record: logging.LogRecord) -> bool:
        setattr(record, "run_id", run_id_var.get())  # setattr: LogRecord doesn't declare this attribute
        return True  # filters can also DROP records by returning False; this one only enriches


class RedactingFilter(logging.Filter):
    """Redact the formatted message and any string `extra` fields before formatting."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = redact(record.getMessage())  # merge msg % args first, then redact the result
        record.args = None  # args are already merged into msg
        for key, value in list(vars(record).items()):
            if key not in _STANDARD_ATTRS and isinstance(value, str):
                setattr(record, key, redact(value))
        return True


class JsonFormatter(logging.Formatter):
    """One JSON object per line: easy to search, filter and ship to a log backend."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, object] = {
            "ts": datetime.fromtimestamp(record.created, tz=UTC).isoformat(timespec="milliseconds"),
            "level": record.levelname,
            "logger": record.name,
            "msg": record.getMessage(),
        }
        for key, value in vars(record).items():
            if key not in _STANDARD_ATTRS:
                payload[key] = value  # extra fields and run_id become top-level keys
        if record.exc_info:
            payload["exc"] = redact(self.formatException(record.exc_info))
        return json.dumps(payload, default=str, ensure_ascii=False)


class CourseHandler(logging.StreamHandler):
    """A StreamHandler subclass so configure_logging can find and replace its own handlers."""


def configure_logging(
    level: str | int = "INFO",
    *,
    json_format: bool = True,
    stream: TextIO | None = None,
    logger_name: str | None = None,
) -> logging.Handler:
    """Configure logging for an APPLICATION. Libraries should never call this.

    logger_name=None configures the root logger (normal use). Tests pass a name to stay isolated.
    Calling it twice replaces the previous handler instead of duplicating every line.
    """
    handler = CourseHandler(stream or sys.stderr)
    handler.setFormatter(
        JsonFormatter() if json_format else logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    )
    # Filters on the HANDLER see records from every child logger. Filters on a logger would not
    # see records that propagate up from child loggers, so redaction would silently be skipped.
    handler.addFilter(ContextFilter())
    handler.addFilter(RedactingFilter())

    target = logging.getLogger(logger_name)
    for old in [h for h in target.handlers if isinstance(h, CourseHandler)]:
        target.removeHandler(old)
    target.addHandler(handler)
    target.setLevel(level)
    if logger_name is not None:
        target.propagate = False  # isolated logger: don't also print through the root logger
    return handler
