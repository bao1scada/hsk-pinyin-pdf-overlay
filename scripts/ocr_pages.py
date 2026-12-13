# -*- coding: utf-8 -*-
import sys
import os
import json
from rapidocr_onnxruntime import RapidOCR

sys.stdout.reconfigure(encoding='utf-8')

def ocr_range(start_page, end_page, out_json):
    engine = RapidOCR()
    results = {}
    for p in range(start_page, end_page + 1):
        img_path = fr"D:\hsk_pinyin\work\native\page_{p:03d}.jpg"
        if not os.path.exists(img_path):
            print(f"Skipping missing {img_path}")
            continue
        res, _ = engine(img_path)
        page_lines = []
        if res:
            for box, txt, score in res:
                page_lines.append({
                    "text": txt,
                    "score": float(score),
                    "box": box
                })
        results[p] = page_lines
        print(f"Page {p:03d} OCR done: {len(page_lines)} lines extracted.")
        
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Saved OCR results to {out_json}")

if __name__ == "__main__":
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    end = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    out_file = sys.argv[3] if len(sys.argv) > 3 else r"D:\hsk_pinyin\work\ocr_30_32.json"
    ocr_range(start, end, out_file)
