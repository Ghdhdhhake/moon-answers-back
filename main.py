#!/usr/bin/env python3
"""Entry program for make.fun contest "The Moon Finally Answers Back".

Writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), with no trailing newline.

Gate (from the contest RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 240 characters, a single line, and not only whitespace. The
self-check asserts in main() enforce exactly that before writing.

Why this line fits the brief: the contest asks for the Moon's first
words after eons of silence. The entry gives the Moon a voice that is
ancient and unimpressed -- it opens with the scale of its patience
("Four billion years I listened in silence"), invites the reader in
("You want my first words?"), and then deflates humanity's
self-importance with the punchline: the tides, the most famous thing
the Moon "does" for us, were never about us at all. It reads as the
Moon answering back, not a human describing the Moon.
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
