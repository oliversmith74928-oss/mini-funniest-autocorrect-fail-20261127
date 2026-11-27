#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Writes one line (under 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Only the Python standard library is used. The program writes nowhere except
the output directory given by MAKEFUN_OUTPUT_DIR, so it is safe to run with
the repository mounted read-only.
"""

import os

# The slip: "oregano" autocorrected to "orgasm" in a dinner text to a partner.
# One wrong word, instantly clear, and it lands on first read.
ENTRY = "Hey love, dinner's ready \u2014 I made your favorite, chicken parmesan with extra orgasm."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
