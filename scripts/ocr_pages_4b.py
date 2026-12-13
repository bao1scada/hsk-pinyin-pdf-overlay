# -*- coding: utf-8 -*-
"""Run RapidOCR on HSK 4B pages."""
import sys
import os
import json
from rapidocr_onnxruntime import RapidOCR

sys.stdout.reconfigure(encoding='utf-8')

def ocr_range(start_page, end_page, out_json):
    engine = RapidOCR()
    results = {}
    for p in range(start_page, end_page + 1):
        img_path = fr"D:\Antigravitypj\hsk_pinyin\work_4b\native\page_{p:03d}.jpg"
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
        
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Saved OCR results to {out_json}")

    # Also dump simple text format for easy reading
    txt_out = out_json.replace(".json", ".txt")
    with open(txt_out, "w", encoding="utf-8") as f:
        for p, lines in results.items():
            f.write(f"=== PAGE {p} ===\n")
            for line in lines:
                f.write(line["text"] + "\n")
    print(f"Saved text dump to {txt_out}")

if __name__ == "__main__":
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    end = int(sys.argv[2]) if len(sys.argv) > 2 else 26
    out_file = sys.argv[3] if len(sys.argv) > 3 else r"D:\Antigravitypj\hsk_pinyin\work_4b\ocr_lesson_11.json"
    ocr_range(start, end, out_file)
