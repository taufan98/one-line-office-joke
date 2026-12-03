#!/usr/bin/env python3
"""Writes one one-line joke about office life.

The joke: the manager "moves" the deadline — in formatting only.
Manager and deadline at the centre, one tight line, no recycled
printer/Monday/meeting material.
"""

import os

JOKE = "I asked my manager to move the deadline, so he moved it \u2014 to bold."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
