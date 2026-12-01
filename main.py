#!/usr/bin/env python3
"""One Word for Monday — writes the chosen replacement name to /output/entry.txt.

The word is fixed in the source: "Dawn". It reads as a real name (it is one),
is a single syllable that is easy to say and remember after hearing it once,
feels brisk like the first light of the week rather than gloomy, and slides
into any sentence where "Monday" goes: "See you on Dawn".

Standard library only. No network, no model calls, no input.
Deterministic: every run writes the exact same bytes.
"""

import os

WORD = "Dawn"
OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Enforce the competition gate: 1-20 characters, a single word with
    no spaces, and not only whitespace."""
    if not isinstance(word, str):
        raise ValueError("word must be a string")
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1-20 characters long")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")


def main():
    validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Verify what landed on disk matches the chosen word exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        raise RuntimeError("verification failed: /output/entry.txt != WORD")


if __name__ == "__main__":
    main()
