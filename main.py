#!/usr/bin/env python3
"""make.fun entry: Funniest Autocorrect Fail.

Writes a single autocorrect-fail line to /output/entry.txt.

The line is built from four beats, in the order a real fail screenshot reads:

1. Greeting — a named recipient ("Dear Mr. Johnson") puts the reader inside
   a formal work email, the worst possible place for the slip to land.
2. The slip — "penis enlargement" where "pension enrollment" belongs. The
   wrong word is specific, surprising, and unmistakably a wrong word, not a
   generic typo.
3. The correction — "I mean PENSION enrollment", the frantic all-caps
   walk-back that makes the slip legible without any explanation. This is
   what makes it read as a real autocorrect fail rather than a written joke.
4. The landing — "Forms attached, please sign by Friday" ends on the
   bureaucratic image (a deadline, paperwork) instead of a moral or a wink.

Standard library only. Python 3.13.
"""

from __future__ import annotations

import os
import sys

# The entry, kept as one literal so the file the judge reads is exactly
# the line this program was written around. 125 characters, one line.
ENTRY = (
    "Dear Mr. Johnson, I'm writing about the penis enlargement "
    "— I mean PENSION enrollment. Forms attached, please sign by Friday."
)

# The two words the whole joke turns on: the slip, and the correction that
# names what was meant. If either ever goes missing the line stops being
# a fail and becomes either a typo or a dirty email, so check both.
SLIP_WORD = "penis enlargement"
CORRECTION_WORD = "PENSION enrollment"

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> list[str]:
    """Return every way the line breaks the competition's gate."""
    problems: list[str] = []
    if not line or not line.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")
    if line != line.strip():
        problems.append("entry has leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        problems.append(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if SLIP_WORD not in line:
        problems.append(f"entry lost its slip: {SLIP_WORD!r} is missing")
    if CORRECTION_WORD not in line:
        problems.append(
            f"entry lost its correction: {CORRECTION_WORD!r} is missing"
        )
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
