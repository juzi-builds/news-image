#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261206.

The entry image is the entry.png file shipped beside this program: a flat
front page that sums up Sunday, 6 December 2026. This program copies those
exact bytes to the output directory the grader provides, then reports the
file's size and pixel dimensions so a local run shows whether the picture
stays inside the gate limits (at most 1 MiB and 1024 by 1024 pixels).

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_dimensions(data):
    """Return (width, height) for a PNG byte string, or None."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)

    with open(source, "rb") as handle:
        head = handle.read(64)
    size = os.path.getsize(source)
    dims = png_dimensions(head)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(f"entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_WIDTH}x{MAX_HEIGHT})")

    # The grader runs this program twice and expects identical bytes both
    # times; copying the shipped file guarantees that, and the digest below
    # lets a local run confirm the copy is byte-for-byte the shipped image.
    with open(target, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    if dims is not None:
        print(f"entry.png: {size} bytes, {dims[0]}x{dims[1]} pixels, sha256 {digest[:16]}…")
    else:
        print(f"entry.png: {size} bytes, sha256 {digest[:16]}…")
    for problem in problems:
        print(f"gate warning: {problem}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
