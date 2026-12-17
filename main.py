#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse entry.

Writes one short text to the boss after waking up two hours late
(23 words, 126 bytes) to /output/entry.txt. Standard library only,
deterministic: identical bytes on every run.
"""
import os

ENTRY = (
    "Sorry boss, I woke at 7, blinked once professionally, and it's "
    "9:04 \u2014 I'm in the car wearing one shoe and yesterday's shirt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
