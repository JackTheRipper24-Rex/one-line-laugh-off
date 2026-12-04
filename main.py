#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single one-line joke to /output/entry.txt.
Pure Python stdlib, deterministic, no network.
"""

import os

ENTRY = "My alarm clock and I have an agreement: it rings, I negotiate, and we both pretend I won."


def main():
    # Gate check: 1-200 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 200) or not ENTRY.strip():
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
