#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to the owner
who keeps hitting snooze, to <output>/entry.txt (default /output).

The letter is one line of at most 199 characters: a real resignation in
the clock's own voice, with a grievance (nine years of alarms answered
with snooze), an effective date (immediately) and a handover note (the
church bells take over Monday). The humour comes from how seriously the
clock takes its job -- nine years of snooze is not a job, it is a
hostage situation -- not from a bolted-on punchline.

SPDX-License-Identifier: MIT
"""

import hashlib
import os
import sys

MAX_CHARS = 199

ENTRY = (
    "I hereby resign, effective immediately: nine years of 6 a.m. "
    "alarms answered with nine minutes of snooze is not a job, it is "
    "a hostage situation. Church bells take over on Monday. "
    "\u2014 Your Alarm Clock"
)

SIGNATURE = "\u2014 Your Alarm Clock"


def validate_entry(text: str) -> None:
    """Fail loudly unless the text is a valid one-line resignation.

    Guards, mirroring the competition gate plus the brief: exactly one
    line of 1..199 characters, no leading/trailing whitespace, valid
    UTF-8, printable characters only, no doubled spaces (economy of
    words), at least ten words so the letter is a real sentence and
    not a fragment, it must actually say it resigns, name the
    grievance (the snooze), and carry a handover or last day, and it
    must be signed in the clock's own voice.
    """
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    if any(not ch.isprintable() for ch in text):
        raise ValueError("entry must contain printable characters only")
    if len(text.split()) < 10:
        raise ValueError("entry must be at least ten words long")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit"
        )
    if "resign" not in text.lower():
        raise ValueError("entry must say it resigns")
    if "snooze" not in text.lower():
        raise ValueError("entry must name the grievance (the snooze)")
    if "take over" not in text.lower() and "monday" not in text.lower():
        raise ValueError("entry must carry a handover or a last day")
    if not text.endswith(SIGNATURE):
        raise ValueError("entry must end with the clock's signature")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back: the file must hold exactly the validated entry.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: written file differs from validated entry",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(ENTRY)} characters, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
