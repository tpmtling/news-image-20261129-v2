#!/usr/bin/env python3
"""Entry point for news-image-20261129.

Copies the pre-rendered front page (entry.png, drawn offline by render.py)
into the output directory the grader provides. Standard library only, so it
runs unchanged in the scorer's python:3.13-slim sandbox. The copy is byte
for byte identical on every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
