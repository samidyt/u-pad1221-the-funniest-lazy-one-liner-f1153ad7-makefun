#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes one joke, a single line about being lazy, to entry.txt and
prints it to stdout. The output directory defaults to /output and
honours $MAKEFUN_OUTPUT_DIR when set.
"""

import os
import sys

ENTRY = "I bought a standing desk, then realised sitting is just standing with extra steps \u2014 so I returned it from the couch."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
