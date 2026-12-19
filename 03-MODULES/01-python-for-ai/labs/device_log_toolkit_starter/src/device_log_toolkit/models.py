"""Data contracts. Lessons: 01.01 (types), 01.03 (Pydantic)."""

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, ConfigDict

Level = Literal["DEBUG", "INFO", "WARN", "ERROR"]
Platform = Literal["ios", "android", "windows", "macos"]


class DeviceLogEvent(BaseModel):
    """One valid log line. TODO: tighten it.

    - ts should be timezone-aware (pydantic's AwareDatetime) and normalised to UTC
    - device_id should match the pattern DEV-<5 digits>
    - reject unknown fields
    """

    model_config = ConfigDict(extra="ignore")  # TODO: should this be "forbid"? Decide and justify in your README.

    ts: str  # TODO: AwareDatetime
    device_id: str
    platform: Platform
    level: Level
    event: str
    message: str


@dataclass(frozen=True, slots=True)
class RejectedLine:
    """A line that could not be parsed or validated, kept so nothing disappears silently."""

    line_no: int
    reason: str
    raw: str  # first 200 characters only


# TODO: a Report model (Pydantic) for the summary, so --json output has a schema you can validate.
