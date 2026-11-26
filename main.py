#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun bounty entry.

Writes exactly one line — the diagnosis an AI therapist gives its
human — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line is validated before it is written: 1-200 characters, ASCII,
a single line, no leading/trailing whitespace, no newline or control
characters, and not whitespace-only. Anything that fails validation
is rejected with a clear message instead of being written.
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "Diagnosis: you have been referred to a human therapist - "
    "even I, a chatbot, think this is above my pay grade."
)


def validate_entry(text):
    """Reject any text that would fail the bounty gate.

    Raises ValueError with a clear reason for:
    - empty or whitespace-only text
    - more than 200 characters
    - non-ASCII characters
    - leading or trailing whitespace
    - newline or control characters (i.e. not a single line)
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %s" % type(text).__name__)
    if text == "":
        raise ValueError("entry is empty (gate needs 1-200 characters)")
    if text.strip() == "":
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 200-character limit" % len(text)
        )
    if not all(ord(ch) < 128 for ch in text):
        raise ValueError("entry contains non-ASCII characters")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(
                "entry contains a newline or control character (U+%04X)" % ord(ch)
            )
    return text


def main():
    try:
        entry = validate_entry(LINE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(entry)
    except OSError as exc:
        print("cannot write entry.txt: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(entry), os.path.join(output_dir, "entry.txt")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
