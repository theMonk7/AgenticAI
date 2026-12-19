"""01.04 · A lazy generator pipeline over a large JSONL device-log file.

Make sample data:  uv run python 03-MODULES/01-python-for-ai/data/make_device_logs.py
Run the demo:      uv run python 03-MODULES/01-python-for-ai/code/01.04-generators/log_pipeline.py [path]
Run the tests:     uv run pytest 03-MODULES/01-python-for-ai/code/01.04-generators

Each stage takes an iterable and returns an iterator. Nothing runs until something
pulls from the end of the chain, and only one line is in memory at a time.
"""

import json
import sys
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import batched, islice
from pathlib import Path
from typing import Any

type LogRecord = dict[str, Any]

DEFAULT_LOG = Path(__file__).resolve().parents[2] / "data" / "device_logs.jsonl"


@dataclass
class PipelineStats:
    """Counters the stages update as data flows through, so you can report what was skipped."""

    lines: int = 0
    parsed: int = 0
    skipped: int = 0


def read_lines(path: Path) -> Iterator[str]:
    """Stage 1: yield lines one at a time. The `with` keeps the file open only while we iterate,
    and closes it when the generator finishes or is closed early (or garbage-collected)."""
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            yield line.rstrip("\n")


def parse_records(lines: Iterable[str], stats: PipelineStats) -> Iterator[LogRecord]:
    """Stage 2: JSON-decode each line; skip blanks and malformed lines instead of crashing."""
    for line in lines:
        stats.lines += 1
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            stats.skipped += 1
            continue
        if not isinstance(record, dict):  # valid JSON but not an object, e.g. "[1, 2]"
            stats.skipped += 1
            continue
        stats.parsed += 1
        yield record


def filter_levels(records: Iterable[LogRecord], levels: frozenset[str]) -> Iterator[LogRecord]:
    """Stage 3: keep only the levels we care about. A generator expression would also work here."""
    return (r for r in records if str(r.get("level", "")).upper() in levels)


def error_batches(
    path: Path,
    stats: PipelineStats,
    size: int = 50,
    levels: frozenset[str] = frozenset({"ERROR"}),
) -> Iterator[tuple[LogRecord, ...]]:
    """The composed pipeline: lines -> records -> filtered -> batches of `size`.

    itertools.batched (3.12+) yields tuples; the last batch may be shorter.
    """
    records = parse_records(read_lines(path), stats)
    yield from batched(filter_levels(records, levels), size)


def errors_per_device(records: Iterable[LogRecord]) -> Counter[str]:
    """A terminal stage: consumes the stream and returns a small summary."""
    return Counter(str(r.get("device_id", "unknown")) for r in records)


def preview(path: Path, n: int = 3) -> list[LogRecord]:
    """islice takes the first n items lazily; the rest of the file is never read."""
    return list(islice(parse_records(read_lines(path), PipelineStats()), n))


if __name__ == "__main__":
    log_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_LOG
    if not log_path.exists():
        raise SystemExit(f"{log_path} not found. Generate it with data/make_device_logs.py first.")
    stats = PipelineStats()
    batch_sizes = [len(batch) for batch in error_batches(log_path, stats)]
    print(f"{len(batch_sizes)} batches of errors, last batch {batch_sizes[-1] if batch_sizes else 0} items")
    print(f"lines={stats.lines} parsed={stats.parsed} skipped={stats.skipped}")
    error_stream = filter_levels(parse_records(read_lines(log_path), PipelineStats()), frozenset({"ERROR"}))
    print("top devices by errors:", errors_per_device(error_stream).most_common(5))
