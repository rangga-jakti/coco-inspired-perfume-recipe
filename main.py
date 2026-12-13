"""DIY perfume recipe inspired by Coco Mademoiselle's public notes.

Writes one short recipe (800 characters or fewer) to /output/entry.txt
for the make.fun judge.
"""

import os

RECIPE = """Base-First, Citrus-Last: 10 ml Coco-Inspired Roller

You need: 10 ml roller, dropper, 7.5 ml perfumer's alcohol (or 190-proof vodka), oils below.

1. Base first, into the bottle: patchouli 3 drops, vetiver 2, vanilla 5, white musk 6. This dark, powdery floor lasts on skin.
2. Heart next: May rose 6, jasmine 5, lychee 4. Roll gently 30 seconds; lychee keeps the flowers bright, not soapy.
3. Citrus last, split-top trick: Sicilian (sweet) orange 4 and bergamot FCF 3 now. Cap, rest 24 hours in a dark drawer, then add orange 3 and bergamot 2. The second citrus splash restores the fresh opening alcohol usually dulls.
4. Top up with alcohol, roll 30 seconds, patch-test your wrist, wear within a week for the brightest sparkle. Keep from flame. Inspired-by blend, not the original formula."""


def validate(text):
    if not 1 <= len(text) <= 800:
        raise ValueError("entry must be 1 to 800 characters")
    for note in (
        "orange", "bergamot", "rose", "jasmine", "lychee",
        "patchouli", "vetiver", "vanilla", "white musk",
    ):
        if note not in text.lower():
            raise ValueError(f"missing public note: {note}")
    return text


def main():
    text = validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
