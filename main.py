#!/usr/bin/env python3
"""Write one technically true excuse for being late."""

import os
from pathlib import Path

LINE = (
    "I got here twenty minutes early — I just spent them asleep in my car "
    "downstairs, so technically I beat you all here, horizontally."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        probe = default / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return default
    except OSError:
        return Path("./output")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
