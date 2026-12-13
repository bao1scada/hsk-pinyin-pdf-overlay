# HSK Pinyin PDF Overlay Toolkit

A Python toolkit for annotating scanned Chinese **HSK 4 / HSK 5** textbook PDFs with crisp, vector **Ruby Pinyin** positioned directly above Chinese characters using **RapidOCR**, **PyMuPDF**, and **pypinyin**, along with helper scripts for cropping lesson pages, OCR extraction, vocabulary sheets, and PDF merging.

> **Note:** Copyrighted textbook PDFs and rendered output directories (`out/`, `work/`, `work_4b/`) are excluded via `.gitignore`.

---

## Key Features

- **Vector Ruby Pinyin Overlay (`scripts/overlay_hsk5_pinyin.py`)**:
  - Uses `rapidocr_onnxruntime` for character/line bounding-box localization on scanned pages.
  - Generates accurate Pinyin with `pypinyin` plus curated HSK polyphone & neutral-tone overrides (e.g., `什么`, `觉得`, `便宜`, `银行`, `长途` vs. `长大`, `一会儿`, `不耐烦`).
  - Renders clean vector Pinyin text above each Chinese line directly into the PDF with `pymupdf`.
- **Lesson Builders (`scripts/build_lesson_01.py` – `build_lesson_20.py`)**: Automated lesson-by-lesson Ruby Pinyin PDF builders for HSK 4A/4B lessons with custom textbook typography overrides.
- **PDF & Image Processing Helpers**:
  - `crop.py`, `crop_all_lessons.py`, `crop_4b_lessons.py`: Split and crop textbook spreads/pages.
  - `ocr_pages.py`, `ocr_pages_4b.py`, `extract_native.py`, `extract_pages.py`: Extract text and inspect PDF structure.
  - `build_vocab_16_20_pinyin_vi.py`: Generates vocabulary reference sheets with Pinyin and Vietnamese meanings.
  - `merge_all.py`, `merge_all_4b.py`, `montage.py`: Merge annotated lesson PDFs and create preview montages.

---

## Project Structure

```text
hsk-pinyin-pdf-overlay/
└── scripts/
    ├── overlay_hsk5_pinyin.py          # RapidOCR + PyMuPDF vector Ruby Pinyin overlay CLI
    ├── build_lesson_01.py ... 20.py    # HSK 4 lesson Ruby Pinyin generators
    ├── build_sample_page.py            # Single-page sample preview builder
    ├── build_vocab_16_20_pinyin_vi.py  # Vocabulary Pinyin + Vietnamese builder
    ├── crop.py / crop_all_lessons.py   # Page cropping utilities
    ├── ocr_pages.py / ocr_pages_4b.py  # Batch OCR extraction
    ├── merge_all.py / merge_all_4b.py  # Lesson PDF merger
    ├── extract_native.py / inspect_pdf.py
    └── montage.py                      # Page preview montage generator
```

---

## Prerequisites

- **Python 3.10+**
- Required packages:
  ```bash
  pip install pymupdf pypinyin rapidocr_onnxruntime numpy
  ```
- A TrueType font supporting Unicode Pinyin tone marks (defaults to `C:\Windows\Fonts\segoeui.ttf` on Windows; adjust `FONT_PATH` in the script for macOS/Linux).

---

## Installation

```bash
git clone https://github.com/<your-username>/hsk-pinyin-pdf-overlay.git
cd hsk-pinyin-pdf-overlay
pip install pymupdf pypinyin rapidocr_onnxruntime numpy
```

---

## Usage

### Overlay Vector Pinyin onto a Scanned PDF
Inspect CLI options in `scripts/overlay_hsk5_pinyin.py`:
```bash
python scripts/overlay_hsk5_pinyin.py --help
```

Example run:
```bash
python scripts/overlay_hsk5_pinyin.py --input path/to/textbook.pdf --output out/textbook_pinyin.pdf
```

### Other Utilities
1. Adjust `WORK_DIR` / `OUT_DIR` paths in the target script under `scripts/` to match your local folders.
2. Run cropping, OCR, lesson builders, or merging scripts:
   ```bash
   python scripts/inspect_pdf.py
   python scripts/ocr_pages.py
   python scripts/merge_all.py
   ```
