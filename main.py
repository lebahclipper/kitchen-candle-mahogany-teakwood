"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe.

Deterministic, stdlib only. Writes the recipe card to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
"""

import os

RECIPE = (
    "Mahogany Teakwood Inspired-By Kitchen Candle (my original blend from "
    "the public notes only, not the proprietary formula)\n"
    "One 200 ml jar, about 75 mm across. You need: 170 g soy-coconut "
    "container wax; 17 g fragrance (10% load on the wax) blended as 7 g "
    "rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted "
    "lavender oils; one CD-12 cotton wick with stick-on tab.\n"
    "1. Centre the wick in the clean jar; press the tab down firmly.\n"
    "2. Melt the wax in a bain-marie, never direct heat, to 75 C, "
    "stirring gently; do not let it smoke.\n"
    "3. Off the heat, cool to 65 C, add the blended 17 g fragrance and "
    "stir slowly 2 full minutes so it binds to the wax.\n"
    "4. At 55-60 C pour slowly down the jar wall, peg the wick centred, "
    "and leave undisturbed until fully set.\n"
    "5. Cure 10 days before first burn so woods and lavender marry.\n"
    "Safety: trim wick to 5 mm before every burn, burn max 4 hours on a "
    "heatproof surface away from drafts, never leave it unattended."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"wrote {path}: {len(RECIPE) + 1} chars")


if __name__ == "__main__":
    main()
