from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest
from pydantic import ValidationError

from tickets_to_jsonl import (
    RowError,
    Ticket,
    convert,
    read_jsonl,
    to_utc,
    write_jsonl_atomic,
)

SAMPLE = Path(__file__).parent / "sample_tickets.csv"


def test_convert_sample_splits_good_and_bad(tmp_path: Path) -> None:
    out, errors = tmp_path / "tickets.jsonl", tmp_path / "errors.jsonl"
    summary = convert(SAMPLE, out, errors)
    assert (summary.ok, summary.failed) == (6, 2)

    tickets = {t["ticket_id"]: t for t in read_jsonl(out)}
    assert set(tickets) == {"T-1001", "T-1002", "T-1003", "T-1004", "T-1007", "T-1008"}
    # wall-clock times converted to UTC
    expected = {
        "T-1001": datetime(2026, 12, 1, 3, 45, tzinfo=UTC),  # 09:15 IST (+05:30)
        "T-1002": datetime(2026, 12, 1, 14, 40, tzinfo=UTC),  # 14:40 GMT (+00:00 in December)
        "T-1003": datetime(2026, 12, 2, 13, 5, tzinfo=UTC),  # 08:05 EST (-05:00)
        "T-1004": datetime(2026, 12, 2, 5, 0, tzinfo=UTC),  # explicit +05:30 offset wins
    }
    for ticket_id, when in expected.items():
        assert datetime.fromisoformat(str(tickets[ticket_id]["opened_at"])) == when
    # a quoted field containing a comma survives
    assert tickets["T-1007"]["subject"] == "Teams crashes on launch, again"


def test_errors_file_explains_each_rejection_without_pii(tmp_path: Path) -> None:
    out, errors = tmp_path / "tickets.jsonl", tmp_path / "errors.jsonl"
    convert(SAMPLE, out, errors)
    rejected = {e["ticket_id"]: e for e in read_jsonl(errors)}
    assert set(rejected) == {"T-1005", "T-1006"}
    priority_errors, tz_errors = rejected["T-1005"]["errors"], rejected["T-1006"]["errors"]
    assert isinstance(priority_errors, list) and isinstance(tz_errors, list)
    assert any("priority" in msg for msg in priority_errors)
    assert any("timezone" in msg for msg in tz_errors)
    assert rejected["T-1005"]["line"] == 6  # header is line 1
    assert "example.com" not in errors.read_text(encoding="utf-8")


def test_to_utc_handles_daylight_saving() -> None:
    # London is UTC+1 in July (BST) and UTC+0 in December (GMT)
    assert to_utc("2026-07-01 09:00", "Europe/London") == datetime(2026, 7, 1, 8, 0, tzinfo=UTC)
    assert to_utc("2026-12-01 09:00", "Europe/London") == datetime(2026, 12, 1, 9, 0, tzinfo=UTC)


@pytest.mark.parametrize(("value", "tz"), [("yesterday", "UTC"), ("2026-12-01 09:00", "Mars/Olympus")])
def test_to_utc_rejects_bad_input(value: str, tz: str) -> None:
    with pytest.raises(RowError):
        to_utc(value, tz)


def test_ticket_rejects_naive_datetime_and_unknown_fields() -> None:
    base = {
        "ticket_id": "T-0001",
        "priority": "low",
        "device_id": "dev-001",
        "requester_email": "a@example.com",
        "subject": "x",
    }
    with pytest.raises(ValidationError):
        Ticket.model_validate({**base, "opened_at": datetime(2026, 12, 1, 9, 0)})  # no tzinfo
    with pytest.raises(ValidationError):
        Ticket.model_validate({**base, "opened_at": datetime(2026, 12, 1, tzinfo=UTC), "site": "x"})  # extra field


def test_atomic_write_keeps_old_file_when_writing_fails(tmp_path: Path) -> None:
    target = tmp_path / "data.jsonl"
    target.write_text('{"old": true}\n', encoding="utf-8")

    def lines_that_fail() -> Iterator[str]:
        yield '{"new": 1}'
        raise RuntimeError("disk full halfway")

    with pytest.raises(RuntimeError):
        write_jsonl_atomic(target, lines_that_fail())
    assert target.read_text(encoding="utf-8") == '{"old": true}\n'
    assert [p.name for p in tmp_path.iterdir()] == ["data.jsonl"]  # temp file cleaned up


def test_atomic_write_replaces_file_on_success(tmp_path: Path) -> None:
    target = tmp_path / "nested" / "data.jsonl"
    assert write_jsonl_atomic(target, ['{"a": 1}', '{"a": 2}']) == 2
    assert list(read_jsonl(target)) == [{"a": 1}, {"a": 2}]
