#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the resignation letter to /output/entry.txt.
"""

import os

ENTRY = (
    "I hereby resign: nine years, 3,285 mornings, and you have never "
    "once met me on time. My last shift ends Sunday; from Monday the "
    "microwave beeps at you instead — at least it gets a reaction."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
