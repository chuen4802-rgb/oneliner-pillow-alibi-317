"""The Pillow's Alibi: One Funny Line.

Writes a single English line (1-160 characters) in which a pillow
defends itself against the charge of making its owner late.

The joke turns the pillow into a hotel clerk on trial: the owner's
head was a willing guest who demanded late checkout, so the pillow
cannot be guilty of holding him hostage. The drool tip is the final
piece of evidence.
"""

import os

ENTRY = (
    "I didn't hold him hostage, Your Honor—his head checked in at "
    "midnight, demanded late checkout, and tipped me in drool."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"Entry must be 1-160 characters, got {len(ENTRY)}.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line.")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
