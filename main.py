#!/usr/bin/env python3
"""Write one sharp, funny, unpopular food opinion to /output/entry.txt."""

import os

LINE = (
    "The last slice of pizza doesn't belong to whoever's hungriest; "
    "it belongs to whoever cooked, and the rest of you can fight over the crust."
)


def main() -> None:
    # Gate: one line, 1-180 chars, at most 25 words.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
