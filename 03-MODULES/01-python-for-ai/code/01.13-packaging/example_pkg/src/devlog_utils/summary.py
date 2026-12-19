"""Parse lines like:  2026-12-01T10:00:00Z ERROR device=IPAD-0042 reason=cert_expired"""

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field


@dataclass
class LogSummary:
    lines: int = 0
    levels: Counter[str] = field(default_factory=Counter)
    reasons: Counter[str] = field(default_factory=Counter)
    skipped: int = 0


def summarize(lines: Iterable[str]) -> LogSummary:
    summary = LogSummary()
    for raw in lines:
        parts = raw.split()
        if len(parts) < 3:
            summary.skipped += 1
            continue
        summary.lines += 1
        summary.levels[parts[1].upper()] += 1
        fields = dict(p.split("=", 1) for p in parts[2:] if "=" in p)
        if "reason" in fields:
            summary.reasons[fields["reason"]] += 1
    return summary
