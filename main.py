#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one single-sentence excuse for arriving late to /output/entry.txt.
The line must stay under 140 UTF-8 characters so the sealed scorer marks
the entry valid, and it must read like something a real person would
actually say while walking in late -- specific enough to be funny,
believable enough to survive a second glance.
"""

import os

# The excuse. Drafted against three candidates and picked for the sharpest
# turn: a mundane delay (the bus stopping) escalated by an opponent nobody
# can argue with, then capped with a shrug that sells it as true.
EXCUSE = (
    "The bus driver stopped to argue with a goat, and honestly the goat "
    "was winning, so we all just waited."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line.encode("utf-8")) <= 140, "excuse must be 1-140 chars"
    assert line.count("\n") == 0, "excuse must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read it back and confirm what landed is exactly what we meant to say.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt does not match the excuse"
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
