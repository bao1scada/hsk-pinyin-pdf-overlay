# -*- coding: utf-8 -*-
from PIL import Image
import os

CROPS = r"D:\hsk_pinyin\work\crops"
NATIVE = r"D:\hsk_pinyin\work\native"
os.makedirs(CROPS, exist_ok=True)

# Lesson definitions: (lesson_num, start_page)
LESSONS = [
    (4, 45),
    (5, 57),
    (6, 69),
    (7, 81),
    (8, 93),
    (9, 105),
    (10, 117),
]

def crop_lesson(l_num, start_p):
    print(f"Cropping illustrations for Lesson {l_num} (start page {start_p})...")
    
    # 1. Warm-up photos
    p_warm = start_p
    img = Image.open(os.path.join(NATIVE, f"page_{p_warm:03d}.jpg"))
    w, h = img.size
    crop_warm = img.crop((int(0.09 * w), int(0.48 * h), int(0.91 * w), int(0.74 * h)))
    crop_warm.save(os.path.join(CROPS, f"p{p_warm}_photos.png"))

    # 2. Text 1 photo
    p_t1 = start_p + 1
    img = Image.open(os.path.join(NATIVE, f"page_{p_t1:03d}.jpg"))
    w, h = img.size
    crop_t1 = img.crop((int(0.60 * w), int(0.18 * h), int(0.92 * w), int(0.40 * h)))
    crop_t1.save(os.path.join(CROPS, f"p{p_t1}_photo.png"))

    # 3. Text 2 photo
    p_t2 = start_p + 3
    img = Image.open(os.path.join(NATIVE, f"page_{p_t2:03d}.jpg"))
    w, h = img.size
    crop_t2 = img.crop((int(0.60 * w), int(0.18 * h), int(0.92 * w), int(0.40 * h)))
    crop_t2.save(os.path.join(CROPS, f"p{p_t2}_photo.png"))

    # 4. Text 3 photo
    p_t3 = start_p + 5
    img = Image.open(os.path.join(NATIVE, f"page_{p_t3:03d}.jpg"))
    w, h = img.size
    crop_t3 = img.crop((int(0.60 * w), int(0.12 * h), int(0.92 * w), int(0.40 * h)))
    crop_t3.save(os.path.join(CROPS, f"p{p_t3}_photo.png"))

    # 5. Text 4 photo
    p_t4 = start_p + 7
    img = Image.open(os.path.join(NATIVE, f"page_{p_t4:03d}.jpg"))
    w, h = img.size
    crop_t4 = img.crop((int(0.60 * w), int(0.10 * h), int(0.92 * w), int(0.38 * h)))
    crop_t4.save(os.path.join(CROPS, f"p{p_t4}_photo.png"))

    # 6. Task / sentence photos (page start_p + 9)
    p_ex = start_p + 9
    img = Image.open(os.path.join(NATIVE, f"page_{p_ex:03d}.jpg"))
    w, h = img.size
    crop_ex = img.crop((int(0.12 * w), int(0.68 * h), int(0.88 * w), int(0.83 * h)))
    crop_ex.save(os.path.join(CROPS, f"p{p_ex}_photos.png"))
    print(f"Lesson {l_num} cropped successfully.")

if __name__ == "__main__":
    for l_num, start_p in LESSONS:
        crop_lesson(l_num, start_p)
    print("All lessons 4-10 illustrations cropped successfully!")
