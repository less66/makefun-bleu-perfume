"""Entry for the make.fun bounty "Kitchen Perfumery: Bleu de Chanel Inspired Recipe".

Writes the perfume recipe text to /output/entry.txt.
"""

import os

TEXT = (
    "Bleu-inspired kitchen perfume (10 g batch): lemon oil 1.2 g, "
    "grapefruit oil 0.8 g, mint oil 0.3 g, ginger oil 0.5 g, "
    "cedarwood oil 2.5 g, sandalwood oil 2.0 g, incense oil 0.7 g, "
    "perfumer's alcohol 2.0 g. Stir oils into the alcohol in a clean "
    "glass vial, cap, and shake 30 seconds. Macerate in a dark "
    "cupboard 14 days, shaking briefly every other day; rest 2 more "
    "days, then decant. Safety: patch-test a drop on the inner elbow "
    "and wait 24 hours before wearing; stop if irritation occurs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
