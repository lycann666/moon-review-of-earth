#!/usr/bin/env python3
"""Moon's Review of Earth — make.fun entry.

Writes exactly one line (1-140 characters) in the voice of the Moon
reviewing Earth after watching it for four billion years, to
/output/entry.txt, then validates the output file.
"""

import os
import sys

ENTRY = (
    "I gave you tides, seasons, and a calendar. "
    "You gave me a conspiracy theory and a werewolf movie."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line: str) -> str | None:
    """Return an error message if the line breaks the entry rules, else None."""
    if not line:
        return "entry is empty"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line):
        return "entry contains a control character"
    if len(line) > MAX_CHARS:
        return f"entry is {len(line)} characters, over the {MAX_CHARS} cap"
    return None


def main() -> int:
    line = ENTRY.strip()
    error = validate(line)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Validate what was actually written, byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != (line + "\n").encode("utf-8"):
        print("error: written bytes differ from the entry", file=sys.stderr)
        return 1
    lines = raw.decode("utf-8").splitlines()
    if len(lines) != 1 or validate(lines[0]) is not None:
        print("error: written entry failed validation", file=sys.stderr)
        return 1

    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
