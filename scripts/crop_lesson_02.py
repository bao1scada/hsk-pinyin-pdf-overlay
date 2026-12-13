# -*- coding: utf-8 -*-
from PIL import Image
import os

CROPS = r"D:\hsk_pinyin\work\crops"
NATIVE = r"D:\hsk_pinyin\work\native"
os.makedirs(CROPS, exist_ok=True)

# P22: Warm-up photos grid (6 photos A-F)
img22 = Image.open(os.path.join(NATIVE, "page_022.jpg"))
w, h = img22.size
crop22 = img22.crop((int(0.09 * w), int(0.48 * h), int(0.91 * w), int(0.74 * h)))
crop22.save(os.path.join(CROPS, "p22_photos.png"))
print("p22_photos saved")

# P23: Text 1 photo
img23 = Image.open(os.path.join(NATIVE, "page_023.jpg"))
w, h = img23.size
crop23 = img23.crop((int(0.60 * w), int(0.20 * h), int(0.92 * w), int(0.41 * h)))
crop23.save(os.path.join(CROPS, "p23_photo.png"))
print("p23_photo saved")

# P25: Text 2 photo
img25 = Image.open(os.path.join(NATIVE, "page_025.jpg"))
w, h = img25.size
crop25 = img25.crop((int(0.60 * w), int(0.20 * h), int(0.92 * w), int(0.40 * h)))
crop25.save(os.path.join(CROPS, "p25_photo.png"))
print("p25_photo saved")

# P27: Text 3 photo (Living room furniture)
img27 = Image.open(os.path.join(NATIVE, "page_027.jpg"))
w, h = img27.size
crop27 = img27.crop((int(0.58 * w), int(0.12 * h), int(0.92 * w), int(0.44 * h)))
crop27.save(os.path.join(CROPS, "p27_photo.png"))
print("p27_photo saved")

# P29: Text 4 photo (House & coins)
img29 = Image.open(os.path.join(NATIVE, "page_029.jpg"))
w, h = img29.size
crop29 = img29.crop((int(0.60 * w), int(0.08 * h), int(0.92 * w), int(0.26 * h)))
crop29.save(os.path.join(CROPS, "p29_photo.png"))
print("p29_photo saved")

# P31: 3 task photos (Landlord, Towel, Dream house)
img31 = Image.open(os.path.join(NATIVE, "page_031.jpg"))
w, h = img31.size
crop31 = img31.crop((int(0.12 * w), int(0.41 * h), int(0.88 * w), int(0.54 * h)))
crop31.save(os.path.join(CROPS, "p31_photos.png"))
print("p31_photos saved")
