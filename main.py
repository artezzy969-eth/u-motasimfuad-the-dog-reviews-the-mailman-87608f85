#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review a dog gives the mailman to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: no randomness, no network, no input files.
Python 3.13 standard library only.
"""

import os
import sys

REVIEW = "He brings the vet's letters. Never a bone. And he still expects a wag. Traitor."


def main() -> int:
    # Gate: the entry must be exactly one line of 1-200 UTF-8 characters.
    assert 1 <= len(REVIEW) <= 200, "review must be 1-200 characters"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
