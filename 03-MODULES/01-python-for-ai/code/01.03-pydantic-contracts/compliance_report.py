"""01.03 · Pydantic v2 models as data contracts: a device compliance report.

Needs:          uv add pydantic
Run the demo:   uv run python 03-MODULES/01-python-for-ai/code/01.03-pydantic-contracts/compliance_report.py
Run the tests:  uv run pytest 03-MODULES/01-python-for-ai/code/01.03-pydantic-contracts
"""

import json
from datetime import datetime
from enum import StrEnum
from typing import Annotated, Any, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    TypeAdapter,
    ValidationError,
    computed_field,
    field_validator,
    model_validator,
)


class Platform(StrEnum):
    IOS = "ios"
    ANDROID = "android"
    WINDOWS = "windows"
    MACOS = "macos"


# A reusable constrained type: an int between 0 and 100. Shows up as minimum/maximum in JSON Schema.
Percent = Annotated[int, Field(ge=0, le=100)]

# Aliases people (and exports) commonly use for platform names.
PLATFORM_ALIASES: dict[str, str] = {"iphone": "ios", "ipados": "ios", "win": "windows", "osx": "macos", "mac": "macos"}


class PolicyResult(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    policy_id: str = Field(min_length=1, description="Policy identifier, e.g. 'passcode-min-6'")
    passed: bool
    detail: str | None = None


class DeviceComplianceReport(BaseModel):
    """The contract for one device's compliance result. Everything outside this model is untrusted."""

    model_config = ConfigDict(
        extra="forbid",  # unknown keys are an error, not silently dropped
        str_strip_whitespace=True,  # " IOS-001 " -> "IOS-001"
        frozen=True,  # validated reports can't be changed afterwards
    )

    device_id: str = Field(min_length=3, pattern=r"^[A-Z0-9-]+$", description="Upper-case device identifier")
    platform: Platform
    os_version: str = Field(min_length=1)
    battery_pct: Percent | None = None  # optional: missing in many exports
    last_check_in: datetime
    policies: list[PolicyResult] = Field(default_factory=list)

    # mode="before" runs on the raw input, before type conversion: the place to normalise messy data.
    @field_validator("platform", mode="before")
    @classmethod
    def normalise_platform(cls, value: object) -> object:
        if isinstance(value, str):
            cleaned = value.strip().lower()
            return PLATFORM_ALIASES.get(cleaned, cleaned)
        return value

    @field_validator("device_id", mode="before")
    @classmethod
    def upper_device_id(cls, value: object) -> object:
        return value.strip().upper() if isinstance(value, str) else value

    # mode="after" on the model runs once every field is valid: the place for cross-field rules.
    @model_validator(mode="after")
    def check_timezone(self) -> Self:
        if self.last_check_in.tzinfo is None:
            raise ValueError("last_check_in must include a timezone (e.g. 'Z' or '+00:00')")
        return self

    # A computed field is derived, read-only, and included in model_dump() and JSON output.
    @computed_field
    @property
    def compliant(self) -> bool:
        return all(policy.passed for policy in self.policies)


def parse_report(raw_json: str | bytes) -> DeviceComplianceReport:
    """Parse and validate in one step. Raises ValidationError with every problem found."""
    return DeviceComplianceReport.model_validate_json(raw_json)


def explain_errors(error: ValidationError) -> str:
    """Turn a ValidationError into short lines a human (or an LLM asked to fix its output) can act on."""
    lines = []
    for item in error.errors():
        location = ".".join(str(part) for part in item["loc"]) or "(whole object)"
        lines.append(f"- {location}: {item['msg']} (got {item.get('input')!r})")
    return "\n".join(lines)


# TypeAdapter validates types that aren't models, such as a list of models.
REPORT_LIST = TypeAdapter(list[DeviceComplianceReport])


def parse_many(raw_json: str | bytes) -> list[DeviceComplianceReport]:
    return REPORT_LIST.validate_json(raw_json)


def report_schema() -> dict[str, Any]:
    """The JSON Schema an LLM or a tool caller would be given."""
    return DeviceComplianceReport.model_json_schema()


class StrictBattery(BaseModel):
    """Strict mode: no type coercion, so "85" is rejected for an int field."""

    model_config = ConfigDict(strict=True)
    battery_pct: int


MESSY_JSON = """
{
  "device_id": "  ios-001 ",
  "platform": "iPhone",
  "os_version": "26.1",
  "battery_pct": "85",
  "last_check_in": "2026-12-18T09:30:00Z",
  "policies": [
    {"policy_id": "passcode-min-6", "passed": true},
    {"policy_id": "disk-encryption", "passed": "false", "detail": " FileVault off "}
  ]
}
"""


if __name__ == "__main__":
    report = parse_report(MESSY_JSON)
    print(report)
    print(json.dumps(report.model_dump(mode="json"), indent=2))
    print("schema keys:", sorted(report_schema()["properties"]))
    bad = '{"device_id": "x", "platform": "blackberry", "os_version": "", "last_check_in": "yesterday", "colour": "red"}'
    try:
        parse_report(bad)
    except ValidationError as err:
        print(f"{err.error_count()} problems:\n{explain_errors(err)}")
