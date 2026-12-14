#!/usr/bin/env python3
"""Write a one-line excuse from an alarm clock."""

import os
from pathlib import Path

LINE = (
    "I tried to wake you, but you buried me under laundry, "
    "and by 7:04 I had accepted my new job as a very punctual sock."
)


def main() -> None:
    assert len(LINE) <= 200, "excuse must be at most 200 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
