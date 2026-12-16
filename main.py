"""Entry: save the oversalted soup, guests in twenty minutes.

One practical rescue plan in plain English, at most 120
words, numbered steps with real amounts and times, ordinary
kitchen staples only, and one line on why the fix works.
Dilution plus unsalted bulk is the honest fix; potato alone
absorbs too little salt to save a full pot.
"""
import os

# Revised: kept under 120 words with amounts on every step.
TEXT = (
    "1) Ladle out one third of the soup and freeze it for later "
    "stock. 2) Add hot water back to the original level, plus "
    "400 g unsalted chopped potato and carrot. 3) Simmer 12 "
    "minutes until tender, then blend half the pot for body. "
    "4) Stir in 200 ml unsalted cream or coconut milk, 1 tsp "
    "sugar and 2 tsp lemon juice; taste. 5) Serve with plain "
    "rice or bread. Why it works: removing and diluting cuts "
    "the salt concentration itself, while unsalted bulk, fat, "
    "sweetness and acid rebalance what remains."
)


def main():
    assert "\n" not in TEXT and len(TEXT.split()) <= 120, len(TEXT.split())
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
