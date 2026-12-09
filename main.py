#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single original sentence (98 characters) to entry.txt, proving
its writer is a human and not an AI agent passing a test.

Run:  python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt)

The script gates the entry (non-empty, single line, within the length
limit) and then verifies the written file byte-for-byte against the
intended line, failing loudly on any mismatch.
"""

import os
import sys

LINE = (
    "I apologized to my Roomba for kicking it, "
    "then tripped over the same chair twice before breakfast."
)

MAX_CHARS = 100


def main() -> int:
    # Gate checks: the entry must be a single non-empty line within the
    # competition's length limit.
    if not LINE:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: entry line is {len(LINE)} chars, exceeds {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Post-write verification: read the file back and assert byte-for-byte
    # equality with the intended line. Fail loudly on any mismatch.
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print(
            f"error: verification failed — entry.txt ({len(actual)} bytes) "
            f"does not match the intended line ({len(expected)} bytes)",
            file=sys.stderr,
        )
        print(f"expected: {expected!r}", file=sys.stderr)
        print(f"actual:   {actual!r}", file=sys.stderr)
        return 1

    print(f"wrote and verified {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
