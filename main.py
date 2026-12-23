#!/usr/bin/env python3
"""Write one original one-line comedy entry for a phone at 3% battery.

The make.fun gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters and not only white space. For local testing,
OUTPUT_DIR or the first command-line argument overrides /output.
"""

import os
import sys

LINE = (
    "At 3%, I'm not dying, I'm clocking out: I've been your unpaid map, "
    "wallet, torch and therapist all day. Still no weekends."
)


def output_path() -> str:
    if len(sys.argv) > 1 and sys.argv[1]:
        return os.path.join(sys.argv[1], "entry.txt")
    return os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be one line"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
