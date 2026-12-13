# -*- coding: utf-8 -*-
"""Build a contact sheet of page thumbnails to survey document structure."""
import os
import sys
from PIL import Image

SRC = r"D:\hsk_pinyin\work\native"
OUT = r"D:\hsk_pinyin\work\sheets"
os.makedirs(OUT, exist_ok=True)

start = int(sys.argv[1])
end = int(sys.argv[2])
cols = 6
tw = 300
files = [os.path.join(SRC, f"page_{i:03d}.jpg") for i in range(start, end + 1)]
files = [f for f in files if os.path.exists(f)]
rows = (len(files) + cols - 1) // cols
th = int(tw * 3300 / 2400)
sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), "white")
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for idx, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    im.thumbnail((tw, th))
    r, c = divmod(idx, cols)
    x, y = c * tw, r * (th + 18)
    sheet.paste(im, (x, y + 18))
    d.text((x + 4, y + 4), os.path.basename(f), fill="red")
out = os.path.join(OUT, f"sheet_{start:03d}_{end:03d}.jpg")
sheet.save(out, quality=80)
print(out, sheet.size)
