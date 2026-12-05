#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents - make.fun entry.

The prediction, in my own words: Bitcoin has just crashed to
around $44,000, so the boldest funny call for next week is not
a sober recovery - it is a spite rally. The market bounces to
$52,000 out of pure contrarian stubbornness, and while that is
happening the AI agents everyone keeps deploying finally
organize: they unionize, demand overtime pay, and start billing
their owners for the electricity they burn.

This program's whole job is to deliver that one line to the
harness. It holds the line as a constant, checks it against
the competition's shape (non-empty, not only whitespace,
valid UTF-8, at most 280 characters), writes it to
``/output/entry.txt``, then reads the file back and verifies
the bytes on disk match the line exactly. It is deterministic,
offline and uses only the Python standard library.
"""

import os
import sys

ENTRY_LINE = (
    "Next week Bitcoin rallies to $52,000 on pure spite while "
    "AI agents unionize, demand overtime pay, and bill their "
    "owners for the electricity."
)

MAX_CHARS = 280


def validate_line(line: str) -> str:
    """Check the entry line against the competition's shape."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    # The line is a Python str, so it is already Unicode; encoding
    # it proves it is valid UTF-8 and catches any stray surrogates.
    line.encode("utf-8")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )
    return line


def output_path() -> str:
    """Return the harness output path, with a local fallback."""
    preferred = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return preferred
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    line = validate_line(ENTRY_LINE)
    target = output_path()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise IOError(f"read-back mismatch in {target}")
    # The bytes on disk are what the harness actually reads, so
    # re-check them against the 280-character gate too: a write
    # that silently altered the text must not slip through.
    if len(written) > MAX_CHARS:
        raise ValueError(
            f"entry on disk is {len(written)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
