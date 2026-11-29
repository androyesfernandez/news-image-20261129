#!/usr/bin/env python3
"""news-image-20261129: write the poster to /output/entry.png.

The poster (entry.png, 1024x1024) sums up Sunday 29 November 2026's world
news in one image: 46 stories, 13 drawn, across 8 regions. The program is a
plain standard-library copy: it ships the image and writes it out, so both
runs produce byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT, "entry.png")


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    if size > 1048576:
        print(f"entry.png too large: {size} bytes (limit 1 MiB)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
