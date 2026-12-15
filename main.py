#!/usr/bin/env python3
"""Write one technically true excuse for being late.

Competition gate (make.fun "technically true" entry): entry.txt must hold
exactly one line of 1-180 characters. main() asserts that gate before
writing, so a future edit to LINE can never silently produce an invalid
entry. Output goes to $MAKEFUN_OUTPUT_DIR when set, else /output when
writable, else ./output.
"""

import os
from pathlib import Path

FALLBACK_DIR = Path("./output")

LINE = (
    "I got here twenty minutes early — I just spent them asleep in my car "
    "downstairs, so technically I beat you all here, horizontally."
)


def output_dir() -> Path:
    """Pick the output directory without leaving probe files behind."""
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if configured:
        return Path(configured)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
    except OSError:
        return FALLBACK_DIR
    # os.access avoids creating/deleting a stray probe file in /output.
    return default if os.access(default, os.W_OK) else FALLBACK_DIR


def main() -> None:
    # Competition gate: one line, 1-180 characters. Fail loudly before
    # writing anything if the line is ever edited out of range.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert "\n" not in LINE, "entry must be a single line"
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
