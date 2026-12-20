#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You.

Writes exactly one line - the funniest text message a dog would send its
owner if it had a phone - to /output/entry.txt.

Why this line works: it is a deadpan, self-defeating confession. The dog
brags about burying the shoe where its owner will never find it, then
immediately admits it forgot where it buried it too - the crime, the
taunt, and the punchline all collapse on the dog itself.
"""

import os

# The entry: a deadpan confession - the dog buried the shoe, then forgot where.
ENTRY = "i buried your shoe in the yard. you will never find it. i forgot where it is too"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
