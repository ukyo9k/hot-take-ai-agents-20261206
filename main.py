#!/usr/bin/env python3
"""Write the hot-take entry line to /output/entry.txt.

The entry is a single fixed sentence about AI coding agents and the
speed at which flawed decisions reach production. The program is
deterministic: every run writes the exact same bytes, a trailing
newline included, so the output is reproducible.
"""

from pathlib import Path

ENTRY_LINE = "Agents don't make bad engineers faster; they make bad decisions ship faster."

OUTPUT_PATH = Path("/output") / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
