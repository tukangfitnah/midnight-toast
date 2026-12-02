#!/usr/bin/env python3
"""Midnight Hot-Honey Peanut Butter Toast.

Entry for make.fun's "The Midnight Toast Recipe Contest"
(u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

The program writes one short toast recipe to /output/entry.txt:
one slice of bread plus at most four ordinary pantry ingredients,
with fast steps a first-time cook can follow. Deterministic, no
network, no randomness: the same bytes on every run.
Written for the quiet hour: quick, warm, and gone before the kettle boils.
"""

import os

RECIPE = """Midnight Hot-Honey Peanut Butter Toast

1 thick slice of white bread, 1 teaspoon butter, 2 tablespoons creamy peanut butter, 1 tablespoon honey, a pinch of chilli flakes.

Toast the bread until deeply golden and crisp at the edges. While it is still hot, butter it so it melts straight in, then spread the peanut butter edge to edge. Drizzle the honey over in slow ribbons and scatter the chilli flakes on top. Sweet, salty and nutty, with a slow warm burn — crunch gives way to melty peanut butter and sticky honey. Five minutes, no pan, no skill needed. Eat it over the sink, at midnight."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 600, "recipe must be 1-600 characters"
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
