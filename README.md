# X Creator Toolkit

Small, dependency-free Python utilities that support a daily content
workflow for an X (Twitter) creator. They were written for one creator's
real routine: drafting posts in batches, spacing them out over the day,
and keeping track of which topics have already been used so ideas don't
repeat.

No accounts, no API keys, no network calls — just plain text files in,
a plan out.

## What's inside

### `planner.py` — draft scheduling planner

Reads a text file with one draft post per line and assigns each draft to
a time slot, starting from a given time and spacing posts by a fixed
interval (30 minutes by default). Prints a simple schedule table you can
work from while posting.

```bash
python3 planner.py drafts.txt --start 08:00 --interval 30
```

Output looks like:

```
 #  Time   Draft
--  -----  ------------------------------------------------
 1  08:00  Morning post about ...
 2  08:30  ...
```

Options:

- `--start HH:MM` — time of the first slot (default `08:00`)
- `--interval N` — minutes between slots (default `30`)

Blank lines and lines starting with `#` in the input file are ignored.

### `topics.py` — topic organizer / deduplicator

Reads a file of new topic ideas and a file of topics already used, then
prints only the fresh ideas — the ones not already covered. Matching is
case-insensitive and ignores surrounding whitespace, so `Morning Routine`
and `morning routine` count as the same topic.

```bash
python3 topics.py ideas.txt --used used_topics.txt
```

Options:

- `--used FILE` — file with already-used topics, one per line
  (default `used_topics.txt`; if the file doesn't exist, every idea
  counts as fresh)

## Requirements

- Python 3.8+
- Nothing else — standard library only

## Why this exists

Content creation runs on small, boring logistics: *what* to post,
*when* to post it, and *have I already done this topic?* These two
scripts answer the second and third questions in a few seconds, from the
terminal, with files you can keep in any notes app or sync folder.

## License

MIT — see [LICENSE](LICENSE).
