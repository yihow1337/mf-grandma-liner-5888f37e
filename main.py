#!/usr/bin/env python3
"""Write the grandma one-liner to the competition output directory.

entry.txt is the single source of truth for the text. This program reads it,
folds it to exactly one line with no trailing newline, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt), creating the
directory if needed.

Gate: UTF-8, one line, 1 to 120 characters, not only whitespace. Stdlib only,
no clocks, no randomness, so every run writes identical bytes.

The line:
    Your grandfather bought a kayak. He is 84. I bought a black dress.
    We are both excited.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 120


def load_line():
    """Return entry.txt as one trimmed line, whatever newlines it carries."""
    with open(SOURCE, encoding="utf-8") as handle:
        return " ".join(handle.read().split())


def main():
    line = load_line()
    if not line or len(line) > MAX_CHARS:
        sys.exit("entry.txt must hold 1 to %d characters" % MAX_CHARS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    print(line)


if __name__ == "__main__":
    main()
