#!/usr/bin/env python3
"""Write the one-line bathroom-mirror note to entry.txt.

The bounty gate is deliberately narrow: a single line of at most
140 characters, with no padding at either end. This program keeps
the chosen note in one constant, checks it against that gate
before writing anything, and drops the result into the output
folder it is given (or /output when no folder is passed). A bad
argument count exits 2; a gate failure exits 1 and writes nothing.
"""

import os
import sys

ENTRY = (
    "When flu flattened me, you built a pillow fort, passed soup "
    "through the drawbridge, charging one kiss per bowl. "
    "Breakfast, castle staff."
)

# Bounty gate: entry.txt holds exactly one line of 1-140 chars.
MAX_CHARS = 140


def check_note(note):
    """Return a list of gate problems; an empty list means it passes."""
    problems = []
    if not note:
        problems.append("note is empty")
    if "\n" in note or "\r" in note:
        problems.append("note must be a single line")
    if len(note) > MAX_CHARS:
        problems.append(
            "note is %d chars, over the %d char limit"
            % (len(note), MAX_CHARS)
        )
    if note != note.strip():
        problems.append("note has leading or trailing spaces")
    return problems


def main(argv):
    if len(argv) > 2:
        print(
            "usage: python3 main.py [output_dir]", file=sys.stderr
        )
        return 2

    out_dir = argv[1] if len(argv) == 2 else "/output"

    problems = check_note(ENTRY)
    if problems:
        for problem in problems:
            print("gate failed: " + problem, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    print(ENTRY)
    print("%d chars (limit %d)" % (len(ENTRY), MAX_CHARS))
    print("wrote " + out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
