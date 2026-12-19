"""Aggregation. Lessons: 01.11 (Counter, defaultdict), 01.01 (types)."""

import re
from collections.abc import Iterable

from device_log_toolkit.models import DeviceLogEvent, RejectedLine


def normalise_reason(message: str) -> str:
    """Collapse variable parts so similar failures group together.

    Examples (write these as tests first):
        "App Teams install failed: error 1603"       -> "app install failed"
        "OS version 17.1 below minimum 18.0"         -> "os version below minimum"
        "Check-in failed: HTTP 503"                  -> "check-in failed"
    TODO: implement with a few regular expressions or rules; keep it simple and tested.
    """
    _ = re  # remove once you use it
    raise NotImplementedError


def summarise(items: Iterable[DeviceLogEvent | RejectedLine]) -> dict[str, object]:
    """Consume the stream once and build the summary.

    TODO: return (or better, build a Report model from models.py) with:
    - lines_read, rejected, rejects_by_reason
    - events_per_level, events_per_platform
    - errors_per_device (top 10), top_failure_reasons (top 10, using normalise_reason on ERROR messages)
    Hint: Counter.most_common(n).
    """
    raise NotImplementedError
