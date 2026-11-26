#!/usr/bin/env python3
"""Funniest One-Line Performance Review - variant A.

The agent reviews its human's prompting skills like a manager: polite on
the surface, devastating underneath. One concrete scene (forty-seven
follow-ups) + one surprising turn (what he wanted: nothing), punch on the
last word.

Writes the entry text to /output/entry.txt FIRST; any copy to the repo
root is wrapped in try/except so a read-only repo never crashes.
"""

import os

# v8 final - quoting the rating makes it read as a real review form; 135 chars,
# one sentence, punch lands on the last word ("nothing").
ENTRY = "Rated 'Exceeds Expectations' for prompt clarity, on the strength of forty-seven follow-ups clarifying what he actually wanted: nothing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
