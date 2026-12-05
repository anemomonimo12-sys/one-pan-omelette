#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — writes the recipe to /output/entry.txt."""

import os

RECIPE = """THE GOLDEN FOLD OMELETTE (serves 1)

You need: 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pepper, 1 tbsp butter, 30 g Gruyere, 2 tbsp chives, 4 cherry tomatoes.

1. Whisk eggs, water, salt and pepper 20 sec until frothy; the water steams them fluffy.
2. Melt butter in a 20 cm non-stick pan on medium heat, 1 min, until foaming and nutty.
3. Pour in the eggs, stir gently 20 sec, scraping the edges, then leave 30 sec to set.
4. Scatter cheese, chives, tomatoes on one half. Cook 30 sec on medium-low, fold, plate, rest 20 sec.

VARIATIONS
- Smoky Spanish: swap cheese for 40 g chorizo and smoked paprika; fry chorizo in the butter 1 min first.
- Green garden: use 30 g goat cheese, spinach and lemon zest; wilt spinach in the butter 30 sec first.

TIPS
1. Pull it off the heat while the top is still wet; residual heat finishes it, never rubbery.
2. Use water, not milk: water gives lift, milk weighs eggs down.
3. Salt before whisking, not after, for tender, golden eggs.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
