#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left in the
box that nobody took, to entry.txt.

Usage:
    python3 main.py [--help]
    MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py

The entry is written verbatim (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable is
unset.
"""

import argparse
import os
import sys

# The entry: one line, in the voice of the last slice of pizza left in the
# box that nobody took.
ENTRY = (
    "The lid closed on me Friday; since then my only visitors are the "
    "fridge light and the guy who opens it, sighs, and orders takeout."
)

# The competition gate: 1 to 140 characters, UTF-8 text, not only whitespace.
MAX_CHARS = 140


def validate(text: str) -> None:
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace, and this entry must be a single line.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate requires 1 to "
            f"{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def output_path() -> str:
    """Return the path of entry.txt for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Write the 'Last Slice, One Line' entry to entry.txt "
            "(one line, at most 140 characters)."
        )
    )
    parser.parse_args()

    try:
        validate(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read the file back and verify it holds exactly the intended line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print(
            "verification failed: entry.txt does not match the entry",
            file=sys.stderr,
        )
        return 1
    try:
        validate(written)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
