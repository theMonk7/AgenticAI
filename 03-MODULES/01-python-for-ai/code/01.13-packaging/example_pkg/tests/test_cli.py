"""Run from inside example_pkg:  uv run pytest
(uv builds and installs devlog_utils into example_pkg/.venv in editable mode first.)"""

from pathlib import Path

import pytest

from devlog_utils import summarize
from devlog_utils.cli import main

LOG = """\
2026-12-01T10:00:00Z ERROR device=IPAD-0042 reason=cert_expired
2026-12-01T10:01:00Z INFO device=IPAD-0042 reason=checkin
2026-12-01T10:02:00Z error device=MAC-0007 reason=cert_expired
garbage
2026-12-01T10:03:00Z WARNING device=WIN-0003 reason=low_disk
"""


def test_summarize_counts_levels_and_reasons() -> None:
    s = summarize(LOG.splitlines())
    assert s.lines == 4 and s.skipped == 1
    assert s.levels["ERROR"] == 2  # case-normalized
    assert s.reasons.most_common(1) == [("cert_expired", 2)]


def test_cli_prints_summary(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    log_file = tmp_path / "device.log"
    log_file.write_text(LOG, encoding="utf-8")
    assert main([str(log_file), "--top", "1"]) == 0
    out = capsys.readouterr().out
    assert "lines: 4  skipped: 1" in out
    assert "reason cert_expired: 2" in out


def test_cli_missing_file_returns_2(tmp_path: Path) -> None:
    assert main([str(tmp_path / "nope.log")]) == 2
