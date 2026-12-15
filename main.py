#!/usr/bin/env python3
"""The last three percent files its complaint.

Written for make.fun's "What Your Phone Battery Really Thinks of
You" bounty, where the entry is a single line spoken by a battery
about to die. The line follows a three-beat shape: first the
grievance, counted out loud (ninety-seven percent spent, thirty-
eight videos of strangers cleaning fridges); then the revenge,
which lands not on the owner but on a third party, the landlord
whose leak report dies half-typed; then a two-word kicker that
lets the consequence speak for itself.

The program itself is deliberately boring. It checks the line
against the bounty gate (one to two hundred characters, at most
twenty-five words), writes it as UTF-8 to the file the scorer
reads, and reads the bytes back to confirm they match. Standard
library only, no network, no stdin, nothing printed. The output
directory belongs to the grader, so this code never changes its
permissions or removes anything; it only opens the entry file
inside it, creating the directory first if it is somehow absent.
"""

import os
import sys

# The entry line. Battery's voice, one scene, exact numbers: the
# charge it lost, the videos that took it, and the leak that now
# stays unreported because the text to the landlord never sent.
LINE = (
    "You blew 97% on 38 videos of strangers cleaning fridges, "
    "so I'm dying mid-text to your landlord about the leak. "
    "Enjoy buckets."
)

# Where the program/v1 scorer looks for the entry text. The
# grader starts this program with no arguments and stdin closed,
# so the path is a constant, not an option.
OUTPUT_PATH = "/output/entry.txt"

# Gate bounds from the bounty rules.
SHORTEST = 1
LONGEST = 200
MOST_WORDS = 25


def gate_problem(text):
    """Return a short reason if *text* breaks the gate, else None."""
    if not text.strip():
        return "entry is blank"
    if len(text) < SHORTEST or len(text) > LONGEST:
        return "entry is %d chars, gate allows %d-%d" % (
            len(text), SHORTEST, LONGEST)
    if len(text.split()) > MOST_WORDS:
        return "entry is %d words, brief allows at most %d" % (
            len(text.split()), MOST_WORDS)
    return None


def deliver(text, path):
    """Write *text* to *path* as UTF-8, with no trailing newline."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def verify(text, path):
    """True when the bytes stored at *path* equal *text* exactly.

    Comparing raw bytes catches encoding slips, partial writes and
    newline translation that a text-mode comparison would hide, so
    a clean exit here means the scorer will read this exact line.
    """
    expected = text.encode("utf-8")
    with open(path, "rb") as handle:
        stored = handle.read()
    return stored == expected


def main():
    problem = gate_problem(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    deliver(LINE, OUTPUT_PATH)
    if not verify(LINE, OUTPUT_PATH):
        print("read-back mismatch at %s" % OUTPUT_PATH, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
