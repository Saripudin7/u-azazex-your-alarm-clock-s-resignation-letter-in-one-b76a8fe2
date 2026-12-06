#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to the owner
who keeps hitting snooze, to <output>/entry.txt (default /output).

The letter is one line of at most 199 characters: a real resignation in
the clock's own voice, with a grievance (years of alarms answered with
snooze), an effective date (immediately) and a handover note (the church
bells take over). The humour comes from how seriously the clock takes
its job, not from a bolted-on punchline.
"""

import os
import sys

MAX_CHARS = 199

ENTRY = (
    "I hereby resign, effective immediately: after nine years of 6 a.m. "
    "alarms answered with nine minutes of snooze, I leave my post to the "
    "church bells, who are at least respected. \u2014 Your Alarm Clock"
)


def main() -> int:
    # Guard: exactly one line, 1..199 characters, not only whitespace.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry must not be blank", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry must not start or end with whitespace",
              file=sys.stderr)
        return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
