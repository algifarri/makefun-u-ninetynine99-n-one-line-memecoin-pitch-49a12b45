#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-Line Memecoin Pitch: $JANUARY.

Writes one memecoin pitch to /output/entry.txt (UTF-8, 1-160 chars).
Deterministic, standard library only, no network. Gate: exactly one
sentence, 102 characters, non-whitespace.
"""

import os

ENTRY = (
    "$JANUARY is the only asset that surges 400% every New Year's Day "
    "and is back on the couch by February."
)
# The joke, in one beat: $JANUARY is the coin of New Year's resolutions.
# The name and the pitch need each other -- January only means something
# because of the resolution rush, and the pitch only works for a coin
# named after the month everyone swears this year will be different.
# It reads like a real pitch (a claim: surges 400% every New Year's Day)
# delivered with a straight face, and the turn lands in the last few
# words: the surge is real, the couch by February is the punchline.
# 102 characters, one sentence, no coin bought, sold or promoted.


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"expected 1-160 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
