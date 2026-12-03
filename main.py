#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the one-sentence excuse for arriving late to a meeting to
/output/entry.txt.

The line: stuck in an elevator with a magician who keeps making the
floor numbers disappear, so the speaker technically arrived before
they left. The excuse is the lateness itself (trapped in the lift),
the absurd leap is a vanishing-floor-numbers magician, and the twist
pays off the lateness on the last words instead of the setup. No
stock excuse (no traffic, no alarm, no oversleeping) and no borrowed
phrasing: the magician-in-the-lift image is original to this entry.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 128 characters, 23 words, one line.
ENTRY = (
    "I got stuck in the elevator with a magician who kept making "
    "the floor numbers disappear, so technically I arrived before "
    "I left."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
