#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe for a single pack
to /output/entry.txt (UTF-8, 1-1000 characters, as the bounty gate
requires). Deterministic: the same recipe text on every run.
"""

import os

RECIPE = """MISO-GOCHUJANG CHICKEN NOODLES

One pack (85g) chicken instant noodles, sachet included.

Broth: 500ml water, 1 tbsp miso, 1 tsp gochujang, 1 tsp sesame oil, 1/2 lime. Protein: 80g chicken thigh, sliced thin. Veg: 50g carrot, 40g spinach, 2 spring onions. Egg: 1 egg. Toppings: 1 tsp sesame seeds + 1 tsp chilli crisp.

1. Boil egg 6.5 min, cool, peel, halve. 2. Boil 500ml water on high; whisk in miso, gochujang, sachet. 3. Add chicken; simmer 2 min on medium. 4. Add noodles; cook 2.5 min, medium-high, stir once. 5. Off heat, stir in carrot, spinach 30 sec, then oil and lime. 6. Serve in a warm bowl, topped with egg, spring onions, sesame, chilli crisp.

Variations: (1) Tofu: 100g tofu, fried 3 min a side in 1 tsp oil. (2) Swap lime for 1 tbsp rice vinegar, add 30g sweetcorn.

Tips: (1) Undercook noodles by 30 sec; they finish in the hot broth. (2) Warm the bowl; hot broth keeps noodles from swelling. (3) Add spinach and lime off heat; boiling dulls colour and sourness.
"""


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1-1000 characters, not only whitespace.
    text = RECIPE.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} outside 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
