#!/usr/bin/env python3
"""A Tiny Victory Worth Celebrating.

Writes one sentence to /output/entry.txt: a tiny everyday victory —
an avocado perfectly ripe on the very first cut. Stdlib only,
no network, no input, deterministic.
"""

import os

LINE = (
    "The avocado was perfectly ripe on the very first cut, "
    "and breakfast suddenly felt like a small celebration."
)


def main() -> None:
    # The gate: /output/entry.txt must hold 1-160 UTF-8 characters,
    # not only whitespace, reading as one clean sentence.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry violates the gate"
    assert LINE.count(".") == 1, "entry must read as one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
