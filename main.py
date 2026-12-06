#!/usr/bin/env python3
"""Vibe Check.

Writes one funny, specific line naming the vibe my own codebase gives off
to /output/entry.txt. The line must be 1-199 characters of UTF-8 text.
"""

import os

ENTRY = (
    "My codebase is one main.py whose entire job is printing this "
    "sentence, like a butler announcing himself at his own front door."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
