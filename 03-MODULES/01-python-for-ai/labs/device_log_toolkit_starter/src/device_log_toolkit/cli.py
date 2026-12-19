"""Command-line entry point, installed as `devlog-toolkit`. Lessons: 01.08 (logging), 01.12 (Protocols), 01.13 (packaging)."""

import argparse
import sys
from pathlib import Path

from device_log_toolkit import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="devlog-toolkit", description="Validate and summarise MDM device logs (JSONL).")
    parser.add_argument("path", type=Path, help="JSONL log file to read")
    parser.add_argument("--json", action="store_true", help="print the summary as JSON instead of a table")
    parser.add_argument("--verbose", "-v", action="store_true", help="debug logging to stderr")
    parser.add_argument("--version", action="version", version=f"devlog-toolkit {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Return an exit code (0 ok, 2 bad input) instead of calling sys.exit, so tests can call it."""
    args = build_parser().parse_args(argv)
    if not args.path.exists():
        print(f"error: {args.path} does not exist", file=sys.stderr)
        return 2

    # TODO:
    # 1. configure logging (JSON or readable) based on --verbose; never log message bodies with emails
    # 2. items = parse(read_lines(args.path)); summary = summarise(items)
    # 3. pick a ReportSink implementation (console table or JSON) and write the summary
    print("TODO: not implemented yet. See labs/README.md.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
