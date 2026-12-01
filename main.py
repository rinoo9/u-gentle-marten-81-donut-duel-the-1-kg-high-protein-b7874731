"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe to /output/entry.txt.
Self-contained: no network, no git, no files outside this repo.
Deterministic: identical output on every run.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUT RECIPE
Flour 1000g high-protein, instant yeast 11g, sugar 120g, eggs 2 (100g), milk 420ml warm, butter 80g, salt 12g.
Mix flour, yeast, sugar, salt. Add eggs and milk, knead 10 min until smooth. Add butter, knead 8 min until elastic and windowpane. Rest 10 min.
First proof 60 min at 28C until doubled. Punch down, roll 1.5cm thick, cut rings. Second proof 30-40 min until puffy.
Fry in oil at 170-175C, 1-2 min per side until golden. Drain on a rack.
TOPPINGS: 1) Sugar glaze: 150g powdered sugar + 3 tbsp milk + vanilla. 2) Chocolate glaze: 150g melted dark chocolate + 30g butter.
TIPS: 1) Keep oil at 170-175C so donuts fry fast and stay grease-free. 2) Do not over-proof; dough should spring back slowly when pressed, so donuts rise fully. 3) Knead to windowpane and keep dough warm so donuts stay soft."""

def build_recipe():
    """Return the complete recipe text."""
    return RECIPE


def write_entry(text):
    """Write the recipe text to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main():
    # Build the text first, then write it out; output is unchanged.
    write_entry(build_recipe())

if __name__ == "__main__":
    main()
