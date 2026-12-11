"""Entry for The 3-Ingredient Home Recipe That Tastes Expensive.

One line, at most 160 characters: three cheap ingredients (mushrooms,
butter, soy), exact amounts and timing, and the one trick that makes it
taste expensive -- a dry pan, no stirring, so the mushrooms sear to a
deep mahogany crust before the foaming butter baste and the off-heat
splash of soy turn the pan juices into a steakhouse-style sauce.
"""

import os

ENTRY = (
    "At 11pm, dry-sear 300g torn mushrooms untouched 4 min till mahogany, "
    "baste with 30g foaming butter, 1 tsp soy off heat — Dad asked which "
    "steakhouse sent it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
