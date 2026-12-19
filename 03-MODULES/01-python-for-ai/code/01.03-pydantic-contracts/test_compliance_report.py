import json

import pytest
from compliance_report import (
    MESSY_JSON,
    DeviceComplianceReport,
    Platform,
    StrictBattery,
    explain_errors,
    parse_many,
    parse_report,
    report_schema,
)
from pydantic import ValidationError


def test_messy_json_is_normalised_and_coerced() -> None:
    report = parse_report(MESSY_JSON)
    assert report.device_id == "IOS-001"  # stripped and upper-cased
    assert report.platform is Platform.IOS  # "iPhone" mapped through the alias table
    assert report.battery_pct == 85  # "85" coerced to int in the default (lax) mode
    assert report.last_check_in.tzinfo is not None
    assert report.policies[1].passed is False  # "false" coerced to bool
    assert report.policies[1].detail == "FileVault off"  # whitespace stripped
    assert report.compliant is False


def test_dump_json_mode_gives_plain_json_types() -> None:
    dumped = parse_report(MESSY_JSON).model_dump(mode="json")
    assert dumped["platform"] == "ios"
    assert isinstance(dumped["last_check_in"], str)
    assert dumped["compliant"] is False  # computed fields are included
    json.dumps(dumped)  # must not raise


def test_missing_optional_field_defaults_to_none() -> None:
    raw = '{"device_id": "WIN-007", "platform": "win", "os_version": "11", "last_check_in": "2026-12-18T09:30:00+05:30"}'
    report = parse_report(raw)
    assert report.battery_pct is None
    assert report.policies == []
    assert report.compliant is True  # all() of no policies is True: a design choice worth questioning


def test_invalid_input_reports_every_problem() -> None:
    bad = '{"device_id": "x", "platform": "blackberry", "os_version": "", "last_check_in": "yesterday", "colour": "red"}'
    with pytest.raises(ValidationError) as info:
        parse_report(bad)
    locations = {err["loc"][0] for err in info.value.errors()}
    assert {"device_id", "platform", "os_version", "last_check_in", "colour"} <= locations
    assert "colour" in explain_errors(info.value)


def test_battery_out_of_range_is_rejected() -> None:
    raw = '{"device_id": "AND-042", "platform": "android", "os_version": "16", "battery_pct": 140, "last_check_in": "2026-12-18T09:30:00Z"}'
    with pytest.raises(ValidationError):
        parse_report(raw)


def test_naive_timestamp_fails_model_validator() -> None:
    raw = '{"device_id": "AND-042", "platform": "android", "os_version": "16", "last_check_in": "2026-12-18T09:30:00"}'
    with pytest.raises(ValidationError, match="timezone"):
        parse_report(raw)


def test_frozen_model_rejects_assignment() -> None:
    report = parse_report(MESSY_JSON)
    with pytest.raises(ValidationError):
        report.os_version = "27.0"  # type: ignore[misc]


def test_strict_mode_refuses_coercion() -> None:
    assert StrictBattery.model_validate({"battery_pct": 85}).battery_pct == 85
    with pytest.raises(ValidationError):
        StrictBattery.model_validate({"battery_pct": "85"})


def test_type_adapter_validates_a_list() -> None:
    reports = parse_many("[" + MESSY_JSON + "]")
    assert len(reports) == 1 and isinstance(reports[0], DeviceComplianceReport)


def test_schema_reflects_the_contract() -> None:
    schema = report_schema()
    assert "device_id" in schema["required"]
    assert "battery_pct" not in schema["required"]
    assert schema["additionalProperties"] is False  # from extra="forbid"
