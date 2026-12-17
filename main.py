#!/usr/bin/env python3
"""Cat's Out-of-Office: write the cat's one-line auto-reply to /output/entry.txt.

Pure standard library. The gate wants UTF-8 text of 1-200 characters,
not only whitespace, so the line is validated before anything is written.
"""

import os
import sys

LINE = (
    "Auto-reply: Mark's on vacation in Lisbon until Monday; I have his chair "
    "and 214 unread emails — the ones that smell like meetings get deleted first."
)


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no embedded newline")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} characters, gate allows 1-200")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
