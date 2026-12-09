#!/usr/bin/env python3
"""Write the funniest single excuse for arriving late to /output/entry.txt.

The joke: a cat staging a tiny sit-in on the car keys, lifting the ransom
only after a can of tuna is opened. It is specific and concrete (keys, cat,
tuna), it twists a stock lateness excuse into something nobody has heard
before, and it is the sort of thing a real person could actually say while
walking in late — the cat really did do it, the tuna really was the price.

The program is deterministic and standard-library only: no network, no
input, no randomness. It always writes the same bytes.
"""

import sys

EXCUSE = (
    "Sorry I'm late \u2014 my cat sat on my car keys and refused to move "
    "until I opened a can of tuna."
)

MAX_CHARS = 140
OUT_PATH = "/output/entry.txt"


def clean(text):
    """Return the excuse as exactly one line inside the character cap."""
    line = " ".join(text.split())
    if not line:
        sys.exit("excuse must not be empty")
    if len(line) > MAX_CHARS:
        sys.exit("excuse is %d chars, over the %d cap" % (len(line), MAX_CHARS))
    if "late" not in line.lower():
        sys.exit("excuse must say the author is late")
    if line.count(".") != 1 or not line.endswith("."):
        sys.exit("excuse must be exactly one sentence")
    return line


def main():
    excuse = clean(EXCUSE)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print("%s (%d chars)" % (excuse, len(excuse)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
