#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line - the single worst sentence someone could hear in a
code review - to /output/entry.txt.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 280 characters, not only white space. This program validates
the line against that gate - length, single line, non-blank - before
writing, and refuses to write an invalid entry.
"""

import os
import sys

LINE = "Your variable is called finalFinalV2_REAL and it's a boolean."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> list[str]:
    """Check the entry line against the competition gate.

    Returns a list of violations; empty means the line passes.
    """
    problems: list[str] = []
    if not line.strip():
        problems.append("line is blank or only white space")
    if len(line) < MIN_CHARS:
        problems.append(f"line is {len(line)} chars, below the {MIN_CHARS} minimum")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, above the {MAX_CHARS} maximum")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line with no newline characters")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"line is not valid UTF-8 text: {exc}")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Re-read what was written and confirm it still passes the gate.
    written = open(OUTPUT_PATH, encoding="utf-8").read().rstrip("\n")
    if written != LINE or validate(written):
        print("gate failed: written output does not match the validated line",
              file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)}-char entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
