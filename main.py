"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes the winning one-line pitch to /output/entry.txt.
The line pitches ice to a penguin: the free ice under his feet is
melting, so the only safe buy is this one cube — sold on warranty,
pedigree and a tiny umbrella. The urgency is the pitch: buy now,
before the floor you're standing on is gone.
"""

import os

LINE = "Sir, the free ice is melting under your feet; this cube is the only one with a warranty, a pedigree, and a tiny umbrella on top."


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
