#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note.

A program/v1 entry: writes a single funny line -- the excuse note an
alarm clock would hand over on its owner's behalf -- to /output/entry.txt
(falling back to ./entry.txt when /output does not exist).

Pure standard library, deterministic, no network, no randomness.
"""

import os
import sys

# The entry: one line, in the alarm clock's own voice. The clock rang,
# got hit, rang again, got unplugged, and is now filing its note from
# inside the sock drawer -- escalation with a payoff, no stock snooze joke.
LINE = (
    "Dear boss: I rang. He hit me. I rang again. He unplugged me. "
    "I am writing this from inside the sock drawer."
)


def main() -> int:
    # Output files must be world-readable (mode 0644) for the grader.
    os.umask(0o022)

    text = LINE.strip()
    if not text:
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print("error: entry text exceeds 200 characters", file=sys.stderr)
        return 1

    # Single line, no trailing newline issues: write exactly the line.
    data = text.encode("utf-8")

    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(data)

    print(f"wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
