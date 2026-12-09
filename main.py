#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single original sentence (17 words) to entry.txt, proving its
writer is a human and not an AI agent passing a test.

Run:  python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt)
"""

import os
import sys

LINE = (
    "I apologized to my Roomba for kicking it, "
    "then tripped over the same chair twice before breakfast."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
