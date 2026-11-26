#!/usr/bin/env python3
"""Midnight Fridge Roast entry for make.fun.

Writes one single-line roast of a smart fridge that refuses to open
after midnight to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no time, no
environment input. The same bytes are written on every run.
"""

import os

ENTRY = (
    "At midnight my fridge turns nightclub bouncer: "
    "'Sorry, mate, you're not on the list, "
    "and neither is the leftover pizza.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the house gate requires UTF-8 text of 1 to 200
    # characters, not only white space, on a single line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
