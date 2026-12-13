# -*- coding: utf-8 -*-
"""Dump every page of the scanned PDF to PNG + report embedded image resolution."""
import os
import pymupdf

SRC = r"C:\Users\baom8\OneDrive\Máy tính\New HSK Course Textbook 4-1 (HSK3.0).pdf"
OUT = r"D:\hsk_pinyin\work\pages"
os.makedirs(OUT, exist_ok=True)

doc = pymupdf.open(SRC)
print("pages:", doc.page_count)

# report native image resolution on a sample of pages
for i in [0, 1, 5, 20, 60, 100, 136]:
    if i >= doc.page_count:
        continue
    info = doc[i].get_images(full=True)
    for im in info:
        xref = im[0]
        d = doc.extract_image(xref)
        print(f"page {i+1}: xref={xref} {d['width']}x{d['height']} ext={d['ext']} bytes={len(d['image'])}")

zoom = 2.0
mat = pymupdf.Matrix(zoom, zoom)
for i in range(doc.page_count):
    path = os.path.join(OUT, f"page_{i+1:03d}.png")
    if os.path.exists(path):
        continue
    pix = doc[i].get_pixmap(matrix=mat, alpha=False)
    pix.save(path)
    if (i + 1) % 20 == 0:
        print("rendered", i + 1)
print("done ->", OUT)
