"""Write a one-line McDonald's-style cheeseburger recipe to /output/entry.txt."""

import os

RECIPE = (
    "Toast soft plain bun; sear thin juicy 45g beef patty 60s/side, "
    "salt+pepper, melt American cheese; 1tsp each ketchup/mustard, "
    "diced onion, 2 pickles; wrap 60s."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 160, len(RECIPE)
    assert "\n" not in RECIPE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
