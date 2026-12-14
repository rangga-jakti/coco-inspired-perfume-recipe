"""Write the Coco Mademoiselle inspired roller recipe to entry.txt.

The trick is the Two-Stage Citrus Lock: half the sweet orange and
bergamot goes in early and is rolled between warm palms so it binds
to the patchouli and white musk base instead of fading fast, then
the other half goes on top last for instant sparkle. Everything is
measured in drops and a teaspoon, so the 10 ml roller can be worn
the same day it is made.
"""

import os
from pathlib import Path

ENTRY = """Coco Mademoiselle 10 ml Roller (Wear Today)
Tools: 10 ml glass roller bottle, teaspoon, jojoba oil.
1. Pour 1.5 tsp jojoba oil into the bottle.
2. Base (6 drops): 2 patchouli, 1 vetiver, 1 vanilla, 2 white musk.
3. Heart (8 drops): 3 rose, 3 jasmine, 2 lychee.
4. Two-Stage Citrus Lock (Trick): Add 3 sweet orange + 2 bergamot drops now. Cap and roll gently between warm palms for 60 seconds so half the citrus binds to the base instead of fading fast.
5. Fresh Top (5 drops): Uncap, add 3 sweet orange + 2 bergamot drops on top for instant sparkle, fill to shoulder with jojoba, and tilt gently.
Wear immediately: crisp citrus over airy rose-patchouli.
Safety: 24 drops in 10 ml (~12% EDP); patch-test wrist first and avoid strong sun due to bergamot."""


def validate(entry: str) -> None:
    """Check the entry against the brief before writing it."""
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(entry)}")
    if len(entry) != 752:
        raise ValueError(f"entry must be exactly 752 characters, got {len(entry)}")
    if "24 drops" not in entry:
        raise ValueError("entry is missing required phrase: '24 drops'")
    lowered = entry.lower()
    for forbidden in ("macerate", "scale"):
        if forbidden in lowered:
            raise ValueError(f"entry must not contain the word: {forbidden!r}")
    notes = (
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
    for note in notes:
        if note not in lowered:
            raise ValueError(f"entry is missing required note: {note!r}")
    for phrase in ("Two-Stage Citrus Lock", "Wear immediately"):
        if phrase not in entry:
            raise ValueError(f"entry is missing required phrase: {phrase!r}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
