#!/usr/bin/env python3
"""Entry for make.fun: It Works on My Machine: One Line Excuse.

Writes one line (at most 200 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that environment variable is set.
Standard library only, no network, fully deterministic.
"""

import os

ENTRY = (
    "It works on my machine — my .env still has SKIP_AUTH=true from March, "
    "so at 9:00 sharp I demoed our 'secure login' to the CEO; "
    "the password field was purely decorative."
)


def validate_entry(text):
    """Check the gate rules: 1-200 characters, one line, no double spaces."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def write_entry():
    """Validate ENTRY and write it, plus a trailing newline, to entry.txt."""
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
