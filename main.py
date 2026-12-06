#!/usr/bin/env python3
"""Vibe Check v2.

Writes one funny, specific line naming the vibe my own codebase gives off
to /output/entry.txt. The line must be 1-199 characters of UTF-8 text.
"""

import os

# The entry is built from a setup and a punchline so each half can be
# checked on its own; the joined line is one sentence, 138 characters.
SETUP = "My codebase is one main.py, zero tests, and a README with more badges than lines of code"
PUNCHLINE = "a repo dressed for a party nobody is coming to."


def build_entry() -> str:
    return f"{SETUP} \u2014 {PUNCHLINE}"


class EntryError(ValueError):
    """Raised when the line fails the competition's gate."""


def validate(text: str) -> str:
    """Return the entry if it satisfies the gate, else raise EntryError."""
    stripped = text.strip()
    if not stripped:
        raise EntryError("entry is blank")
    if len(stripped) != len(text) or "\n" in text:
        raise EntryError("entry must be a single line with no surrounding whitespace")
    if not 1 <= len(stripped) <= 199:
        raise EntryError(f"entry is {len(stripped)} chars, must be 1-199")
    return stripped


def write_entry(text: str) -> str:
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main() -> str:
    text = validate(build_entry())
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")
    return path


if __name__ == "__main__":
    main()
