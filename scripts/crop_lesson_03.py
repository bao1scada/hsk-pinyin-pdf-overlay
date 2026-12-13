# -*- coding: utf-8 -*-
from PIL import Image
import os

CROPS = r"D:\hsk_pinyin\work\crops"
NATIVE = r"D:\hsk_pinyin\work\native"
os.makedirs(CROPS, exist_ok=True)

# P33: Warm-up photos grid
img33 = Image.open(os.path.join(NATIVE, "page_033.jpg"))
w, h = img33.size
crop33 = img33.crop((int(0.09 * w), int(0.48 * h), int(0.91 * w), int(0.74 * h)))
crop33.save(os.path.join(CROPS, "p33_photos.png"))
print("p33_photos saved")

# P34: Text 1 photo
img34 = Image.open(os.path.join(NATIVE, "page_034.jpg"))
w, h = img34.size
crop34 = img34.crop((int(0.60 * w), int(0.18 * h), int(0.92 * w), int(0.39 * h)))
crop34.save(os.path.join(CROPS, "p34_photo.png"))
print("p34_photo saved")

# P36: Text 2 photo
img36 = Image.open(os.path.join(NATIVE, "page_036.jpg"))
w, h = img36.size
crop36 = img36.crop((int(0.60 * w), int(0.18 * h), int(0.92 * w), int(0.39 * h)))
crop36.save(os.path.join(CROPS, "p36_photo.png"))
print("p36_photo saved")

# P38: Text 3 photo
img38 = Image.open(os.path.join(NATIVE, "page_038.jpg"))
w, h = img38.size
crop38 = img38.crop((int(0.60 * w), int(0.12 * h), int(0.92 * w), int(0.40 * h)))
crop38.save(os.path.join(CROPS, "p38_photo.png"))
print("p38_photo saved")

# P40: Text 4 photo
img40 = Image.open(os.path.join(NATIVE, "page_040.jpg"))
w, h = img40.size
crop40 = img40.crop((int(0.60 * w), int(0.12 * h), int(0.92 * w), int(0.38 * h)))
crop40.save(os.path.join(CROPS, "p40_photo.png"))
print("p40_photo saved")

# P42: 3 task photos (结账, 密码, 身份证)
img42 = Image.open(os.path.join(NATIVE, "page_042.jpg"))
w, h = img42.size
crop42 = img42.crop((int(0.12 * w), int(0.68 * h), int(0.88 * w), int(0.82 * h)))
crop42.save(os.path.join(CROPS, "p42_photos.png"))
print("p42_photos saved")
