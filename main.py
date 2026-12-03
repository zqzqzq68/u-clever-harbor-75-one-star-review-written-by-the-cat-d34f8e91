#!/usr/bin/env python3
"""Write the cat's one-star review to /output/entry.txt.

The review is a fixed string, so the entry is deterministic by design:
every run writes the same bytes.
"""

import os

REVIEW = "One star. I sat on his keyboard to help with the meeting, and he repaid my help by blaming me for every typo."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
