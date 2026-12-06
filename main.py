#!/usr/bin/env python3
"""One Perfect Dish: Soto Ayam Lamongan.

Writes one concrete Indonesian recipe to /output/entry.txt.
The recipe is a single fixed text; the program only writes it out.
"""

import os

RECIPE = """Soto Ayam Lamongan, East Java (serves 4)

Golden turmeric broth, fragrant with lemongrass and fried garlic, with shredded chicken, vermicelli and bean sprouts, with lime.

Ingredients: 1 chicken (1.2 kg), 2 L water, 3 lemongrass stalks, 4 kaffir lime leaves, 2 cm galangal, 5 garlic cloves, 6 shallots, 2 cm turmeric, 1 tsp coriander seeds, 1 tsp salt, 100 g each rice vermicelli and bean sprouts, 2 boiled eggs, 2 spring onions, 1 lime, fried shallots, sambal and koya.

Method:
1. Simmer chicken with lemongrass, lime leaves and galangal in the water, 35 min, until tender; shred meat, keep broth.
2. Blend garlic, shallots, turmeric and coriander to a paste; fry in 2 tbsp oil, medium heat, 3 min, until fragrant.
3. Stir paste and salt into broth; simmer 10 min.
4. Soak vermicelli in hot water 3 min, drain; blanch sprouts 30 seconds.
5. Divide noodles, sprouts and chicken between bowls; ladle over broth. Top with egg, spring onions, fried shallots and koya; serve with lime and sambal."""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
