#!/usr/bin/env python3
"""Entry for 'Your Cat's Name and Why It's Called That: One Line'.

Writes one line of plain text to /output/entry.txt: the cat's name and
the real reason behind it. Deterministic: no input, no clock, no network.
"""

import os

ENTRY = "Doug \u2014 because the vet wrote 'dog' on his first form and we decided not to correct anyone."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate before writing: UTF-8 text of 1-280
    characters, a single line, not only whitespace."""
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
