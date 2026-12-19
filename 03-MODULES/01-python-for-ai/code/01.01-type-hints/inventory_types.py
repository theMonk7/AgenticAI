"""01.01 · Modern type hints on a small device-inventory module.

Run the demo:   uv run python 03-MODULES/01-python-for-ai/code/01.01-type-hints/inventory_types.py
Type-check it:  uvx ty check 03-MODULES/01-python-for-ai/code/01.01-type-hints
Run the tests:  uv run pytest 03-MODULES/01-python-for-ai/code/01.01-type-hints

Python 3.14 evaluates annotations lazily (PEP 649/749), so there is no
`from __future__ import annotations` here and forward references just work.
"""

from collections.abc import Callable, Iterable
from typing import Annotated, Literal, NotRequired, Self, TypedDict, get_type_hints, overload

# --- Type aliases (PEP 695 `type` statement) ---------------------------------
# An alias gives a domain name to a plain type. The checker treats DeviceId as str,
# but readers (and tool-schema generators) see the intent.
type DeviceId = str

# Literal restricts a value to a fixed set. Frameworks turn this into a JSON Schema enum.
type Platform = Literal["ios", "android", "windows", "macos"]

# Annotated attaches metadata to a type without changing it. Type checkers ignore
# the metadata; libraries such as Pydantic and LangGraph read it at runtime.
type BatteryPct = Annotated[int, "battery level, 0-100"]


# --- TypedDict: the shape of a dict -------------------------------------------
class DeviceRecord(TypedDict):
    """A device as it arrives from an MDM export: a plain dict with known keys."""

    device_id: DeviceId
    platform: Platform
    os_version: str
    battery_pct: BatteryPct
    owner_email: NotRequired[str | None]  # the key may be absent; if present it may be None


# --- Functions with precise signatures ----------------------------------------
def find_device(devices: Iterable[DeviceRecord], device_id: DeviceId) -> DeviceRecord | None:
    """Return the first device with this id, or None. The `| None` forces callers to handle 'not found'."""
    for device in devices:
        if device["device_id"] == device_id:
            return device
    return None


def first[T](items: Iterable[T]) -> T | None:
    """Generic function (PEP 695): the return type follows the element type of the input."""
    for item in items:
        return item
    return None


def group_by_platform(devices: Iterable[DeviceRecord]) -> dict[Platform, list[DeviceRecord]]:
    groups: dict[Platform, list[DeviceRecord]] = {}
    for device in devices:
        groups.setdefault(device["platform"], []).append(device)
    return groups


def low_battery(devices: Iterable[DeviceRecord], threshold: BatteryPct = 20) -> list[DeviceId]:
    return [d["device_id"] for d in devices if d["battery_pct"] < threshold]


# --- A class using Self and @overload -----------------------------------------
class Inventory:
    def __init__(self) -> None:
        self._devices: dict[DeviceId, DeviceRecord] = {}

    def add(self, device: DeviceRecord) -> Self:
        """Returning Self keeps chaining correctly typed, even in subclasses."""
        self._devices[device["device_id"]] = device
        return self

    @overload
    def get(self, device_id: DeviceId) -> DeviceRecord | None: ...
    @overload
    def get(self, device_id: DeviceId, default: DeviceRecord) -> DeviceRecord: ...
    def get(self, device_id: DeviceId, default: DeviceRecord | None = None) -> DeviceRecord | None:
        """With a default you get a DeviceRecord; without one you must handle None."""
        return self._devices.get(device_id, default)

    def __len__(self) -> int:
        return len(self._devices)


# --- How frameworks read your hints at runtime ---------------------------------
def describe_signature(fn: Callable[..., object]) -> dict[str, str]:
    """Return {parameter: type} as text, the way a tool-schema generator starts its work.

    include_extras=True keeps Annotated metadata instead of stripping it.
    """
    hints = get_type_hints(fn, include_extras=True)
    return {name: str(hint) for name, hint in hints.items()}


SAMPLE: list[DeviceRecord] = [
    {"device_id": "IOS-001", "platform": "ios", "os_version": "26.1", "battery_pct": 82},
    {"device_id": "AND-042", "platform": "android", "os_version": "16", "battery_pct": 14, "owner_email": None},
    {"device_id": "WIN-007", "platform": "windows", "os_version": "11 25H2", "battery_pct": 55, "owner_email": "it@example.com"},
]


if __name__ == "__main__":
    inventory = Inventory().add(SAMPLE[0]).add(SAMPLE[1]).add(SAMPLE[2])
    print("devices:", len(inventory))
    print("found:", find_device(SAMPLE, "AND-042"))
    print("missing:", find_device(SAMPLE, "MAC-999"))
    print("by platform:", {k: len(v) for k, v in group_by_platform(SAMPLE).items()})
    print("low battery:", low_battery(SAMPLE))
    print("hints of find_device:", describe_signature(find_device))
