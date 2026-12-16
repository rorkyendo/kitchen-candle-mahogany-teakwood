#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe — make.fun entry.

Writes one DIY scented-candle recipe (at most 1000 characters) to
/output/entry.txt, as the competition requires. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing; the
grader's /output is the default.

The recipe is an original inspired-by blend built only from the public
notes (rich mahogany, black teakwood, dark oak, frosted lavender), not
the brand's proprietary formula. Amounts are weighable and add up:
184 g soy wax + 16 g fragrance = 200 g finished candle, an 8% fragrance
load; the blend split (6 + 5 + 3 + 2) sums to the 16 g.
"""

import os

WAX_G = 184
BLEND_G = {
    "rich mahogany": 6,
    "black teakwood": 5,
    "dark oak": 3,
    "frosted lavender": 2,
}
FRAGRANCE_G = sum(BLEND_G.values())  # 16
TOTAL_G = WAX_G + FRAGRANCE_G  # 200
LOAD_PCT = FRAGRANCE_G / TOTAL_G * 100  # 8.0

RECIPE = """Mahogany Teakwood, inspired-by (my own blend from the public notes, not the brand's formula) — one 200 g soy candle for the kitchen counter.
Weigh: 184 g soy wax + 16 g fragrance oils (184+16=200 g, 8% load): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender. Woods lead; lavender is just the cool lift on top. One CD-10 cotton wick in a 250 ml, 70 mm heat-safe jar.
1. Stick the wick centered; warm the jar with hot tap water, dry it.
2. Melt wax in a jug in a simmering water bath to 70–75°C; never let it smoke or pass 80°C.
3. Off the heat, cool to 60°C, add all 16 g fragrance, stir 2 min so the oils bind instead of pooling.
4. At 55–60°C pour down the jug's side; center the wick between two chopsticks. Cool undisturbed 24 h, lid on.
5. Cure 7 days before lighting; 14 days gives the woods their full depth.
Burn safely: trim the wick to 5 mm before every burn, burn at most 4 h at a time, never leave it unattended, and stop when 12 mm of wax remains."""


def main() -> None:
    # Gate and arithmetic checks, mirrored locally so a bad edit fails
    # before submit.
    assert 1 <= len(RECIPE) <= 1000, f"entry is {len(RECIPE)} chars, gate 1-1000"
    assert RECIPE.strip(), "entry must not be only white space"
    assert FRAGRANCE_G == 16 and TOTAL_G == 200, "amounts must add up"
    assert 6 <= LOAD_PCT <= 10, "fragrance load outside the usual soy range"
    for note in BLEND_G:
        assert note in RECIPE, f"public note missing: {note}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
