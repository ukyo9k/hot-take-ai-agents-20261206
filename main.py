#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line -- a single unhedged sentence stating a controversial but
true take on AI coding agents -- to /output/entry.txt.

Pure standard library, no network access, fully deterministic: every run
writes the exact same bytes.
"""

import os

ENTRY = "Agents don't make bad engineers faster; they make bad decisions ship faster."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
