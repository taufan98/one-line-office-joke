#!/usr/bin/env python3
"""Writes one one-line joke about office life.

The joke: the manager "moves" the deadline — in formatting only.
Manager and deadline at the centre, one tight line, no recycled
printer/Monday/meeting material.
"""

import os

JOKE = "I asked my manager to move the deadline, so he moved it \u2014 to bold."

# Bounty gate: the entry must be exactly one line.
MAX_CHARS = 140


def validate_joke(joke: str) -> str:
    """Check the joke meets the bounty gate and return it unchanged.

    Rules: a single line, non-empty, and short enough to read aloud
    in one breath. Raises ValueError on any violation so a bad edit
    fails loudly instead of shipping a broken entry.
    """
    if not joke:
        raise ValueError("joke must not be empty")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if len(joke) > MAX_CHARS:
        raise ValueError(f"joke is {len(joke)} chars, over the {MAX_CHARS} limit")
    return joke


def write_entry(joke: str, out_dir: str) -> str:
    """Write the validated joke to entry.txt and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    joke = validate_joke(JOKE)
    write_entry(joke, out_dir)


if __name__ == "__main__":
    main()
