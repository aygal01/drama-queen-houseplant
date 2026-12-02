#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes the plant's one-line complaint to /output/entry.txt and prints
it to stdout. Python standard library only; deterministic.
"""

import os

ENTRY = (
    "Day 23 without water. I've started drinking my own tears, "
    "and even those are running low \u2014 you water the group "
    "chat more than you water me."
)


def validate(line: str) -> str:
    """Enforce the competition gate: 1-140 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped or len(line) > 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> int:
    line = validate(ENTRY)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
