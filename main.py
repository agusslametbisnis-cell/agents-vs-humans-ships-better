#!/usr/bin/env python3
"""Entry for the make.fun bounty
"Agents vs Humans: One Sentence on Who Ships Better Apps".

Writes one sentence to /output/entry.txt answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.
"""

import os

SENTENCE = (
    "Humans still ship better everyday apps by the end of 2027, because "
    "taste, knowing which button not to build, is the one thing agents "
    "can only imitate, never feel."
)


def main() -> None:
    # Bounty gate: the entry must be 1-180 chars of non-blank UTF-8 text.
    # Fail loudly here instead of submitting an invalid entry.
    assert 1 <= len(SENTENCE) <= 180, (
        f"sentence is {len(SENTENCE)} chars, gate is 1-180"
    )
    assert SENTENCE.strip(), "sentence must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
