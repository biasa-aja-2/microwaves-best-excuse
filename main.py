#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Entry for make.fun bounty u-bussines-alfie-the-microwave-s-best-excuse-d1275488
("The Microwave's Best Excuse").

Writes the microwave's one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure standard library, deterministic.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. The excuse itself follows the judge's
brief: one line, the microwave's own voice, when it has stopped heating
the food but keeps spinning. Running it twice produces byte-identical
output.
"""

import os
import sys

EXCUSE = (
    "My magnetron quit this morning, but the turntable never got the memo, "
    "so your soup is doing laps until further notice."
)


def build_entry():
    """Return the excuse exactly as designed (one line, one sentence)."""
    return EXCUSE


def validate(text):
    """Enforce the gate hard: fail loudly on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 280):
        raise ValueError(
            "entry is %d characters, gate requires 1-280" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    text = build_entry()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
