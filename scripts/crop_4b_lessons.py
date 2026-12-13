# -*- coding: utf-8 -*-
"""Crop all illustrations for HSK 4B (Lessons 11 to 20)."""
from PIL import Image
import os

CROPS = r"D:\Antigravitypj\hsk_pinyin\work_4b\crops"
NATIVE = r"D:\Antigravitypj\hsk_pinyin\work_4b\native"
os.makedirs(CROPS, exist_ok=True)

# Copy Xiaoyu mascot image if available
xiaoyu_src = r"D:\Antigravitypj\hsk_pinyin\work\crops\p21_xiaoyu.png"
if os.path.exists(xiaoyu_src):
    import shutil
    shutil.copy(xiaoyu_src, os.path.join(CROPS, "p21_xiaoyu.png"))
    print("Copied Xiaoyu mascot image.")

# Lesson starting pages
LESSONS_4B = [
    (11, 15),
    (12, 27),
    (13, 39),
    (14, 52),
    (15, 64),
    (16, 76),
    (17, 88),
    (18, 100),
    (19, 113),
    (20, 125),
]

# Per-lesson warm-up crop overrides as (top, bottom) fractions of page height.
# Lesson 11's source header sits higher on the page than the other lessons, so
# the default 0.46 top edge clips it in half.  Raise the top to include the full
# "热身 Warm-Up" bar and stop above the option labels that the page re-creates.
WARM_CROP_OVERRIDES = {
    11: (0.442, 0.729),
}

def crop_lesson(l_num, start_p):
    print(f"Cropping illustrations for Lesson {l_num} (start page {start_p})...")
    
    # 1. Warm-up photos
    p_warm = start_p
    img = Image.open(os.path.join(NATIVE, f"page_{p_warm:03d}.jpg"))
    w, h = img.size
    y0, y1 = WARM_CROP_OVERRIDES.get(l_num, (0.46, 0.75))
    crop_warm = img.crop((int(0.08 * w), int(y0 * h), int(0.92 * w), int(y1 * h)))
    crop_warm.save(os.path.join(CROPS, f"p{p_warm}_photos.png"))

    # 2. Text 1 photo
    p_t1 = start_p + 1
    img = Image.open(os.path.join(NATIVE, f"page_{p_t1:03d}.jpg"))
    w, h = img.size
    crop_t1 = img.crop((int(0.58 * w), int(0.16 * h), int(0.93 * w), int(0.42 * h)))
    crop_t1.save(os.path.join(CROPS, f"p{p_t1}_photo.png"))

    # 3. Text 2 photo
    p_t2 = start_p + 3
    img = Image.open(os.path.join(NATIVE, f"page_{p_t2:03d}.jpg"))
    w, h = img.size
    crop_t2 = img.crop((int(0.58 * w), int(0.16 * h), int(0.93 * w), int(0.42 * h)))
    crop_t2.save(os.path.join(CROPS, f"p{p_t2}_photo.png"))

    # 4. Text 3 photo
    p_t3 = start_p + 5
    img = Image.open(os.path.join(NATIVE, f"page_{p_t3:03d}.jpg"))
    w, h = img.size
    crop_t3 = img.crop((int(0.58 * w), int(0.12 * h), int(0.93 * w), int(0.40 * h)))
    crop_t3.save(os.path.join(CROPS, f"p{p_t3}_photo.png"))

    # 5. Text 4 photo
    p_t4 = start_p + 7
    img = Image.open(os.path.join(NATIVE, f"page_{p_t4:03d}.jpg"))
    w, h = img.size
    crop_t4 = img.crop((int(0.58 * w), int(0.10 * h), int(0.93 * w), int(0.40 * h)))
    crop_t4.save(os.path.join(CROPS, f"p{p_t4}_photo.png"))

    # 6. Task / sentence photos
    p_ex = start_p + 9
    img = Image.open(os.path.join(NATIVE, f"page_{p_ex:03d}.jpg"))
    w, h = img.size
    crop_ex = img.crop((int(0.08 * w), int(0.50 * h), int(0.92 * w), int(0.77 * h)))
    crop_ex.save(os.path.join(CROPS, f"p{p_ex}_photos.png"))

def main():
    for l_num, start_p in LESSONS_4B:
        crop_lesson(l_num, start_p)
    print("All HSK 4B lesson illustrations cropped successfully!")

if __name__ == "__main__":
    main()
