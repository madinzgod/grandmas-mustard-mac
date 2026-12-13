"""Write one home recipe line: a dish and the trick that tastes like home."""

import os

LINE = (
    "Grandma's mac and cheese: whisk one teaspoon of mustard into the "
    "béchamel — nobody tastes it, but the molten cheddar under that "
    "golden crust hushes the whole Sunday table."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
