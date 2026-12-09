#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes one joke, a single line about being lazy, to entry.txt and
prints it to stdout. The output directory defaults to /output and
honours $MAKEFUN_OUTPUT_DIR when set.

Why this line: the twist lands mid-sentence — "sitting is just
standing with extra steps" inverts a premise nobody states outright —
and the kicker ("returned it from the couch") pays it off from exactly
where a lazy person would be. One sentence, no filler, no alarm clock,
no couch-potato cliche, no "I'll do it tomorrow". The gate self-check
below refuses to write a line that is blank, over the 200-character
cap, or split across lines, so a bad edit can never ship an invalid
entry.
"""

import os
import sys

ENTRY = "I bought a standing desk, then realised sitting is just standing with extra steps \u2014 so I returned it from the couch."


def main() -> int:
    # Gate self-check: the competition accepts 1-200 characters, a
    # single non-blank line. Refuse to write anything invalid.
    if not ENTRY.strip():
        print("error: entry is blank", file=sys.stderr)
        return 1
    if len(ENTRY) > 200:
        print(f"error: entry is {len(ENTRY)} chars, over the 200 cap",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
