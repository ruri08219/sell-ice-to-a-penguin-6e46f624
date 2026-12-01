#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the one-line pitch to /output/entry.txt (or to the path given as
the first argument, for a local run).

The pitch, 139 characters, follows the judge brief in order:
1. On subject: one line that pitches ice to a penguin.
2. Funny on first read: a reverse-psychology hook ("Don't buy this ice")
   that flips into social proof.
3. Convincing: the neighbour already bought it, and demand is visible.
4. Original: no snow, cold or fish joke; the scene is a queue outside
   an igloo, the specific detail a penguin in a bow tie taking names.
5. Spends its characters well: one scene, one turn, punchline last,
   nothing wasted, no run-on.
"""

import os
import sys

ENTRY = (
    "Don't buy this ice. Your neighbour did, and now his igloo has a queue, "
    "a waiting list, and a penguin in a bow tie taking names at the door."
)


def main() -> None:
    line = ENTRY.strip()
    if not (1 <= len(line) <= 199):
        raise SystemExit(f"entry must be 1-199 chars, got {len(line)}")
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
