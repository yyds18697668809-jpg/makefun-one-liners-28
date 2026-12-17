#!/usr/bin/env python3
"""An original inspired-by Libre perfume recipe, in grams.

Writes the recipe (1-800 characters) to /output/entry.txt.
Set OUTPUT_DIR to override the output directory for local testing.
"""
import os
from pathlib import Path

RECIPE = """Lavender Ledger, original inspired by Libre's public notes. 100g, 20% oils, whole grams for a 1g scale; cosmetic oils within label limits.
Top: lavender 4g, mandarin 2g, blackcurrant 1g, petitgrain 1g (8g). Heart: orange blossom 4g, jasmine 3g (7g). Base: musk 2g, vanilla 1g, cedar 1g, ambergris accord 1g (5g). Perfumer's alcohol 80g. Check: 8+7+5=20g; 20+80=100g.
1. Tare a glass bottle on the scale. Weigh in base, heart, then top, taring after each; swirl 30 seconds.
2. Add alcohol by funnel, cap, shake 1 minute until clear.
3. Label/date; macerate 14 days dark and cool, shaking daily in week one.
4. Test on paper: lavender, then orange blossom, then musk-vanilla. Sharp? Rest 7 more days.
Patch-test one spray inside your elbow for 24 hours; do not wear it if skin reddens or itches."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(RECIPE + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(RECIPE)
    print(f"chars={len(RECIPE)}")


if __name__ == "__main__":
    main()
