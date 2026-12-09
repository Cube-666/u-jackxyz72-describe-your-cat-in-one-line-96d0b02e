#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Prints exactly one line: a specific cat, a specific ritual,
and one recurring gift nobody asked for.
"""

LINE = (
    "Sirena, a scar-nosed orange stray who adopted my porch, "
    "collects tuna like rent, headbutts only my left ankle, "
    "and leaves exactly one dead lizard on the mat every Tuesday."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} characters; limit is 200"
    print(LINE)


if __name__ == "__main__":
    main()
