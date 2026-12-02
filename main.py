#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Entry for make.fun bounty u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.
The program writes one text message — the single line a thirsty houseplant
sends its owner after a week without water — to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The line itself. One text message, in the plant's own voice, after a week
# without water. The joke is a fresh image — a plant so thirsty it has
# started eating its own dust — with a second plant, the succulent next
# door, laughing at it. No photosynthesis gag, no "water me" plea, and the
# strongest word, "laughing", lands last.
LINE = (
    "Seven days, no water. I have started eating my own dust, "
    "and the succulent next door is laughing."
)


def check_line(text):
    """Hold the line to the competition gate: one line, 1-140 chars."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry line is empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if len(stripped) > 140:
        raise ValueError("entry is %d chars, over the 140-char gate" % len(stripped))
    if len(stripped.split()) > 20:
        raise ValueError("entry is over the 20-word limit")
    return stripped


def main():
    text = check_line(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print("wrote %d chars to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
