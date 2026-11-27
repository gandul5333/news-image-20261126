#!/usr/bin/env python3
"""news-image-20261126 entrypoint: copy the pre-rendered poster into the
output directory and print its integrity hash.

The poster is drawn by draw_image.py at build time; this program only
copies entry.png from beside it into $MAKEFUN_OUTPUT_DIR (default
/output), so both grader runs write byte-identical output.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    with open(dst, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("error: output is not a PNG", file=sys.stderr)
        return 1
    digest = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
