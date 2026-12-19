"""Lazy reading and validation. Lessons: 01.04 (generators), 01.07 (errors), 01.09 (files)."""

from collections.abc import Iterable, Iterator
from pathlib import Path

from device_log_toolkit.models import DeviceLogEvent, RejectedLine


def read_lines(path: Path) -> Iterator[tuple[int, str]]:
    """Yield (line_number, line) pairs, skipping blank lines. Reads lazily; never loads the whole file."""
    with path.open(encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            if line.strip():
                yield line_no, line


def parse(lines: Iterable[tuple[int, str]]) -> Iterator[DeviceLogEvent | RejectedLine]:
    """Turn raw lines into events or rejects. One bad line must never stop the stream.

    TODO:
    - json.loads each line; on JSONDecodeError yield RejectedLine(reason="invalid json: ...")
    - DeviceLogEvent.model_validate(obj); on ValidationError yield a RejectedLine with a short reason
      (e.g. "missing field: level", "bad value for level: 'FATAL'")
    - a non-object JSON value (a list, a number) is a reject too
    """
    raise NotImplementedError
