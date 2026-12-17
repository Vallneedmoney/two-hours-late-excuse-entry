"""Two Hours Late, One Perfect Excuse — make.fun bounty entry (22 words, 126 bytes)."""

import os

ENTRY = "Sorry boss, I woke at 7, blinked once professionally, and it's 9:04 — I'm in the car wearing one shoe and yesterday's shirt."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
