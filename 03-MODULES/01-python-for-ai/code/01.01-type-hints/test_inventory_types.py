from inventory_types import (
    SAMPLE,
    DeviceRecord,
    Inventory,
    describe_signature,
    find_device,
    first,
    group_by_platform,
    low_battery,
)


def test_find_device_returns_record_when_present() -> None:
    found = find_device(SAMPLE, "AND-042")
    assert found is not None
    assert found["platform"] == "android"


def test_find_device_returns_none_when_missing() -> None:
    assert find_device(SAMPLE, "MAC-999") is None


def test_first_handles_empty_input() -> None:
    assert first([]) is None
    assert first(["a", "b"]) == "a"


def test_group_by_platform_counts() -> None:
    groups = group_by_platform(SAMPLE)
    assert {k: len(v) for k, v in groups.items()} == {"ios": 1, "android": 1, "windows": 1}


def test_low_battery_uses_threshold() -> None:
    assert low_battery(SAMPLE) == ["AND-042"]
    assert low_battery(SAMPLE, threshold=60) == ["AND-042", "WIN-007"]


def test_inventory_chaining_and_overloaded_get() -> None:
    inv = Inventory().add(SAMPLE[0]).add(SAMPLE[1])
    assert len(inv) == 2
    assert inv.get("IOS-001") == SAMPLE[0]
    assert inv.get("nope") is None
    fallback: DeviceRecord = {"device_id": "NONE", "platform": "macos", "os_version": "-", "battery_pct": 0}
    assert inv.get("nope", fallback) is fallback


def test_describe_signature_reads_hints() -> None:
    hints = describe_signature(find_device)
    assert set(hints) == {"devices", "device_id", "return"}


def test_hints_are_not_enforced_at_runtime() -> None:
    # Type hints document intent; Python itself does not check them.
    # This call is wrong according to the signature, yet it runs and simply finds nothing.
    assert find_device(SAMPLE, 42) is None  # type: ignore[arg-type]
