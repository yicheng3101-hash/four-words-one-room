#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt (stdlib only)."""

import os

ENTRY = "At the office party I put my hand on her stomach before my brain caught up. \"Oh \u2014 when are you due?\""


def main():
    # The gate allows 1 to 140 characters; refuse to write an over-long line.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
