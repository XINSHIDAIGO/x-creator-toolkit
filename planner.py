#!/usr/bin/env python3
"""Draft scheduling planner.

Reads draft posts (one per line) from a text file and assigns each one a
time slot, starting at --start and stepping by --interval minutes.
Prints a schedule table to stdout.

Usage:
    python3 planner.py drafts.txt [--start HH:MM] [--interval MINUTES]

Standard library only.
"""

import argparse
import sys
from datetime import datetime, timedelta


def parse_start(value: str) -> datetime:
    try:
        return datetime.strptime(value, "%H:%M")
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"invalid start time {value!r}, expected HH:MM (e.g. 08:00)"
        )


def read_drafts(path: str) -> list[str]:
    drafts = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                drafts.append(line)
    return drafts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Assign draft posts to evenly spaced time slots."
    )
    parser.add_argument("file", help="text file with one draft post per line")
    parser.add_argument(
        "--start",
        type=parse_start,
        default=parse_start("08:00"),
        help="time of the first slot, HH:MM (default: 08:00)",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=30,
        help="minutes between slots (default: 30)",
    )
    args = parser.parse_args()

    if args.interval <= 0:
        parser.error("--interval must be a positive number of minutes")

    try:
        drafts = read_drafts(args.file)
    except OSError as e:
        print(f"error: cannot read {args.file}: {e}", file=sys.stderr)
        return 1

    if not drafts:
        print("No drafts found in file.")
        return 0

    width = max(len(d) for d in drafts)
    print(f"{'#':>2}  {'Time':<5}  Draft")
    print(f"{'--':>2}  {'-----':<5}  {'-' * width}")
    for i, draft in enumerate(drafts):
        slot = args.start + timedelta(minutes=args.interval * i)
        print(f"{i + 1:>2}  {slot:%H:%M}  {draft}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
