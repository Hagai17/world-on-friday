#!/usr/bin/env python3
"""The World on Friday — entry for the make.fun news-image-20261127 bounty.

The front page itself (page.html, rendered once into entry.png with a
headless browser) is a finished broadsheet: 63 sourced stories from
Friday, 27 November 2026 — 3 illustrated leads, 27 numbered stories with
CONFIRMED / REPORTED labels, 33 regional one-liners, a UTC timeline, a
numbered world map and a DATE CHECK box of stories deliberately left
out as older news.

This program's only job is to deliver that page, byte for byte, to the
bounty's output file. It reads entry.png from this repository and writes
it to $MAKEFUN_OUTPUT_DIR/entry.png (falling back to /output/entry.png).
The copy is deterministic: the same input file always produces the same
output bytes, so repeated runs are identical.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: {SOURCE} is missing", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(SOURCE, "rb") as fh:
        payload = fh.read()
    if not payload.startswith(PNG_SIGNATURE):
        print("error: entry.png does not start with a PNG signature", file=sys.stderr)
        return 1
    with open(dest, "wb") as fh:
        fh.write(payload)
    print(f"wrote {dest} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
