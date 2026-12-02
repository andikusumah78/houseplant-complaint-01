#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program (pure stdlib).

Writes a single text message from a houseplant to its owner after a week
without water to /output/entry.txt. One line, at most 20 words, 1-140 chars.

The line (19 words, 91 characters):
    Day seven, no water. I asked the cactus for a sip and it laughed.
    The cactus laughed at me.
"""

import os

LINE = (
    "Day seven, no water. I asked the cactus for a sip and it laughed. "
    "The cactus laughed at me."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
