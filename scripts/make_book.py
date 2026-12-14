#!/usr/bin/env python3
"""Combine cleaned A4 pages into one print PDF.
Usage: make_book.py OUT.pdf page1.png page2.png ... [--blank-backs]
--blank-backs inserts an empty page after each image (single-sided coloring, no bleed-through).
"""
import sys
from PIL import Image
args = sys.argv[1:]
blank = "--blank-backs" in args
args = [x for x in args if x != "--blank-backs"]
out, files = args[0], args[1:]
pages = []
for f in files:
    im = Image.open(f).convert("1")
    pages.append(im)
    if blank:
        pages.append(Image.new("1", im.size, 1))
pages[0].save(out, save_all=True, append_images=pages[1:], resolution=300)
print(f"OK {out}: {len(pages)} pages")
