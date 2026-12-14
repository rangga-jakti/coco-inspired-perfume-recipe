import os

RECIPE = """HEAVY-BASE STIR, COLD-CITRUS TOP-OFF: COCO-INSPIRED EDP (10.0g = 100%)
0.01g scale (FO = fragrance oil):
Base 3.7g/37%: white musk FO 1.6g/16%, patchouli EO 1.2g/12%, vanilla FO 0.6g/6%, vetiver EO 0.3g/3%.
Heart 3.3g/33%: May rose FO 1.4g/14%, jasmine FO 1.1g/11%, lychee FO 0.8g/8%.
Top 3.0g/30%: bergamot FCF EO 1.6g/16%, Sicilian orange EO 1.4g/14%.
1. Stir base in glass vial until uniform; patchouli-musk floor carries drydown.
2. Add heart to same vial, swirl gently, never heat; lychee keeps flowers bright.
3. Chill citrus 30 minutes, add last to limit evaporation, cap at once.
4. Mix 10.0g concentrate + 40.0g perfumer's alcohol = 50g, 20% EDP. Macerate 14 days dark/cool, shake weekly.
Bergamot FCF avoids phototoxicity. Patch-test 24h, keep from flame. Inspired-by, not original."""

NOTES = (
    "orange",
    "bergamot",
    "rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
)


def main():
    """Validate the recipe card, then write it unchanged as entry.txt.

    Beyond note coverage, the checks pin the 10.0g = 100% concentrate basis,
    the 20% EDP dilution, and the safety lines, so edits stay weighable.
    """
    assert isinstance(RECIPE, str) and RECIPE == RECIPE.strip()
    assert 1 <= len(RECIPE) <= 800
    assert "10.0g = 100%" in RECIPE and "20% EDP" in RECIPE
    assert "Bergamot FCF avoids phototoxicity." in RECIPE
    assert "Inspired-by, not original." in RECIPE
    lowered = RECIPE.lower()
    for note in NOTES:
        assert note in lowered, note

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
