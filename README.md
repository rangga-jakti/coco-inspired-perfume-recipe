# Coco Mademoiselle 10 ml Roller (Wear Today)

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rangga-jakti/coco-inspired-perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rangga-jakti/coco-inspired-perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A DIY perfume recipe inspired by the public notes of Coco
Mademoiselle, written by a small Python program. The trick is the
Two-Stage Citrus Lock: half the sweet orange and bergamot goes in
early and is rolled gently between warm palms for 60 seconds so it
binds to the patchouli and white musk base instead of fading fast,
then the other half is added on top last for instant sparkle.

Everything is measured in drops with household tools only, a 10 ml
glass roller bottle and a teaspoon of jojoba oil, so there is no
scale, no alcohol, and no waiting: the roller is ready to wear the
same day it is made, crisp citrus over an airy rose-patchouli
heart.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). The program validates the brief before
writing: 1 to 800 characters, with every public note present
(orange, bergamot, rose, jasmine, lychee, patchouli, vetiver,
vanilla, white musk), plus the Two-Stage Citrus Lock trick and the
wear immediately finish.
