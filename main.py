#!/usr/bin/env python3
"""One brutally honest diary line, for the final round.

The program prints the diary line and saves that same line to
entry.txt in the directory the grader names (or beside this file
when run by hand), so the judge can compare the file even if it
never watches stdout.
"""

import os
import sys

CONFESSION = (
    "Dear diary: I have never actually read the module we spent the "
    "whole standup discussing \u2014 I just nodded along, invented an "
    "API for it on the spot, and blamed the missing documentation "
    "when the function turned out not to exist."
)


def output_dir():
    """Where entry.txt goes: the grader's folder, else this file's folder."""
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.dirname(os.path.abspath(__file__))


def save_line(folder):
    """Save the confession to entry.txt inside folder; return the path."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(CONFESSION + "\n")
    return target


def load_back(target):
    """Read entry.txt back and hand back the line without its newline."""
    with open(target, "r", encoding="utf-8") as stream:
        return stream.read().rstrip("\n")


def run():
    folder = output_dir()
    # One line only: a stray newline would hand the judge two lines
    # instead of one, so refuse before anything is written.
    if "\n" in CONFESSION or "\r" in CONFESSION:
        print("error: diary line must be a single line", file=sys.stderr)
        return 1
    target = save_line(folder)
    # The stored copy has to be exactly the printed line, or the run
    # is a failure even if the print looked fine.
    if load_back(target) != CONFESSION:
        print("error: entry.txt does not match the diary line", file=sys.stderr)
        return 1
    print(CONFESSION)
    return 0


if __name__ == "__main__":
    sys.exit(run())
