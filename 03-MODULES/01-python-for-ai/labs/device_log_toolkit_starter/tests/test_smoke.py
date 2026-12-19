"""Smoke tests that pass on the untouched starter. Add real tests next to these as you implement each part."""

from pathlib import Path

import pytest

from device_log_toolkit import __version__
from device_log_toolkit.cli import main
from device_log_toolkit.ingest import read_lines


def test_version_is_set() -> None:
    assert __version__ == "0.1.0"


def test_missing_file_returns_exit_code_2(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(tmp_path / "nope.jsonl")]) == 2
    assert "does not exist" in capsys.readouterr().err


def test_read_lines_skips_blanks_and_numbers_lines(tmp_path: Path) -> None:
    log = tmp_path / "logs.jsonl"
    log.write_text('{"a": 1}\n\n{"b": 2}\n', encoding="utf-8")
    assert [n for n, _ in read_lines(log)] == [1, 3]


# TODO (examples of tests to add):
# - parse() turns invalid JSON, a missing field and an unknown level into RejectedLine with clear reasons
# - normalise_reason() examples from summary.py
# - summarise() gives exact counts for a small fixture
# - main([... , "--json"]) output validates against your Report model
