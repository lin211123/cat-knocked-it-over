"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes one line, at most 280 characters, to /output/entry.txt:
the cat's excuse, in the cat's own voice.

The brief wants a sharp twist and a cat who is not sorry.
"In my defense" borrows courtroom language the cat has no
right to, the paw's destination makes the vase the intruder,
and "outranked by crockery" states the real hierarchy of the
house. No apology anywhere, which is the authenticity test.
"""

import os

ENTRY = (
    "In my defense, that vase was sitting exactly where my paw "
    "was about to land, and I will not be outranked by crockery "
    "in my own house."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
