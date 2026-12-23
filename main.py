#!/usr/bin/env python3
"""One-line excuse, told by the alarm clock itself.

This tiny entry answers the bounty with a single joke in the voice of
the clock that gave up ringing: it snoozed right back. The script does
nothing clever at run time — it checks the frozen sentence, then drops
it, plus one trailing line break, into entry.txt inside the output
folder (/output when present, otherwise $MAKEFUN_OUTPUT_DIR, otherwise
an output folder next to this file).

Only the standard library is used, and the result never varies: the
same sentence goes in, so the same bytes always come out.
"""

import os
import sys
from pathlib import Path

# The frozen joke. Counted at 132 characters, em dash included, and
# deliberately stored in one place so no run can ever drift away from
# the wording the bounty asked for. validate_line() below re-checks
# that shape on every single run before anything is written.
LINE = "I rang once, you hit snooze, so I hit snooze back — turns out the button works both ways, and honestly, I liked it more than you do."

MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"


def validate_line(text: str) -> str:
    """Reject anything that would break the one-line, link-free rules.

    Checks run longest-first here: length, then links, then line breaks,
    then emptiness, then encodability. The checked text is handed back
    unchanged so callers can chain straight into writing it.
    """
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"line is {len(text)} chars, above the {MAX_CHARS}-char cap"
        )
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("line must not include a URL")
    if "\n" in text or "\r" in text:
        raise ValueError("line must fit on exactly one line")
    if not text.strip():
        raise ValueError("line must not be blank")
    text.encode("utf-8")
    assert len(text) == 132, "pinned line must stay 132 characters"
    return text


def resolve_output_dir() -> Path:
    """Pick where entry.txt lands, honouring the usual overrides."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default_root = Path("/output")
    if default_root.is_dir() and os.access(default_root, os.W_OK):
        return default_root
    return Path(__file__).resolve().parent / "output"


def write_line(text: str, folder: Path) -> Path:
    """Create the folder if needed and store the line plus one newline."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / ENTRY_FILENAME
    target.write_text(text + "\n", encoding="utf-8", newline="\n")
    return target


def main() -> int:
    checked = validate_line(LINE)
    destination = write_line(checked, resolve_output_dir())
    print(f"wrote {len(checked)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
