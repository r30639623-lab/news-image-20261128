"""News 28 entry: write the front page image to the grader output dir.

The program holds one image, news-v1.png, a newspaper front page that
sums up Saturday 28 November 2026 in 35 stories across 7 regions. It
copies those exact bytes to $MAKEFUN_OUTPUT_DIR/entry.png. No network,
no randomness, no clock: two runs write the same bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news-v1.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    with open(SOURCE, "rb") as fh:
        size = len(fh.read())
    # The copy must be exact: same byte count as the source, or fail loudly.
    if os.path.getsize(target) != size:
        print("copied file size does not match the source", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
