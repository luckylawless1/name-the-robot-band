#!/usr/bin/env python3
"""Name the Robot Band - make.fun entry.

Writes one funny robot band name plus a few words on its hit song
to /output/entry.txt (gate: UTF-8 text, 1-200 characters).
"""

import os

ENTRY = 'The Roombas - hit single "Suck It Up, Buttercup."'


def main() -> None:
    # Enforce the competition gate in the program itself: UTF-8 text,
    # 1 to 200 characters, not only white space.
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        raise SystemExit("entry violates the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
