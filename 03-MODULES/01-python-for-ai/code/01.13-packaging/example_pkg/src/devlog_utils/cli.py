"""Command-line entry point. Installed as the `devlog` command via [project.scripts]."""

import argparse
import sys
from pathlib import Path

from devlog_utils import __version__, summarize  # absolute import of our own package


def main(argv: list[str] | None = None) -> int:
    """Return an exit code instead of calling sys.exit(), so tests can call main() directly."""
    parser = argparse.ArgumentParser(prog="devlog", description="Summarize an MDM-style device log file.")
    parser.add_argument("path", type=Path, help="log file to read")
    parser.add_argument("--top", type=int, default=3, help="how many failure reasons to show")
    parser.add_argument("--version", action="version", version=f"devlog {__version__}")
    args = parser.parse_args(argv)

    if not args.path.exists():
        print(f"error: {args.path} does not exist", file=sys.stderr)
        return 2

    with args.path.open(encoding="utf-8") as f:
        summary = summarize(f)

    print(f"lines: {summary.lines}  skipped: {summary.skipped}")
    for level, count in summary.levels.most_common():
        print(f"{level:<8} {count}")
    for reason, count in summary.reasons.most_common(args.top):
        print(f"reason {reason}: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
