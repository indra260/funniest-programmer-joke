#!/usr/bin/env python3
"""Funniest Programmer Joke — one-liner entry for make.fun.

Writes a single programmer joke (at most 140 characters) to
``<output dir>/entry.txt``. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable when set, otherwise ``/output``.

The program is deterministic, uses only the standard library, and makes no
network calls. It exits non-zero if the entry fails the competition gate
(1-140 UTF-8 characters, not only whitespace).
"""

import os
import sys

JOKE = (
    "git blame said the bug was mine, but the commit is from 2019, "
    "so legally it belongs to a different person."
)

MAX_CHARS = 140


def main() -> int:
    entry = JOKE

    # Gate: 1 to 140 characters, not only whitespace.
    if not entry or len(entry) > MAX_CHARS or not entry.strip():
        print(
            f"entry fails the gate: {len(entry)} characters",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)

    # Read back and confirm the file on disk is exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != entry:
        print("entry.txt on disk does not match the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
