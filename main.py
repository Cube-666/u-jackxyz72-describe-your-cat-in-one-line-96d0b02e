#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line to /output/entry.txt (sealed scorer gate:
UTF-8, 1-200 chars) and prints it: a specific cat, a specific
ritual, and one recurring gift nobody asked for.
"""

import os

LINE = (
    "Sirena, a scar-nosed orange stray who adopted my porch, "
    "collects tuna like rent, headbutts only my left ankle, "
    "and leaves exactly one dead lizard on the mat every Tuesday."
)


def write_entry() -> str:
    """Write LINE to /output/entry.txt, falling back to ./output/entry.txt."""
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters; limit is 1-200"
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
