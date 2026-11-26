#!/usr/bin/env python3
"""The Moon Gets One Star — writes the winning one-star review to /output/entry.txt.

Deterministic: the same single line on every run, 106 characters, no trailing
newline, so the sealed gate (1-120 UTF-8 characters) always passes.
"""

import os

ENTRY = "One star. Four billion years old and still no atmosphere, no water, no apology. Worst landlord in the sky."


def main():
    text = ENTRY
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text and text == text.strip(), "entry must be one line, no leading/trailing space"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
