# -*- coding: utf-8 -*-
"""Inspect the HSK textbook PDF: structure, text layer, fonts, images."""
import sys
import pymupdf

SRC = r"C:\Users\baom8\OneDrive\Máy tính\New HSK Course Textbook 4-1 (HSK3.0).pdf"

doc = pymupdf.open(SRC)
print("pages:", doc.page_count)
print("metadata:", doc.metadata)
print("is_encrypted:", doc.is_encrypted, "needs_pass:", doc.needs_pass)
toc = doc.get_toc()
print("toc entries:", len(toc))
for t in toc[:40]:
    print("   TOC", t)

fonts_seen = {}
for i in range(min(6, doc.page_count)):
    p = doc[i]
    txt = p.get_text()
    imgs = p.get_images(full=True)
    print("=" * 70)
    print(f"PAGE {i+1} size={p.rect} textlen={len(txt)} images={len(imgs)} drawings={len(p.get_drawings())}")
    for f in p.get_fonts(full=True):
        fonts_seen[f[3]] = fonts_seen.get(f[3], 0) + 1
    print("--- text ---")
    print(txt[:900])

print("=" * 70)
print("FONTS on first pages:", fonts_seen)

# global scan: how many pages have little/no text (scanned?)
empty = 0
imgonly = 0
total_chars = 0
for i in range(doc.page_count):
    p = doc[i]
    t = p.get_text().strip()
    total_chars += len(t)
    if len(t) < 20:
        empty += 1
        if p.get_images(full=True):
            imgonly += 1
print(f"pages with <20 chars of text: {empty} (of which have images: {imgonly})")
print("total chars:", total_chars)
