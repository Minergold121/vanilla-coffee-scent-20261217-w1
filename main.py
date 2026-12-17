"""Write a vanilla-coffee room scent recipe to /output/entry.txt.

The recipe is a short English simmer-pot scent built from ordinary
kitchen ingredients, with quantities, simple steps and a description of
the finished aroma. The competition gate reads /output/entry.txt and
requires UTF-8 text of 1 to 800 characters, so the recipe is checked
against that cap, and against stray padding, before it is written.
"""

import os

TEXT = """Luxury Vanilla-Coffee Room Scent (simmer pot, about 2 hours)
Ingredients: 600g water, 15g ground coffee, 1 vanilla pod split lengthwise (seeds scraped in), 10g brown sugar, 3g cocoa powder, 2g ground cinnamon, 10g orange peel, 1g salt.
1. Put everything in a small saucepan and bring just to a bare simmer; never a rolling boil.
2. Drop to the lowest heat, uncovered, for 20 minutes, topping up with hot water whenever it falls by a third.
3. Set a timer, keep it room-only (never on skin), and discard once cool; do not let the pot boil dry.
The scent: warm espresso folded into vanilla cream, with toasted sugar underneath and a whisper of cocoa and orange - like the lobby of a quiet, expensive hotel."""


def validate(text: str) -> str:
    """Return text unchanged if it fits the gate, else raise."""
    assert text == text.strip(), "entry must carry no padding"
    # Balanced by design: vanilla and coffee both named, neither buried.
    assert "\r" not in text and "\t" not in text
    assert "vanilla" in text.lower() and "coffee" in text.lower()
    assert 1 <= len(text) <= 800, len(text)
    return text


def main() -> None:
    # The grader may run this in a bare sandbox, so create /output first
    # rather than assuming some earlier step already made it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(TEXT))


if __name__ == "__main__":
    main()
