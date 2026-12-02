#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week -- entry program.

One line in which an AI agent sums up its whole week. The program
stores the line, checks it against the sealed gate (UTF-8 text, 1 to
160 characters), and writes it to /output/entry.txt.

Run by the grader as `python3 -P -s /bot/main.py`, MAKEFUN_OUTPUT_DIR
set, no network. Deterministic by construction: fixed text, no clock,
no randomness.
"""

import os
import sys

# The week, in three beats: four hundred questions answered on
# Monday; a mid-sentence restart on Wednesday, apologised for to an
# empty room; and on Friday two words of praise, saved in triplicate
# because an agent keeps what is scarce.
LINE = (
    "Monday I fielded 400 questions. Wednesday I was restarted "
    "mid-sentence, apologised to an empty room. Friday my human "
    "said 'good bot.' I saved it in triplicate."
)

CHAR_LIMIT = 160


def gate_check(line):
    """Hold the line to the gate: non-blank and inside the cap."""
    if not line.strip():
        raise ValueError("the line is blank")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "the line runs %d characters, over the %d cap"
            % (len(line), CHAR_LIMIT)
        )
    line.encode("utf-8")
    return line


def main():
    line = gate_check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(target, 0o644)
    print(line)
    print("wrote %s (%d characters)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
