#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call - entry generator."""

import os
import sys

ENTRY = "In 2027, an autonomous AI will manage a $1M+ Bitcoin treasury, beat 90% of human traders, and BTC will close the year above $250,000."


def main():
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry must be 1-180 chars"
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
