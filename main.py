#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short, funny excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a straight-faced excuse a boss might actually hear, with the
twist landing inside the line itself — the alarm clock, the one thing
whose job is to wake you, has gone on strike.
"""

import os
import stat
import sys

LINE = "Sorry I'm late \u2014 my alarm clock unionized overnight and refuses to work before nine."

MAX_CHARS = 140


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        print(f"entry must be 1-{MAX_CHARS} non-blank chars, got {len(text)}",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read it back and confirm the exact bytes landed: the gate counts
    # every character, so a truncated or re-encoded write must fail loudly.
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != text:
        print("round-trip check failed: written bytes differ", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars, {len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
