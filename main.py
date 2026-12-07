#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - make.fun entry.

Writes exactly one line of GPS dialogue to /output/entry.txt.

The joke: a navigation unit that is itself completely lost stays
cheerfully, professionally confident and directs the driver off the
road into a cornfield - then cites its credentials to back it up.
The humour comes from the situation plus the machine's unshaken
confidence, in the calm register a GPS actually speaks in.
"""

import os
import sys

LINE = "In 200 metres, turn left into the cornfield. Trust me \u2014 I went to school for this."

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Never remove the output directory: the grader mounts it and runs
    # as an unprivileged user, so deleting it would fail the run.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
