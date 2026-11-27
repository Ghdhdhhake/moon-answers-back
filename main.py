#!/usr/bin/env python3
"""Entry program for make.fun contest "The Moon Finally Answers Back".

Writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), with no trailing newline.
Gate: UTF-8 text, 1 to 240 characters, single line, not only whitespace.
"""

import os

ENTRY = (
    "Four billion years I listened in silence. You want my first words? "
    "The tides were never about you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
