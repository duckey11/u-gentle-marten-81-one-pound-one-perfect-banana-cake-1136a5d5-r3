"""One-Pound Roasted-Banana Cake entry.

Writes exactly one file, entry.txt, into the directory named by the
MAKEFUN_OUTPUT_DIR environment variable. Deterministic: the same text is
written on every run. Standard library only; no network, no dates or
times, no randomness, no secrets.
"""

import os

ENTRY_TEXT = (
    "One-Pound Roasted-Banana Cake: heat oven to 175C (350F); roast 454g "
    "very ripe bananas whole for 15 min until skins are truly black and "
    "the flesh soft and syrupy; cool, peel: under-roasted banana tastes "
    "bland. Weigh 454g each of plain flour, unsalted butter, caster sugar "
    "and shelled eggs (about 9), plus 1 tsp baking powder, 1/2 tsp "
    "bicarbonate of soda, 1/2 tsp fine salt, 1 tsp vanilla extract and 2 "
    "tbsp milk. Brown half the butter to amber and nutty; darker is "
    "burnt. Beat the rest with sugar until pale, add eggs one at a time, "
    "then vanilla and mashed roasted banana; fold in the flour, baking "
    "powder, bicarb, salt and milk. Pour into a lined 900g loaf tin and "
    "bake 55-65 min, oven shut for the first 40 min, until a skewer comes "
    "out clean; rest 10 min in the tin before turning out so it stays "
    "firm and moist, then glaze with brown butter, add toasted pecans. "
    "Vary with 100g dark chocolate chunks and 1 tsp instant espresso, or "
    "50g toasted coconut, lime zest and lime cream instead of glaze."
)


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
