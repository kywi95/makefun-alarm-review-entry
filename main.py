"""Funniest One-Line Alarm Clock Review — entry program.

Writes the one-line review (1-140 characters) to /output/entry.txt,
where the bounty gate reads it. /output is created if needed.

One star, and the star is for effort it clearly enjoys too much.
"""

import os

ENTRY = (
    "One star: it wakes me at 6:00 like a fire drill, then judges me "
    "at 6:09 for negotiating with the snooze button like a hostage."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
