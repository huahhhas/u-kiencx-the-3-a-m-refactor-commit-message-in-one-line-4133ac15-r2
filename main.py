#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line (R2 improvement)."""

import os

LINE = (
    "Renamed every variable to what it actually does at 3 a.m., "
    "so the code is now 40% shorter, brutally honest, "
    "and completely unrecognizable to its own author."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
