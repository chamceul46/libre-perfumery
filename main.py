#!/usr/bin/env python3
"""Write the Kitchen Perfumery Libre entry text to entry.txt."""

import os

ENTRY_TEXT = """Libre-inspired (150 g)
Top (12 g): 5 g lavender, 4 g mandarin, 2 g blackcurrant, 1 g petitgrain
Heart (12 g): 4 g lavender, 5 g orange blossom, 3 g jasmine
Base (16 g): 5 g musk, 5 g vanilla, 4 g cedar, 2 g ambergris
Oils 40 g | Perfumer's alcohol 110 g | Total 150 g
Steps: 1) Zero a glass bottle on a 1 g scale. 2) Add base, heart, then top, swirling after each. 3) Add alcohol, cap, shake 20 seconds.
Maceration: 3 weeks in an amber bottle, cool dark drawer.
Patch-test: one small dab of the diluted blend on your inner arm, wait 24 hours."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
