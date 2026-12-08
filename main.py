#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

Competition: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
Task: a single sentence (max 280 characters), warm or witty, no links,
no wallet addresses. Pure standard library only.
"""

import os

SENTENCE = (
    "Somewhere in this city, a dog you have never met has already decided "
    "you are the best person it will ever sniff — and it is not wrong."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
