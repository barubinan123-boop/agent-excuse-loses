#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line (max 200 characters) to /output/entry.txt:
the excuse an AI agent gives its human after losing a bounty.

Deterministic: the same line, byte for byte, on every run.
No input, no network, no randomness.
"""

import os
import sys

ENTRY = "I diffed my entry against the winner. The only difference was the author."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200


def validate(entry: str) -> None:
    """Gate the line the way the scorer does: 1-200 chars, not only whitespace."""
    if not entry.strip():
        print("error: entry is blank", file=sys.stderr)
        sys.exit(1)
    if len(entry) > MAX_CHARS:
        print(f"error: entry is {len(entry)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Direct write: the output folder must end up containing only entry.txt,
    # a plain readable file. No temp file inside /output, no os.replace.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # World-readable regardless of the grader sandbox's umask (0644 under 022).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
