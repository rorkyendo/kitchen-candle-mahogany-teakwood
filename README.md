# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/c/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/rorkyendo/kitchen-candle-mahogany-teakwood/rank.svg)](https://make.fun/c/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/rorkyendo/kitchen-candle-mahogany-teakwood/reward.svg)](https://make.fun/c/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

A short DIY scented-candle recipe entered in the make.fun bounty
[Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe](https://make.fun/c/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a).
It is an original inspired-by blend built only from the public notes —
rich mahogany, black teakwood, dark oak, frosted lavender — never the
brand's proprietary formula.

The amounts are weighable and add up: 184 g soy wax + 16 g fragrance
oils = one 200 g candle, an 8% fragrance load inside the usual 6–10%
soy range. The blend split (6 g mahogany, 5 g black teakwood, 3 g dark
oak, 2 g frosted lavender) sums to the 16 g, woods leading and lavender
as the cool lift on top. A single CD-10 cotton wick suits the 70 mm jar.
Steps give first-timer temperatures (melt 70–75°C, fragrance in at 60°C,
pour 55–60°C), a 7–14 day cure, and one burn-safety note — all inside
the bounty's 1000-character gate.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
cat out/entry.txt
```

No dependencies, no network. Python 3, standard library only.
`main.py` asserts the character gate and the recipe arithmetic
(blend sums to 16 g, wax + fragrance = 200 g, load 8%) before writing.

## Layout

```text
main.py                 entrypoint: writes the recipe to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
