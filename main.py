#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line (make.fun).

Writes a single sales line to /output/entry.txt (1-199 characters).
Deterministic: fixed text, no randomness, no network, no input.
"""

import os

LINE = "Sunscreen for the moon, SPF 50, $9.99: four billion years on the night shift, and nobody has ever offered it one day off."


def main():
    # Gate: /output/entry.txt must hold 1-199 UTF-8 characters.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
