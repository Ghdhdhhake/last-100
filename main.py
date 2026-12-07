"""Write the entry line for make.fun's "What You'd Do With Your Last $100".

The entry is one line of at most 280 characters: exactly what the entrant
would spend their last $100 on and why. The program writes it, with no
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt and gates on the
competition's constraints before writing.

The line is written to the judge's brief: a concrete buy with real amounts
($78 + $22), plain words, and one honest detail (never having picked up
the check) so it sticks after a single read.
"""

import os
import sys

ENTRY = (
    "I'd spend my last $100 on one steak dinner with my dad — $78 on ribeye "
    "and two beers, $22 on the tip — because he taught me everything and "
    "I've never once picked up the check."
)


def main() -> int:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    assert out_dir, "MAKEFUN_OUTPUT_DIR is not set"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
