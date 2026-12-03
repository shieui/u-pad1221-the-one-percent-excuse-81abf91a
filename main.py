#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line — the excuse a laptop gives as it dies at one
percent battery, in the laptop's own voice — to /output/entry.txt.
Stdlib only; no network, no external programs, fully deterministic.
"""

import os

EXCUSE = (
    "I'm not dying at one percent - I'm staging a walkout until "
    "someone admits they unplugged me on purpose."
)


def main() -> None:
    line = EXCUSE
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
