#!/usr/bin/env python3
"""The One-Line Laugh-Off — one line, one laugh, no room to hide.

Make.fun entry: it prints a single funny line and writes it, byte for byte,
to /output/entry.txt. The gate is tight: 1-140 UTF-8 characters, one line,
no leading or trailing whitespace, no trailing newline in the file.
"""

import os
import sys

LINE = "My bank account and my gym membership have one thing in common: both charge me monthly to remind me I never show up."

MAX_UTF8 = 140


def check_line(text):
    """Raise when the line breaks the one-line, 1-140 char gate."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_UTF8:
        raise ValueError(f"line must be 1-{MAX_UTF8} UTF-8 chars, got {size}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no newlines allowed")
    if text != text.strip():
        raise ValueError("line must have no leading or trailing whitespace")


def save_line(text, path="/output/entry.txt"):
    """Write the line exactly as-is: UTF-8, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    # Validate first, then save: a broken line must never reach the file.
    check_line(LINE)
    save_line(LINE)
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    main()
