#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You.

Writes exactly one line - the funniest text message a dog would send its
owner if it had a phone - to /output/entry.txt.
"""

import os

ENTRY = "i buried your shoe in the yard. you will never find it. i forgot where it is too"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
