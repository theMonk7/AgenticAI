import dataclasses
from datetime import datetime

import pytest
from log_event_shapes import (
    RAW,
    DeviceSession,
    LogEventDC,
    TriageState,
    apply_update,
    to_dataclass,
    to_namedtuple,
    to_typeddict,
)


def test_frozen_dataclass_is_equal_hashable_and_immutable() -> None:
    a, b = to_dataclass(RAW), to_dataclass(RAW)
    assert a == b  # generated __eq__ compares fields
    assert len({a, b}) == 1  # frozen + eq => hashable, so it can live in a set
    with pytest.raises(dataclasses.FrozenInstanceError):
        a.level = "INFO"  # type: ignore[misc]


def test_slots_dataclass_has_no_instance_dict() -> None:
    assert not hasattr(to_dataclass(RAW), "__dict__")


def test_post_init_rejects_bad_level_and_empty_id() -> None:
    ts = datetime.fromisoformat(RAW["ts"])
    with pytest.raises(ValueError, match="unknown level"):
        LogEventDC(ts=ts, device_id="X", level="FATAL", event="e")  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="must not be empty"):
        LogEventDC(ts=ts, device_id="", level="INFO", event="e")


def test_default_factory_gives_each_instance_its_own_list() -> None:
    s1, s2 = DeviceSession("A"), DeviceSession("B")
    s1.events.append("enrolled")
    assert s2.events == []


def test_repr_hides_token() -> None:
    assert "secret" not in repr(DeviceSession("A", api_token="secret"))


def test_typeddict_is_a_plain_dict_at_runtime() -> None:
    event = to_typeddict(RAW)
    assert isinstance(event, dict)
    assert event["message"] == "passcode policy not met"


def test_typeddict_omits_missing_optional_key() -> None:
    raw = {k: v for k, v in RAW.items() if k != "message"}
    assert "message" not in to_typeddict(raw)


def test_namedtuple_is_a_tuple() -> None:
    event = to_namedtuple(RAW)
    ts, device_id, level, *_ = event  # unpacks like a tuple
    assert device_id == "IOS-001" and level == "ERROR"
    assert event == tuple(event)  # surprising: equal to a plain tuple with the same values
    with pytest.raises(AttributeError):
        event.level = "INFO"  # type: ignore[misc]


def test_apply_update_uses_reducer_for_events_and_replaces_others() -> None:
    state: TriageState = {"device_id": "IOS-001", "events": ["enrolled"]}
    new = apply_update(state, {"events": ["policy_failed"], "device_id": "IOS-002"})
    assert new["events"] == ["enrolled", "policy_failed"]
    assert new["device_id"] == "IOS-002"
    assert state["events"] == ["enrolled"]  # original state untouched
