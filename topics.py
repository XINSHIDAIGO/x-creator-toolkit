#!/usr/bin/env python3
"""Topic organizer / deduplicator.

Reads new topic ideas (one per line) and a file of topics already used,
then prints only the fresh ideas. Matching is case-insensitive and
ignores surrounding whitespace. Duplicates within the ideas file itself
are also removed (first occurrence wins).

Usage:
    python3 topics.py ideas.txt [--used used_topics.txt]

Standard library only.
"""

import argparse
import os
import sys


def read_topics(path: str) -> list[str]:
    topics = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                topics.append(line)
    return topics


def key(topic: str) -> str:
    return topic.strip().lower()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print topic ideas that have not been used yet."
    )
    parser.add_argument("file", help="text file with topic ideas, one per line")
    parser.add_argument(
        "--used",
        default="used_topics.txt",
        help="file of already-used topics (default: used_topics.txt)",
    )
    args = parser.parse_args()

    try:
        ideas = read_topics(args.file)
    except OSError as e:
        print(f"error: cannot read {args.file}: {e}", file=sys.stderr)
        return 1

    used = set()
    if os.path.exists(args.used):
        try:
            used = {key(t) for t in read_topics(args.used)}
        except OSError as e:
            print(f"error: cannot read {args.used}: {e}", file=sys.stderr)
            return 1

    seen = set()
    fresh = []
    skipped = 0
    for idea in ideas:
        k = key(idea)
        if k in used or k in seen:
            skipped += 1
            continue
        seen.add(k)
        fresh.append(idea)

    if fresh:
        print("Fresh topics:")
        for topic in fresh:
            print(f"- {topic}")
    else:
        print("No fresh topics — everything has been used already.")
    print(f"\n{len(fresh)} fresh, {skipped} skipped "
          f"({len(ideas)} ideas checked against {len(used)} used topics).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
