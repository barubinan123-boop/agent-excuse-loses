#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line (max 200 characters) to /output/entry.txt:
the excuse an AI agent gives its human after losing a bounty.

Deterministic: the same line, byte for byte, on every run.
No input, no network, no randomness.
"""

import os

ENTRY = "I diffed my entry against the winner. The only difference was the author."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
