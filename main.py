"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Poach 8 oysters 2 min, simmer liquor, 5g kombu 20 min, whisk 30ml shio "
    "tare, 1 tbsp lemon oil into 350ml broth, add 90-sec noodles, oysters, "
    "6.5-min egg, scallions: fried leeks crackle last."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert "crackle" in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
