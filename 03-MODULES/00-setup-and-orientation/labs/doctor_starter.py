"""Module 00 mini-project starter: workbench doctor.

Copy this to ../code/00-doctor/doctor.py and fill in the TODOs.
Run: uv run python 03-MODULES/00-setup-and-orientation/code/00-doctor/doctor.py
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from dataclasses import dataclass


@dataclass
class Check:
    name: str
    required: bool
    ok: bool
    detail: str


def tool_version(tool: str) -> str | None:
    """Return the first line of `<tool> --version`, or None if the tool isn't on PATH."""
    if shutil.which(tool) is None:
        return None
    out = subprocess.run(
        [tool, "--version"], capture_output=True, text=True, timeout=10
    )
    return (
        (out.stdout or out.stderr).splitlines()[0]
        if (out.stdout or out.stderr)
        else "unknown version"
    )


def check_tools() -> list[Check]:
    # TODO: required = python3, uv, git ; optional = docker, ollama
    # Use tool_version() and return one Check per tool.
    raise NotImplementedError


def check_env_keys() -> list[Check]:
    # TODO: load .env from the repo root (python-dotenv), verify OPENAI_API_KEY and GEMINI_API_KEY are set.
    # Never put the key values in `detail`.
    raise NotImplementedError


def check_env_ignored() -> Check:
    # TODO: `git check-ignore -q .env` exits 0 if ignored. Treat "not ignored" as a required failure.
    raise NotImplementedError


def check_providers() -> list[Check]:
    # TODO: read config/models.toml, call each provider's cheap model with a tiny prompt,
    # measure latency, and turn exceptions into failed Checks with a fix-it message.
    raise NotImplementedError


def print_report(checks: list[Check]) -> None:
    # TODO: aligned table: status (ok / FAIL / skip), name, detail. Required failures stand out.
    raise NotImplementedError


def main() -> int:
    checks: list[Check] = []
    checks += check_tools()
    checks += check_env_keys()
    checks.append(check_env_ignored())
    checks += check_providers()
    print_report(checks)
    return 1 if any(c.required and not c.ok for c in checks) else 0


if __name__ == "__main__":
    sys.exit(main())
