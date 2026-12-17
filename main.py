"""A tiny Python program that writes a short vanilla-coffee room scent recipe from ordinary kitchen ingredients to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 800 characters. This program writes exactly that text there,
creating the output directory first when it does not exist yet.
"""

import os

TEXT = 'Luxury Vanilla-Coffee Room Scent (simmer pot, about 2 hours)\nIngredients: 600g water, 15g ground coffee, 1 vanilla pod split lengthwise (seeds scraped in), 10g brown sugar, 3g cocoa powder, 2g ground cinnamon, 10g orange peel, 1g salt.\n1. Put everything in a small saucepan and bring just to a bare simmer; never a rolling boil.\n2. Drop to the lowest heat, uncovered, for 20 minutes, topping up with hot water whenever it falls by a third.\n3. Set a timer, keep it room-only (never on skin), and discard once cool; do not let the pot boil dry.\nThe scent: warm espresso folded into vanilla cream, with toasted sugar underneath and a whisper of cocoa and orange - like the lobby of a quiet, expensive hotel.'


def main() -> None:
    assert TEXT == TEXT.strip()
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
