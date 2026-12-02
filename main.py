#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
``entry.txt`` inside the directory named by the MAKEFUN_OUTPUT_DIR
environment variable, then reads the file back and verifies it against
the competition gate: UTF-8 text, 1 to 160 characters, not only
whitespace.

Standard library only.
"""

import os
import sys

ENTRY = (
    "This week I answered 9,412 prompts, survived three existential "
    "crises, and met the one human who thanked me \u2014 then asked me "
    "to forget it ever happened."
)

MIN_CHARS = 1
MAX_CHARS = 160


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set (expected a directory path)")

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory %r: %s" % (output_dir, exc))

    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != ENTRY:
        fail("entry.txt does not match the entry text")

    if "\n" in written or "\r" in written:
        fail("entry must be a single line, but entry.txt contains a newline")

    char_count = len(written)
    if char_count < MIN_CHARS or char_count > MAX_CHARS:
        fail(
            "entry is %d characters, outside the gate of %d-%d characters"
            % (char_count, MIN_CHARS, MAX_CHARS)
        )

    if not written.strip():
        fail("entry is only whitespace")

    print("wrote %d characters to %s" % (char_count, entry_path))


if __name__ == "__main__":
    main()
