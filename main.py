#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Writes the cat photo shipped in this repository (cat.png) to the
output directory as entry.png.

Pure Python standard library, no network access, no randomness:
two runs produce byte-identical output.
"""

import os
import shutil


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    # copyfile copies only the bytes, so the output is deterministic.
    shutil.copyfile(source, dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
