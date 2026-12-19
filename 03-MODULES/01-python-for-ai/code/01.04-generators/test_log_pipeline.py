import json
from collections.abc import Iterator
from pathlib import Path

from log_pipeline import (
    PipelineStats,
    error_batches,
    errors_per_device,
    filter_levels,
    parse_records,
    preview,
)


def write_log(path: Path, errors: int, infos: int, malformed: int) -> None:
    lines: list[str] = []
    for i in range(errors):
        lines.append(json.dumps({"device_id": f"D{i % 3}", "level": "ERROR", "event": "sync_failed"}))
    for _ in range(infos):
        lines.append(json.dumps({"device_id": "D9", "level": "info", "event": "heartbeat"}))
    lines += ["{not json"] * malformed
    lines += ["", "[1, 2]"]  # a blank line and a non-object JSON value
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_batches_of_fifty_with_short_last_batch(tmp_path: Path) -> None:
    log = tmp_path / "logs.jsonl"
    write_log(log, errors=120, infos=30, malformed=4)
    stats = PipelineStats()
    sizes = [len(b) for b in error_batches(log, stats)]
    assert sizes == [50, 50, 20]
    assert stats.parsed == 150
    assert stats.skipped == 5  # 4 malformed + the "[1, 2]" line


def test_level_filter_is_case_insensitive(tmp_path: Path) -> None:
    log = tmp_path / "logs.jsonl"
    write_log(log, errors=2, infos=3, malformed=0)
    stats = PipelineStats()
    infos = [len(b) for b in error_batches(log, stats, size=10, levels=frozenset({"INFO"}))]
    assert infos == [3]


def test_empty_file_gives_no_batches(tmp_path: Path) -> None:
    log = tmp_path / "empty.jsonl"
    log.write_text("", encoding="utf-8")
    assert list(error_batches(log, PipelineStats())) == []


def test_pipeline_is_lazy() -> None:
    pulled = 0

    def source() -> Iterator[str]:
        nonlocal pulled
        for _ in range(10_000):
            pulled += 1
            yield json.dumps({"device_id": "D1", "level": "ERROR"})

    stream = filter_levels(parse_records(source(), PipelineStats()), frozenset({"ERROR"}))
    first_five = [next(stream) for _ in range(5)]
    assert len(first_five) == 5
    assert pulled == 5  # only what was asked for was produced


def test_generators_are_single_use() -> None:
    stream = parse_records(['{"level": "ERROR"}'], PipelineStats())
    assert len(list(stream)) == 1
    assert list(stream) == []  # exhausted: a second pass sees nothing


def test_errors_per_device_and_preview(tmp_path: Path) -> None:
    log = tmp_path / "logs.jsonl"
    write_log(log, errors=6, infos=1, malformed=1)
    records = parse_records(log.read_text(encoding="utf-8").splitlines(), PipelineStats())
    counts = errors_per_device(filter_levels(records, frozenset({"ERROR"})))
    assert counts == {"D0": 2, "D1": 2, "D2": 2}
    assert len(preview(log, n=2)) == 2
