"""01.09 worked example: CSV of support tickets -> validated JSONL with UTC timestamps.

Needs pydantic:  uv add pydantic
Run:
    uv run python 03-MODULES/01-python-for-ai/code/01.09-files-json/tickets_to_jsonl.py
Tests:
    uv run pytest 03-MODULES/01-python-for-ai/code/01.09-files-json
"""

import csv
import json
import os
import tempfile
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Annotated, Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, ValidationError

HERE = Path(__file__).parent


class Ticket(BaseModel):
    """The contract for one ticket in our JSONL dataset."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    ticket_id: Annotated[str, Field(pattern=r"^T-\d{4}$")]
    opened_at: AwareDatetime  # rejects naive datetimes: every timestamp must say which zone it's in
    priority: Literal["low", "medium", "high", "urgent"]
    device_id: Annotated[str, Field(pattern=r"^dev-\d{3,}$")]
    requester_email: Annotated[str, Field(pattern=r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")]
    subject: Annotated[str, Field(min_length=1, max_length=200)]


@dataclass
class ConvertSummary:
    ok: int = 0
    failed: int = 0


class RowError(ValueError):
    """A CSV row we couldn't turn into a Ticket."""


def to_utc(local: str, tz_name: str) -> datetime:
    """Parse '2026-12-01 09:15' as wall-clock time in tz_name and convert to UTC.

    If the string already has an offset ('...+05:30'), that offset wins and tz_name is ignored.
    """
    try:
        dt = datetime.fromisoformat(local.strip())
    except ValueError as exc:
        raise RowError(f"opened_at {local!r} is not an ISO date/time") from exc
    if dt.tzinfo is None:
        try:
            dt = dt.replace(tzinfo=ZoneInfo(tz_name.strip()))  # attach the site's zone (handles DST)
        except (ZoneInfoNotFoundError, ValueError) as exc:
            raise RowError(f"unknown timezone {tz_name!r}") from exc
    return dt.astimezone(UTC)  # store and compare in UTC; convert to local only for display


def parse_row(row: dict[str, str]) -> Ticket:
    """Turn one CSV row into a validated Ticket, or raise RowError / ValidationError."""
    opened_at = to_utc(row.get("opened_at", ""), row.get("site_tz", ""))
    return Ticket.model_validate(
        {
            "ticket_id": row.get("ticket_id"),
            "opened_at": opened_at,
            "priority": row.get("priority"),
            "device_id": row.get("device_id"),
            "requester_email": row.get("requester_email"),
            "subject": row.get("subject"),
        }
    )


def iter_rows(csv_path: Path) -> Iterator[tuple[int, dict[str, str]]]:
    """Yield (line_number, row) lazily. newline='' is what the csv module expects."""
    with csv_path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield reader.line_num, row  # line_num is correct even when a quoted field spans lines


def error_messages(exc: Exception) -> list[str]:
    """Short, PII-free descriptions of what was wrong with a row."""
    if isinstance(exc, ValidationError):
        return [f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in exc.errors()]
    return [str(exc)]


def write_jsonl_atomic(path: Path, lines: Iterable[str]) -> int:
    """Write lines to path atomically: readers see the old file or the complete new one, never half.

    The temp file is created in the SAME directory so os.replace is a rename, not a cross-disk copy.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    count = 0
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            for line in lines:
                f.write(line + "\n")
                count += 1
        os.replace(tmp_name, path)  # atomic on the same filesystem
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
    return count


def convert(csv_path: Path, out_path: Path, errors_path: Path) -> ConvertSummary:
    """Validate every row; good rows go to out_path, bad rows (with reasons) to errors_path."""
    good: list[str] = []
    bad: list[str] = []
    for line_no, row in iter_rows(csv_path):
        try:
            ticket = parse_row(row)
        except (RowError, ValidationError) as exc:
            # Keep the ID and line so a human can fix the source; don't copy the whole row (it has PII).
            bad.append(json.dumps({"line": line_no, "ticket_id": row.get("ticket_id"), "errors": error_messages(exc)}))
            continue
        good.append(ticket.model_dump_json())  # datetimes become ISO 8601 strings, UTC shown as 'Z'
    write_jsonl_atomic(out_path, good)
    write_jsonl_atomic(errors_path, bad)
    return ConvertSummary(ok=len(good), failed=len(bad))


def read_jsonl(path: Path) -> Iterator[dict[str, object]]:
    """Stream a JSONL file one record at a time (constant memory, any file size)."""
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


if __name__ == "__main__":
    out_dir = HERE / "out"
    summary = convert(HERE / "sample_tickets.csv", out_dir / "tickets.jsonl", out_dir / "tickets.errors.jsonl")
    print(f"{summary.ok} valid, {summary.failed} rejected -> {out_dir}")
