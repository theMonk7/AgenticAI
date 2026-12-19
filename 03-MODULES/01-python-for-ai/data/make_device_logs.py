"""Generate a synthetic MDM device-log file (JSONL) for Module 01 lessons and labs.

    uv run python 03-MODULES/01-python-for-ai/data/make_device_logs.py
    uv run python 03-MODULES/01-python-for-ai/data/make_device_logs.py --lines 200000 --seed 7
    uv run python 03-MODULES/01-python-for-ai/data/make_device_logs.py --help

Each valid line is one JSON object:
    {"ts": "2026-12-01T08:15:02Z", "device_id": "DEV-00042", "platform": "ios",
     "level": "ERROR", "event": "compliance_check", "message": "OS version 17.1 below minimum 18.0"}

About 2% of lines are deliberately broken so your code has to cope with real-world mess:
truncated JSON, missing fields, an unknown level, an unparseable timestamp, or a non-object line.
The output is deterministic for a given --seed, so tests and lesson outputs are reproducible.
All data is synthetic. No real devices, people or companies.
"""

from __future__ import annotations

import argparse
import json
import random
from datetime import UTC, datetime, timedelta
from pathlib import Path

PLATFORMS = ["ios", "android", "windows", "macos"]
LEVEL_WEIGHTS = {"DEBUG": 30, "INFO": 50, "WARN": 13, "ERROR": 7}

# event -> message templates per level ({v} values are filled in below)
EVENTS: dict[str, dict[str, list[str]]] = {
    "enrollment": {
        "INFO": ["Device enrolled by user {user}", "Enrollment profile installed"],
        "WARN": ["Enrollment retried after network timeout"],
        "ERROR": ["Enrollment failed: certificate expired", "Enrollment failed: user not licensed"],
    },
    "compliance_check": {
        "INFO": ["Device compliant", "Compliance policy {policy} evaluated: pass"],
        "WARN": ["Passcode will expire in {days} days"],
        "ERROR": ["OS version {os} below minimum {min_os}", "Device encryption disabled", "Jailbreak/root detected"],
    },
    "app_install": {
        "INFO": ["App {app} installed", "App {app} updated to {ver}"],
        "WARN": ["App {app} install deferred: low storage"],
        "ERROR": ["App {app} install failed: error {code}"],
    },
    "checkin": {
        "DEBUG": ["Heartbeat ok", "Check-in latency {ms} ms"],
        "INFO": ["Device checked in"],
        "WARN": ["Device has not checked in for {days} days"],
        "ERROR": ["Check-in failed: HTTP {http}"],
    },
    "profile_push": {
        "INFO": ["Profile {policy} pushed"],
        "ERROR": ["Profile {policy} push failed: {reason}"],
    },
}
APPS = ["Teams", "Outlook", "Workspace", "VPN Client", "Authenticator", "Slack"]
POLICIES = ["baseline-2026", "byod-light", "kiosk-lockdown", "exec-strict"]
REASONS = ["device offline", "payload rejected", "MDM channel timeout"]


def _fill(template: str, rnd: random.Random, platform: str) -> str:
    os_versions = {"ios": "17.1", "android": "13", "windows": "10.0.19044", "macos": "14.2"}
    min_os = {"ios": "18.0", "android": "14", "windows": "10.0.22631", "macos": "15.0"}
    return template.format(
        user=f"user{rnd.randint(1, 400):03d}",
        policy=rnd.choice(POLICIES),
        days=rnd.randint(1, 30),
        os=os_versions[platform],
        min_os=min_os[platform],
        app=rnd.choice(APPS),
        ver=f"{rnd.randint(1, 9)}.{rnd.randint(0, 20)}",
        code=rnd.choice([1603, 0x87D1041C, 412, 500]),
        ms=rnd.randint(40, 2400),
        http=rnd.choice([401, 403, 500, 503]),
        reason=rnd.choice(REASONS),
    )


def make_record(rnd: random.Random, ts: datetime, n_devices: int) -> dict[str, str]:
    platform = rnd.choice(PLATFORMS)
    event = rnd.choice(list(EVENTS))
    levels = [lv for lv in LEVEL_WEIGHTS if lv in EVENTS[event]]
    level = rnd.choices(levels, weights=[LEVEL_WEIGHTS[lv] for lv in levels])[0]
    return {
        "ts": ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "device_id": f"DEV-{rnd.randint(1, n_devices):05d}",
        "platform": platform,
        "level": level,
        "event": event,
        "message": _fill(rnd.choice(EVENTS[event][level]), rnd, platform),
    }


def break_line(rnd: random.Random, record: dict[str, str]) -> str:
    """Return a deliberately malformed line, one of several realistic failure kinds."""
    kind = rnd.choice(["truncated", "missing_field", "bad_level", "bad_ts", "not_object", "empty"])
    if kind == "truncated":
        text = json.dumps(record)
        return text[: rnd.randint(10, len(text) - 5)]
    if kind == "missing_field":
        broken = dict(record)
        broken.pop(rnd.choice(["device_id", "level", "ts"]))
        return json.dumps(broken)
    if kind == "bad_level":
        return json.dumps(record | {"level": rnd.choice(["FATAL", "warning", "", "3"])})
    if kind == "bad_ts":
        return json.dumps(record | {"ts": rnd.choice(["yesterday", "2026-13-45T99:00:00Z", "1733040000"])})
    if kind == "not_object":
        return json.dumps(["not", "an", "object"])
    return ""


def generate(path: Path, lines: int, seed: int, malformed_rate: float, n_devices: int) -> tuple[int, int]:
    rnd = random.Random(seed)
    ts = datetime(2026, 12, 1, 0, 0, tzinfo=UTC)
    bad = 0
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for _ in range(lines):
            ts += timedelta(seconds=rnd.randint(1, 20))
            record = make_record(rnd, ts, n_devices)
            if rnd.random() < malformed_rate:
                f.write(break_line(rnd, record) + "\n")
                bad += 1
            else:
                f.write(json.dumps(record) + "\n")
    return lines, bad


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Generate synthetic MDM device logs as JSONL.")
    parser.add_argument("--lines", type=int, default=20_000, help="number of lines (default 20000; try 1000000 to feel memory differences)")
    parser.add_argument("--out", type=Path, default=here / "device_logs.jsonl", help="output file")
    parser.add_argument("--seed", type=int, default=42, help="random seed for reproducible output")
    parser.add_argument("--malformed-rate", type=float, default=0.02, help="fraction of broken lines (default 0.02)")
    parser.add_argument("--devices", type=int, default=500, help="number of distinct devices")
    args = parser.parse_args()

    total, bad = generate(args.out, args.lines, args.seed, args.malformed_rate, args.devices)
    size_mb = args.out.stat().st_size / 1_000_000
    print(f"Wrote {total:,} lines ({bad:,} malformed, {size_mb:.1f} MB) to {args.out}")


if __name__ == "__main__":
    main()
