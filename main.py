#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line to /output/entry.txt: a three-ingredient recipe with
the one small trick that makes it taste like fine dining. The sealed
scorer takes a single line of 1-160 UTF-8 characters.

The dish is cacio e pepe, which is honestly only spaghetti, black
pepper and Pecorino Romano. The trick that separates the glossy
restaurant version from the clumpy home one is toasting the cracked
pepper dry until it just smokes, then emulsifying the cheese with
starchy pasta water off the heat. The line names all three
ingredients, the trick, and the payoff in one breath.
"""

import os

LINE = (
    "Spaghetti, cracked pepper, Pecorino Romano: toast pepper till "
    "it smokes, toss off-heat with starchy pasta water into a gloss "
    "-- cacio e pepe, tastes like Rome."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 160:
        raise ValueError("entry line must be 1-160 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    # Three named ingredients, one trick, no list, no second line:
    # the whole recipe has to survive as a single breath.

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
