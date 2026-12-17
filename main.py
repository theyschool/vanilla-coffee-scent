import os

RECIPE = """Velvet Espresso Simmer - room scent only

750ml water; 3 tbsp coffee beans, lightly cracked; 1 vanilla pod, split/scraped (or 2 tsp extract); 1 tsp cacao nibs; 2 bruised cardamom pods; 5cm orange-peel strip, pith trimmed; 1 tsp brown sugar; 1/8 tsp salt.

1. Toast beans/cacao dry, medium heat, 60 seconds, until glossy, not smoking.
2. Add water, vanilla, cardamom, peel, sugar, salt. Boil, then simmer on lowest heat 25 minutes, topping up hot water to level.
3. Extract instead? Stir in off heat after simmering. Keep warm pan in room; reheat 10 minutes as needed. Discard after 2 days; room scent only, never on skin.

Scent: deep espresso wrapped in creamy vanilla, dark cacao beneath, cardamom-orange lifting the top - a quiet hotel lounge after dessert, warm, balanced, never cloying.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
