#!/usr/bin/env python3
"""Entry program: copy the front-page image to the output directory.

The image (entry.png) is drawn by draw.py and held in this repository; this
program only copies it, so both runs write the same bytes. Standard library
only, no network.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
