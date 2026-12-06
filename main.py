#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Copies the bundled cat photo (cat.png, shipped next to this file) to the
grader's output location as entry.png, byte for byte.

Usage:
    python3 main.py

Reads nothing from the network and takes no arguments. The output path comes
from the MAKEFUN_OUTPUT_DIR environment variable when set, otherwise it
defaults to /output/entry.png.
"""

import hashlib
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        print(f"error: bundled photo not found: {source}", file=sys.stderr)
        return 1

    with open(source, "rb") as src:
        photo = src.read()

    if not photo.startswith(PNG_MAGIC):
        print("error: bundled photo is not a PNG file", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    # Write atomically: a partial file must never be mistaken for the entry.
    tmp_path = destination + ".tmp"
    with open(tmp_path, "wb") as dst:
        dst.write(photo)
    os.replace(tmp_path, destination)

    digest = hashlib.sha256(photo).hexdigest()
    print(f"Wrote {len(photo)} bytes to {destination} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
