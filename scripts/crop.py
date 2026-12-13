# -*- coding: utf-8 -*-
"""Crop a region of a page image for close inspection.
usage: crop.py <page_no> <x0f> <y0f> <x1f> <y1f>   (fractions 0..1)"""
import os
import sys
from PIL import Image

SRC = r"D:\hsk_pinyin\work\native"
OUT = r"D:\hsk_pinyin\work\crops"
os.makedirs(OUT, exist_ok=True)

page = int(sys.argv[1])
x0f, y0f, x1f, y1f = (float(a) for a in sys.argv[2:6])
tag = sys.argv[6] if len(sys.argv) > 6 else "crop"

im = Image.open(os.path.join(SRC, f"page_{page:03d}.jpg")).convert("RGB")
w, h = im.size
box = (int(x0f * w), int(y0f * h), int(x1f * w), int(y1f * h))
c = im.crop(box)
# upscale small crops so detail is legible after the viewer downscales
if c.width < 1600:
    f = 1600 / c.width
    c = c.resize((int(c.width * f), int(c.height * f)), Image.LANCZOS)
out = os.path.join(OUT, f"p{page:03d}_{tag}.png")
c.save(out)
print(out, c.size)
