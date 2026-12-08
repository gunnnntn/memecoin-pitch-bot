"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin name plus a one-sentence straight-face
pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Python standard library only. No network, no secrets, no reading of any
file outside this repository.
"""

import os
import sys


# The entry: an invented memecoin name + one straight-face pitch sentence.
# (Filled in by the next edit step; kept as a single constant so the file
# the grader runs always contains exactly one line of text.)
PITCH = (
    "GROCERY is the first memecoin backed by the price of eggs, "
    "so your portfolio finally rises every time breakfast gets more expensive."
)


def resolve_output_dir():
    """Output goes to /output (or MAKEFUN_OUTPUT_DIR), never MAKEFUN_BOT_DIR."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out


def resolve_bot_dir():
    """Source files are read via MAKEFUN_BOT_DIR, falling back to cwd."""
    return os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()


def main():
    text = PITCH.strip()
    if not text:
        print("error: PITCH is empty", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 160):
        print(f"error: entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
