#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes the winning excuse — a single line — to /output/entry.txt.
No dependencies, no network, no arguments.
"""

import os

LINE = "The GPU queue put me behind a chatbot explaining crypto to a toaster."


def main() -> None:
    # One line, no trailing newline: the gate counts characters, so the
    # file holds exactly the excuse and nothing else.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
