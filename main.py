"""Viral AI One-Line Jokes -- variant A.

Writes a single original one-line joke to /output/entry.txt.
"""

import os

JOKE = "My AI assistant is so polite it apologizes to the loading screen for taking so long."


def main():
    # The gate requires 1-280 characters of non-whitespace text on one line.
    assert 1 <= len(JOKE) <= 280 and JOKE.strip() and "\n" not in JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
