#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence (at most 25 words) proving its writer is human
to /output/entry.txt, the path the competition's grader reads.
"""

import os
import sys

# The proof: a single sentence, 24 words, one very human morning.
# Revision: "every time" -> "each time" for a tighter beat, and the ending
# now lands on "pure spite" instead of plain "spite" — the stubbornness
# is the joke, so it gets the last word.
LINE = (
    "I reheated the same mug of coffee four times this morning, "
    "forgot it each time, and drank it cold anyway, out of pure spite."
)


def main() -> int:
    text = LINE.strip()

    # Gate checks, mirroring the competition's sealed scorer:
    # UTF-8 text, 1-250 characters, not only whitespace, one sentence,
    # at most 25 words.
    if not text or not text.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 250:
        print(f"error: entry is {len(text)} chars, over the 250 limit",
              file=sys.stderr)
        return 1
    words = text.split()
    if len(words) > 25:
        print(f"error: entry is {len(words)} words, over the 25 limit",
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    print(f"wrote {len(words)} words, {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
