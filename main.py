#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the Missed the 9 AM Call one-line excuse contest.

Writes the excuse (103 characters, one line) to /output/entry.txt as UTF-8.
"""

import os

ENTRY = (
    "I joined your 9 AM an hour early, alone \u2014 the invite was in your "
    "timezone, so I attended the rehearsal."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
