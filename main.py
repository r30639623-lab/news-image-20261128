#!/usr/bin/env python3
"""News 28 entry: reproduce the front page image for 28 November 2026.

The newspaper front page (35 stories, 7 regions) is stored in this
repository as news-v2.png. This program copies those exact bytes to the
output directory the grader provides, so every run produces the same
file, byte for byte. It never writes anywhere else, and it never
deletes the output directory first.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "news-v2.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
