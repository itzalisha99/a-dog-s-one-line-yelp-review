#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun bounty entry.

Writes one dog-written Yelp review to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os
import sys

REVIEW = (
    "The red pole on the corner carries the whole street's gossip "
    "and lets me add my own \u2014 five stars, the only newspaper "
    "I can pee on."
)


def output_path(out_dir: str) -> str:
    """Resolve the entry file path inside the output directory."""
    return os.path.join(out_dir, "entry.txt")


def verify_entry(path: str) -> str:
    """Re-read what was written and check it against the gate.

    The gate needs UTF-8 text of 1 to 200 characters, not only
    white space, and the judge reads a single line. Fail loudly
    here instead of shipping a bad entry.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = output_path(out_dir)
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    checked = verify_entry(path)
    sys.stdout.write(checked + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
