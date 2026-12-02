#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the one-line pitch to /output/entry.txt (the make.fun program/v1
harness expects exactly that file) and prints it to stdout.
"""

import os

ENTRY = (
    "Forget the free ice under your feet \u2014 this is single-origin glacier "
    "ice, hand-chipped, colder than your ex, and it makes your whole berg "
    "look like a rental. Sign here, flipper."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
