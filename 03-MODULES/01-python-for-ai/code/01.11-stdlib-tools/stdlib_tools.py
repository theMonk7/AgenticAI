"""01.11 · functools, collections and enum, applied to device events.

Run the tests: uv run pytest 03-MODULES/01-python-for-ai/code/01.11-stdlib-tools -v
"""

import hashlib
from collections import ChainMap, Counter, defaultdict, deque
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import IntFlag, StrEnum, auto
from functools import lru_cache, partial, singledispatch

# ---------- enums ----------


class Severity(StrEnum):
    INFO = auto()  # StrEnum + auto() gives the lower-cased member name: "info"
    WARNING = auto()
    ERROR = auto()
    CRITICAL = auto()


class Capability(IntFlag):
    """Permission bits for a tool. Combine with |, test with `in`."""

    READ = auto()  # 1
    WRITE = auto()  # 2
    DELETE = auto()  # 4


# ---------- caching ----------

REAL_CALLS = 0  # counts how often the "expensive" body actually runs


@lru_cache(maxsize=1024)
def fake_embed(text: str) -> tuple[float, ...]:
    """Stand-in for an embedding call: deterministic, and pretend it costs money.

    Returns a tuple, not a list: cached values are shared between callers, so they must be immutable.
    """
    global REAL_CALLS
    REAL_CALLS += 1
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    return tuple(byte / 255 for byte in digest[:8])


def cache_hit_rate() -> float:
    info = fake_embed.cache_info()
    total = info.hits + info.misses
    return info.hits / total if total else 0.0


# ---------- partial ----------


def format_alert(device_id: str, message: str, *, severity: Severity) -> str:
    return f"[{severity.upper()}] {device_id}: {message}"


critical_alert = partial(format_alert, severity=Severity.CRITICAL)


# ---------- singledispatch ----------


@singledispatch
def to_text(value: object) -> str:
    """Render any value for a prompt or a log line. Falls back to str()."""
    return str(value)


@to_text.register
def _datetime_to_text(value: datetime) -> str:
    return value.isoformat(timespec="seconds")


@to_text.register
def _list_to_text(value: list) -> str:  # register() needs a plain class, not list[str]
    return ", ".join(to_text(item) for item in value)


@to_text.register
def _severity_to_text(value: Severity) -> str:
    return value.upper()


# ---------- collections ----------


@dataclass(frozen=True, slots=True)
class DeviceEvent:
    device_id: str
    severity: Severity
    reason: str


def problems_per_device(events: Iterable[DeviceEvent]) -> Counter[str]:
    return Counter(e.device_id for e in events if e.severity is not Severity.INFO)


def top_reasons(events: Iterable[DeviceEvent], n: int = 3) -> list[tuple[str, int]]:
    return Counter(e.reason for e in events).most_common(n)


def group_by_device(events: Iterable[DeviceEvent]) -> dict[str, list[DeviceEvent]]:
    groups: defaultdict[str, list[DeviceEvent]] = defaultdict(list)
    for event in events:
        groups[event.device_id].append(event)  # no "if key not in dict" dance
    return dict(groups)


class ErrorStormDetector:
    """Rolling window over the last `size` events; flags a storm when too many are errors."""

    def __init__(self, size: int = 10, threshold: int = 5) -> None:
        self.window: deque[DeviceEvent] = deque(maxlen=size)  # old items fall off automatically
        self.threshold = threshold

    def add(self, event: DeviceEvent) -> bool:
        self.window.append(event)
        errors = sum(1 for e in self.window if e.severity in (Severity.ERROR, Severity.CRITICAL))
        return errors >= self.threshold


def layered_config(cli: Mapping[str, object], env: Mapping[str, object], defaults: Mapping[str, object]) -> ChainMap[str, object]:
    """First mapping that has the key wins: CLI flags override env, env overrides defaults."""
    return ChainMap(dict(cli), dict(env), dict(defaults))
