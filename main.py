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

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> str:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main() -> None:
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
