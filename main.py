#!/usr/bin/env python3
"""News image, 4 December 2026 — make.fun entry.

Copies the entry image (one picture summing up the world's news of
Friday 4 December 2026) to /output/entry.png. The image was made
in-session from the day's reported news: the Hormuz standoff, Kim's
China visit and the coming Trump-Xi G20 meeting, the Kyiv mall
strike and Estonia shutting its Russia border, Nvidia's Huang
before the U.S. Senate, the Nobel row, and the record El Nino.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    src = os.path.join(HERE, "entry.png")
    dst = "/output/entry.png"
    if not os.path.exists(src):
        raise SystemExit("entry.png missing from the repository")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit(f"entry.png is over the {MAX_BYTES} byte limit")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
