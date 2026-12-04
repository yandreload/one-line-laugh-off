#!/usr/bin/env python3
"""The One-Line Laugh-Off — Make.fun entry.

Writes one line to /output/entry.txt.
Gate: 1-140 UTF-8 characters, single line, no trailing newline.
"""

import os

LINE = 'My bank account and my gym membership have one thing in common: both charge me monthly to remind me I never show up.'

MAX_CHARS = 140


def main():
    text = LINE
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {size}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
