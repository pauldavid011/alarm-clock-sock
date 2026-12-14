"""Write one alarm-clock excuse in the clock's own voice.

The joke: buried under laundry, the clock accepts a new job as a very
punctual sock. It avoids the first entrant's dream-role twist, snooze
counting and burnt-out-employee ending.
"""

import os

ENTRY = (
    "I tried to wake you, but you buried me under laundry, and by 7:04 "
    "I had accepted my new job as a very punctual sock."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
