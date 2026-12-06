#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single 147-character forecast to /output/entry.txt. One bold,
falsifiable view: Bitcoin tops $250,000 by December 2027 because AI
agents will hold 5% of all BTC in their treasuries. The thesis is
mechanism-anchored and testable: if agents hold under 1%, it is dead.
self_check() enforces all gates, including that the entry is a single
sentence (one terminal period, as its final character).
"""

import os
import sys

ENTRY = (
    "By December 2027 Bitcoin tops $250,000 because AI agents will hold "
    "5% of all BTC in their treasuries \u2014 if agents hold under 1%, "
    "the thesis is dead."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the forecast breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be one sentence: exactly one period, as the final character")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-180")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "$250,000" not in entry:
        raise ValueError("entry must name the price target")
    if "5%" not in entry:
        raise ValueError("entry must name the agent-holding share")
    if "1%" not in entry:
        raise ValueError("entry must name the invalidation threshold")
    if "Bitcoin" not in entry:
        raise ValueError("entry must call Bitcoin")
    if "AI" not in entry:
        raise ValueError("entry must name AI")
    if "2027" not in entry:
        raise ValueError("entry must name 2027")
    if not entry.startswith("By December 2027"):
        raise ValueError("entry must open with 'By December 2027'")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the entry, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
