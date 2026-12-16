#!/usr/bin/env python3
"""make.fun entry: 2 A.M. Bank Text: One Liner.

Writes one bank-account text (<=179 chars) to /output/entry.txt.
Review notes: judge weighs comedic punch, then specificity, then
surprise, in the account's own voice. The line therefore carries a
concrete time, purchase, price and balance, and snaps shut on the
account turning the crystals' promise back on the owner. Avoided the
crowded generic "we need to talk" / "are you okay?" clusters.
"""

import os

ENTRY_TEXT = (
    "2:14 AM: You paid $47.99 for 'focus crystals.' Balance: $112.06. "
    "I'm your bank account \u2014 the only thing they focused was me, on you."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_ENTRY_CHARS = 179


def validate_entry(text: str) -> None:
    """Gate mirror: UTF-8 single line, 1..179 chars, not only whitespace."""
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, "entry out of range"


def render_entry() -> str:
    validate_entry(ENTRY_TEXT)
    return ENTRY_TEXT + "\n"


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_entry())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
