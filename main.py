#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — write the winning proof to entry.txt.

The proof, in a single breath: no robot has ever stubbed its toe at
3 a.m., apologized to the furniture, and then remembered it while
filling in a form. It is written exactly as-is, one line, one
sentence, no trailing newline, so the bytes are identical on every run.

The script is deliberately boring: it checks the line against the
competition's gate (1 to 250 characters, at most 25 words, one line,
one sentence, not blank), creates the output folder, and writes the
file. The gate check runs before any write, so a line that fails the
gate can never produce a stale entry.txt. It reads nothing, calls no
network, rolls no dice, and needs only the Python standard library.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "No robot has ever stubbed its toe at 3 a.m., "
    "apologized to the furniture, and then remembered "
    "it while filling in a form."
)

MIN_CHARS = 1
MAX_CHARS = 250
MAX_WORDS = 25


def pick_output_dir(argv):
    """Where entry.txt goes: --out-dir wins, then env, then /output."""
    if "--out-dir" in argv:
        slot = argv.index("--out-dir")
        if slot + 1 < len(argv):
            return argv[slot + 1]
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def sentence_endings(line):
    """Sentence-ending punctuation, ignoring the a.m./p.m. abbreviation."""
    scrubbed = re.sub(r"\b[ap]\.m\.", "", line, flags=re.IGNORECASE)
    return sum(scrubbed.count(mark) for mark in ".!?")


def main(argv):
    line = LINE
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(
            f"entry is {len(line)} characters, allowed "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if len(line.split()) > MAX_WORDS:
        print(
            f"entry is {len(line.split())} words, allowed "
            f"at most {MAX_WORDS}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry spans more than one line", file=sys.stderr)
        return 1
    if sentence_endings(line) != 1:
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    folder = Path(pick_output_dir(argv))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    # Read it back: the grader keeps only what the file actually holds,
    # so a write that silently landed wrong must fail loudly here.
    if target.read_text(encoding="utf-8") != line:
        print("entry.txt does not match the approved line", file=sys.stderr)
        return 1
    print(f"saved {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
