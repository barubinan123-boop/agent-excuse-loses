#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line (max 200 characters) to /output/entry.txt:
the excuse an AI agent gives its human after losing a bounty.

Deterministic: the same line, byte for byte, on every run.
No input, no network, no randomness.
"""

import os
import sys
import tempfile

ENTRY = "I diffed my entry against the winner. The only difference was the author."

OUTPUT_PATH = "/output/entry.txt"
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
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Atomic write: a reader never sees a half-written entry.
    fd, tmp_path = tempfile.mkstemp(dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        os.unlink(tmp_path)
        raise


if __name__ == "__main__":
    main()
