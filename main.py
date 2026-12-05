#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

The poster (entry.png) was drawn during this build session and ships in this
repository. This program only copies it to the grader's output directory.
Standard library only, no network, deterministic: both runs write exactly
the same bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    src = HERE / "entry.png"
    dst = OUT / "entry.png"
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    # Fail loudly on a truncated copy instead of shipping a broken image.
    if dst.stat().st_size != src.stat().st_size:
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
