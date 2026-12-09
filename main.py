#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Assembles a short DIY "inspired by" recipe from the perfume's public
scent notes (top / heart / base), with proportions, maceration steps
and a safety note, and writes it to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 280
CARRIER = "30 ml alcohol"

# (drops, ingredient, note family) — the commercial formula is
# proprietary; this is an original recreation from the public notes.
TOP_NOTES = [(12, "bergamot"), (8, "mandarin"), (6, "orange blossom")]
HEART_NOTES = [(10, "Turkish rose"), (6, "jasmine"), (4, "ylang ylang"), (3, "mimosa")]
BASE_NOTES = [(5, "patchouli"), (4, "vetiver"), (3, "tonka"), (2, "opoponax"), (6, "white musk")]


def format_notes(notes):
    return ", ".join(f"{drops} {name}" for drops, name in notes)


def build_recipe() -> str:
    all_notes = TOP_NOTES + HEART_NOTES + BASE_NOTES
    parts = [f"{d} drops {n}" for d, n in all_notes[:1]] + [
        f"{d} {n}" for d, n in all_notes[1:]
    ]
    ingredients = ", ".join(parts)
    return (
        f"Madam Moiselle, inspired-by: {ingredients} in {CARRIER}. "
        "Macerate 4 weeks, shake daily, chill-filter; "
        "patch-test before skin use."
    )


def main() -> int:
    recipe = build_recipe()
    for family in (TOP_NOTES, HEART_NOTES, BASE_NOTES):
        if not any(name in recipe for _, name in family):
            print("error: a note family is missing from the recipe", file=sys.stderr)
            return 1
    if not recipe.strip() or len(recipe) > MAX_CHARS:
        print(f"error: recipe is {len(recipe)} chars (limit {MAX_CHARS})", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(recipe)
    print(f"wrote {len(recipe)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
