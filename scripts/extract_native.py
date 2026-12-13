# -*- coding: utf-8 -*-
"""Extract the native embedded image of each page (full scan resolution, no resampling)."""
import os
import pymupdf

SRC = r"C:\Users\baom8\OneDrive\Máy tính\New HSK Course Textbook 4-1 (HSK3.0).pdf"
OUT = r"D:\hsk_pinyin\work\native"
os.makedirs(OUT, exist_ok=True)

doc = pymupdf.open(SRC)
for i in range(doc.page_count):
    path = os.path.join(OUT, f"page_{i+1:03d}.jpg")
    if os.path.exists(path):
        continue
    info = doc[i].get_images(full=True)
    if not info:
        print("no image on page", i + 1)
        continue
    # largest image on the page
    best = None
    for im in info:
        d = doc.extract_image(im[0])
        if best is None or d["width"] * d["height"] > best["width"] * best["height"]:
            best = d
    with open(path, "wb") as f:
        f.write(best["image"])
    if (i + 1) % 20 == 0:
        print("extracted", i + 1)
print("done ->", OUT)
