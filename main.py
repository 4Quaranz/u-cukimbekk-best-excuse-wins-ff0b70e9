#!/usr/bin/env python3
"""Best Excuse Wins — make.fun u-cukimbekk-best-excuse-wins-ff0b70e9.

Writes one line, 1 to 140 characters: the funniest excuse for missing a
deadline, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: two runs write identical
bytes. The line is written with no trailing newline, so the file holds
exactly the line and nothing else.
"""

import os
import sys

# The line: the deadline was outsourced to the speaker's future self, and
# the future self quit on the spot. A concrete office verb (outsourced),
# a sharp turn in the last three words (he just quit), and a voice you can
# say out loud to a colleague without extra context. 62 characters, one
# sentence, inside the 1-140 gate.
LINE = "I outsourced the deadline to my future self, and he just quit."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    if "  " in LINE:
        print("error: line must not contain double spaces", file=sys.stderr)
        return 1
    if LINE[-1] not in ".!?":
        print("error: line must end with sentence punctuation",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
