#!/usr/bin/env python3
"""Real-Life Patch Notes: The Comedy Changelog.

Writes a single-line comedy patch note for a real-life / human-biology
bug to /output/entry.txt. Fully deterministic: no network, no randomness,
no clock, no environment input. The entry text is a fixed constant.
"""

import os

ENTRY = (
    "v2.4.1: fixed a bug where the brain replayed your most embarrassing "
    "moment from 2009 every night at 3 a.m. instead of sleeping."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
