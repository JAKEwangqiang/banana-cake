"""One Pound, One Perfect Banana Cake — a pound of everything, in grams."""

import os


def recipe():
    """Return the entry recipe."""
    # A pound of each: flour, butter, sugar, eggs, very ripe bananas.
    return ("One-Pound Banana Cake: 454g flour, 454g butter, 454g sugar, 454g eggs "
            "(about 9), 454g very ripe bananas (about 4). Cream butter and sugar "
            "4 min until pale; beat in eggs one at a time; mash bananas and fold in "
            "with the flour in two batches. Bake in a lined 23cm tin at 175°C for "
            "55-60 min until a skewer comes out clean; cool 15 min in the tin. "
            "Variations: fold in 100g chocolate chips, or swap half the butter for "
            "225g sour cream. Tips: use black-spotted bananas for flavour; never "
            "overmix once the flour is in; test at 50 min — a dry skewer means done, "
            "a wet one means 5 more minutes.")


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = recipe()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
