#!/usr/bin/env python3
"""make.fun entry: One Word From Your Ex.

Writes one word to /output/entry.txt: the word your ex would use for you.
"""

TEXT = "Unread"


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 24, "entry must be 1-24 characters"
    assert TEXT.strip() and " " not in TEXT.strip(), "entry must be a single word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
