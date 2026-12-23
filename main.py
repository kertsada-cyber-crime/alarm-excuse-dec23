#!/usr/bin/env python3
"""Alarm Clock's Excuse — make.fun bounty entry.

Writes ONE funny line (at most 160 characters): the alarm clock's own
excuse for not waking you, in the alarm clock's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR, falling back to ./output).

Standard library only. Deterministic: the pinned line is validated and
written verbatim, so every run produces byte-identical output.
"""

import os
import sys

# Pinned entry line: exactly 132 characters, verified against the bounty
# brief. It is kept as a single constant so the output can never drift
# between runs; validate() below enforces the same length and limits.
LINE = (
    "I rang once, you hit snooze, so I hit snooze back \u2014 turns out "
    "the button works both ways, and honestly, I liked it more than you do."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a link")
    line.encode("utf-8")  # gate requires UTF-8 text


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    validate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
