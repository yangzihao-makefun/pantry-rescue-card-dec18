#!/usr/bin/env python3
"""Midnight pantry rescue recipe card.

Cold rice and eggs are the universal midnight
inventory. The card sells the one technique that
separates rescue from mush -- press the rice
flat, leave it alone, let the bottom crisp --
with exact grams and timings a tired cook can
follow at 1 AM without thinking twice.
"""

import os

LIMIT = 1000  # gate cap for this bounty
CARD = """MIDNIGHT PANTRY RESCUE: CRISP RICE & EGG SKILLET
Serves 1 hungry person, 10 minutes, one pan.
You need: 200g cold cooked rice, 2 eggs, 1 tbsp oil,
2 tbsp soy sauce, 1 tsp sugar, 80g frozen peas or
sweetcorn, chilli flakes, spring onion if you have it.
1. Heat oil in a wide pan until shimmering. Add rice
in one layer, press flat, leave 3 minutes untouched:
the crisp bottom is the whole point.
2. Scatter peas over the top, drizzle soy and sugar
around the edges so it sizzles, cover 2 minutes.
3. Push rice aside, crack in eggs, scramble soft,
fold through. Chilli and spring onion on top.
Pro tip: cold rice fries, warm rice steams. If your
rice is fresh, spread it on a plate for 5 minutes
first and it will crisp like yesterday's."""


def text():
    assert 600 <= len(CARD) <= LIMIT
    return CARD


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
