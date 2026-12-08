#!/usr/bin/env python3
"""Houseplant's one-line performance review of its owner.

Writes a single line (<=199 chars), in the plant's own voice, to
/output/entry.txt. The plant files a formal complaint: it was hired for
indirect light and weekly water, and got a dark corner plus a manager who
Googles "why is my plant dying" while standing right over it.
"""

import os

LINE = (
    "Formal complaint: hired for indirect light and weekly water; "
    "got a dark corner and a manager who Googles 'why is my plant "
    "dying' while standing over my pot."
)


def main() -> None:
    # Never remove /output itself (the grader mounts it root-owned);
    # only create it if missing and write the file inside it.
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
