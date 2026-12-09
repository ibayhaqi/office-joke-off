#!/usr/bin/env python3
"""Writes one original office-life joke to entry.txt.

The joke is a single sentence under 200 characters, validated before
writing. Output is deterministic: every run writes the same bytes.
"""

import os
import sys

JOKE = (
    "The office fridge has a cleaning rota, a sign-up sheet, and one "
    "container so old it has direct reports."
)


def validate(text):
    if not text or text != text.strip():
        raise ValueError("joke must not have surrounding whitespace")
    if "\n" in text:
        raise ValueError("joke must be a single line")
    if len(text) >= 200:
        raise ValueError("joke must be under 200 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence ending in a period")
    if not text[0].isupper():
        raise ValueError("joke must start with a capital letter")
    lowered = text.lower()
    if "fridge" not in lowered:
        raise ValueError("joke must mention the office fridge")
    if "direct reports" not in lowered:
        raise ValueError("joke must keep the direct reports turn")
    if " now " in lowered:
        raise ValueError("tightened revision must not use the padded 'now' variant")


def main():
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")
    os.chmod(path, 0o644)
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
