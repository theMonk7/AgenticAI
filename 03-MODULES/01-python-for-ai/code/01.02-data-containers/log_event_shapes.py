"""01.02 · One device log event, modelled as a dataclass, a TypedDict and a NamedTuple.

Run the comparison:  uv run python 03-MODULES/01-python-for-ai/code/01.02-data-containers/log_event_shapes.py
Run the tests:       uv run pytest 03-MODULES/01-python-for-ai/code/01.02-data-containers
"""

import sys
import timeit
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Annotated, Literal, NamedTuple, NotRequired, ReadOnly, TypedDict, cast, get_type_hints

type Level = Literal["DEBUG", "INFO", "WARN", "ERROR"]
LEVELS: frozenset[str] = frozenset({"DEBUG", "INFO", "WARN", "ERROR"})


# --- 1. dataclass: a real class with generated __init__/__repr__/__eq__ ---------
@dataclass(frozen=True, slots=True, kw_only=True)
class LogEventDC:
    """Immutable (frozen), compact (slots), keyword-only construction (kw_only)."""

    ts: datetime
    device_id: str
    level: Level
    event: str
    message: str = ""
    tags: tuple[str, ...] = ()  # immutable default is safe; a list here would need default_factory

    def __post_init__(self) -> None:
        # Runs after the generated __init__. Use it for checks and derived values.
        # dataclasses never validate types for you, so this is where invariants live.
        if not self.device_id:
            raise ValueError("device_id must not be empty")
        if self.level not in LEVELS:
            raise ValueError(f"unknown level {self.level!r}")


@dataclass
class DeviceSession:
    """A mutable dataclass, to show default_factory and hidden fields."""

    device_id: str
    events: list[str] = field(default_factory=list)  # a fresh list per instance
    api_token: str = field(default="", repr=False)  # kept out of repr, so it won't leak into logs


# --- 2. TypedDict: a type for a plain dict ------------------------------------
class LogEventTD(TypedDict):
    ts: str  # ISO 8601 string, exactly as it appears in the JSON line
    device_id: ReadOnly[str]  # checker forbids reassigning this key (3.13+)
    level: Level
    event: str
    message: NotRequired[str]  # may be absent from the dict


# --- 3. NamedTuple: an immutable tuple with field names ------------------------
class LogEventNT(NamedTuple):
    ts: datetime
    device_id: str
    level: Level
    event: str
    message: str = ""


# --- Converting the same raw record into each shape -----------------------------
RAW: dict[str, str] = {
    "ts": "2026-12-18T09:30:00+00:00",
    "device_id": "IOS-001",
    "level": "ERROR",
    "event": "compliance_check_failed",
    "message": "passcode policy not met",
}


def to_dataclass(raw: dict[str, str]) -> LogEventDC:
    return LogEventDC(
        ts=datetime.fromisoformat(raw["ts"]),
        device_id=raw["device_id"],
        level=cast(Level, raw["level"]),  # cast = "trust me"; __post_init__ actually checks it
        event=raw["event"],
        message=raw.get("message", ""),
    )


def to_typeddict(raw: dict[str, str]) -> LogEventTD:
    event: LogEventTD = {
        "ts": raw["ts"],
        "device_id": raw["device_id"],
        "level": cast(Level, raw["level"]),
        "event": raw["event"],
    }
    if "message" in raw:
        event["message"] = raw["message"]
    return event


def to_namedtuple(raw: dict[str, str]) -> LogEventNT:
    return LogEventNT(
        ts=datetime.fromisoformat(raw["ts"]),
        device_id=raw["device_id"],
        level=cast(Level, raw["level"]),
        event=raw["event"],
        message=raw.get("message", ""),
    )


# --- LangGraph-style state: a TypedDict whose Annotated metadata is a reducer ----
def append_events(current: list[str], update: list[str]) -> list[str]:
    """Reducer: how an update to `events` merges with the existing value."""
    return current + update


class TriageState(TypedDict):
    device_id: str  # no reducer: an update replaces the value
    events: Annotated[list[str], append_events]  # reducer: updates are appended


def apply_update(state: TriageState, update: dict[str, object]) -> TriageState:
    """Merge an update into state the way graph frameworks do: read the reducer from Annotated."""
    hints = get_type_hints(TriageState, include_extras=True)
    merged: dict[str, object] = dict(state)
    for key, value in update.items():
        metadata = getattr(hints[key], "__metadata__", ())
        reducer = next((m for m in metadata if callable(m)), None)
        if reducer is not None and key in merged:
            merged[key] = reducer(merged[key], value)
        else:
            merged[key] = value
    return cast(TriageState, merged)


# --- Rough size and speed comparison --------------------------------------------
def shallow_sizes() -> dict[str, int]:
    """sys.getsizeof is SHALLOW: it counts the container, not the strings and datetimes inside."""
    return {
        "dataclass(slots)": sys.getsizeof(to_dataclass(RAW)),
        "TypedDict (dict)": sys.getsizeof(to_typeddict(RAW)),
        "NamedTuple": sys.getsizeof(to_namedtuple(RAW)),
    }


def construction_times(number: int = 100_000) -> dict[str, float]:
    builders: dict[str, Callable[[dict[str, str]], object]] = {
        "dataclass(slots)": to_dataclass,
        "TypedDict (dict)": to_typeddict,
        "NamedTuple": to_namedtuple,
    }
    return {name: timeit.timeit(lambda b=b: b(RAW), number=number) for name, b in builders.items()}


if __name__ == "__main__":
    print(to_dataclass(RAW))
    print(to_typeddict(RAW))
    print(to_namedtuple(RAW))
    print("shallow bytes:", shallow_sizes())
    print("seconds per 100k builds:", {k: round(v, 3) for k, v in construction_times().items()})
    state: TriageState = {"device_id": "IOS-001", "events": ["enrolled"]}
    print(apply_update(state, {"events": ["policy_failed"], "device_id": "IOS-001"}))
    print("now:", datetime.now(UTC).isoformat())
