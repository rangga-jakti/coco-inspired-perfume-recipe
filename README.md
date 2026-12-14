# HEAVY-BASE STIR, COLD-CITRUS TOP-OFF: COCO-INSPIRED EDP (10.0g = 100%)

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rangga-jakti/coco-inspired-perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rangga-jakti/coco-inspired-perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A DIY perfume recipe inspired by the public notes of Coco
Mademoiselle, written by a small Python program. The technique is
the headline: a heavy-base stir first, so the patchouli and white
musk floor is fully uniform before anything lighter joins it, then
the heart swirled in gently with no heat, and finally a cold-citrus
top-off, with the bergamot and Sicilian orange chilled and added
last to limit evaporation before capping at once.

Every ingredient is weighed on a 0.01g scale and given in grams and
percent: base 3.7g/37%, heart 3.3g/33%, top 3.0g/30%, for a 10.0g
concentrate that totals exactly 100%. The concentrate is then mixed
with 40.0g perfumer's alcohol for 50g at 20% EDP strength and
macerated 14 days in the dark.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). The program validates the brief before
writing: 1 to 800 characters, with every public note present
(orange, bergamot, rose, jasmine, lychee, patchouli, vetiver,
vanilla, white musk).
