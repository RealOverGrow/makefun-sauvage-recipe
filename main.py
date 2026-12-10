#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes the winning DIY recipe to /output/entry.txt and asserts the
competition gate before writing: UTF-8 text of 1 to 1000 characters,
not only white space. No dependencies, no network.
"""

import os
import sys

# Gate (verbatim from the kit RULES.txt):
# /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
# not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000

RECIPE = """SAUVAGE-STYLE EDP - 30 ml at 12%
1. Base first: in amber glass weigh ambroxan 0.60 g, vanilla absolute 0.45 g, cedarwood 0.70 g.
2. Heart next: lavender 0.90 g, star anise 0.30 g, Sichuan pepper 0.45 g.
3. Top last: Calabrian bergamot 1.20 g. Total oils 4.60 g.
4. Pour in 25.4 g perfumer's alcohol (190 proof); cap, swirl 30 seconds.
5. Macerate 21 days at 18-22 C in the dark; swirl daily; smell on paper at day 7 and day 14.
6. Chill 24 h at 4 C, filter through coffee paper, top up alcohol to 30.0 ml.
7. Rest 48 h. Spray on paper first, never straight on skin.
8. Yield: 30 ml, about 450 sprays; label with the blend date.
NOTE: one drop is about 0.03 g if you have no scale; at day 14 add 0.10 g bergamot if the top smells flat.
SAFETY: patch-test one drop on the inner forearm, wait 24 h; keep skin dilution at or below 12%; bergamot is phototoxic - avoid sun 12 h after skin contact; alcohol is flammable - no flame, ventilate well; store dark, cool, out of reach of children."""


def main():
    text = RECIPE
    # Gate assertion: 1-1000 chars, not only whitespace, valid UTF-8.
    assert isinstance(text, str) and text.strip(), "gate: entry is empty or whitespace only"
    n = len(text)
    assert GATE_MIN_CHARS <= n <= GATE_MAX_CHARS, f"gate: {n} chars outside 1-1000"
    text.encode("utf-8")  # raises if not valid UTF-8
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path}: {n} chars (gate 1-1000: PASS)")


if __name__ == "__main__":
    main()
