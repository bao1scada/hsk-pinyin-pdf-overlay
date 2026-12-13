# -*- coding: utf-8 -*-
"""
Overlay vector Ruby Pinyin directly onto scanned HSK 5 textbook PDFs
using RapidOCR line/box localization + PyMuPDF + pypinyin.
"""
import argparse
import os
import re
import shutil
import time
import numpy as np
import pymupdf
import pypinyin
from rapidocr_onnxruntime import RapidOCR

FONT_PATH = r"C:\Windows\Fonts\segoeui.ttf"
PINYIN_COLOR = (0.08, 0.29, 0.51)  # dark blue-teal (#144b82)

# Targeted HSK5 polyphone & neutral-tone overrides (char-by-char matching)
POLYPHONE_OVERRIDES = {
    "什么": ["shén", "me"],
    "为什么": ["wèi", "shén", "me"],
    "干什么": ["gàn", "shén", "me"],
    "怎么": ["zěn", "me"],
    "怎么样": ["zěn", "me", "yàng"],
    "那么": ["nà", "me"],
    "这么": ["zhè", "me"],
    "我们": ["wǒ", "men"],
    "你们": ["nǐ", "men"],
    "他们": ["tā", "men"],
    "她们": ["tā", "men"],
    "人们": ["rén", "men"],
    "孩子们": ["hái", "zi", "men"],
    "评委们": ["píng", "wěi", "men"],
    "觉得": ["jué", "de"],
    "记得": ["jì", "de"],
    "显得": ["xiǎn", "de"],
    "值得": ["zhí", "de"],
    "不得了": ["bù", "dé", "liǎo"],
    "不得不": ["bù", "dé", "bù"],
    "这时候": ["zhè", "shí", "hou"],
    "那时候": ["nà", "shí", "hou"],
    "时候": ["shí", "hou"],
    "东西": ["dōng", "xi"],
    "便宜": ["pián", "yi"],
    "银行": ["yín", "háng"],
    "长途": ["cháng", "tú"],
    "长大": ["zhǎng", "dà"],
    "长年": ["cháng", "nián"],
    "不耐烦": ["bú", "nài", "fán"],
    "一会儿": ["yí", "huì", "r"],
    "差点儿": ["chà", "diǎn", "r"],
    "这儿": ["zhè", "r"],
    "那儿": ["nà", "r"],
    "哪儿": ["nǎ", "r"],
    "一点儿": ["yì", "diǎn", "r"],
    "应该": ["yīng", "gāi"],
    "一辈子": ["yí", "bèi", "zi"],
    "一下子": ["yí", "xià", "zi"],
    "妻子": ["qī", "zi"],
    "孩子": ["hái", "zi"],
    "蚊子": ["wén", "zi"],
    "桌子": ["zhuō", "zi"],
    "被子": ["bèi", "zi"],
    "椅子": ["yǐ", "zi"],
    "房子": ["fáng", "zi"],
    "屋子": ["wū", "zi"],
    "样子": ["yàng", "zi"],
    "日子": ["rì", "zi"],
    "脑子": ["nǎo", "zi"],
    "家伙": ["jiā", "huo"],
    "老婆": ["lǎo", "po"],
    "丈夫": ["zhàng", "fu"],
    "大夫": ["dài", "fu"],
    "工夫": ["gōng", "fu"],
    "爸爸": ["bà", "ba"],
    "妈妈": ["mā", "ma"],
    "爷爷": ["yé", "ye"],
    "奶奶": ["nǎi", "nai"],
    "姥姥": ["lǎo", "lao"],
    "舅舅": ["jiù", "jiu"],
    "姑姑": ["gū", "gu"],
    "哥哥": ["gē", "ge"],
    "姐姐": ["jiě", "jie"],
    "弟弟": ["dì", "di"],
    "妹妹": ["mèi", "mei"],
    "朋友": ["péng", "you"],
    "亲戚": ["qīn", "qi"],
    "关系": ["guān", "xi"],
    "漂亮": ["piào", "liang"],
    "认识": ["rèn", "shi"],
    "知道": ["zhī", "dao"],
    "意思": ["yì", "si"],
    "喜欢": ["xǐ", "huan"],
    "明白": ["míng", "bai"],
    "清楚": ["qīng", "chu"],
    "故事": ["gù", "shi"],
    "称呼": ["chēng", "hu"],
    "照顾": ["zhào", "gu"],
    "消息": ["xiāo", "xi"],
    "高兴": ["gāo", "xìng"],
    "答应": ["dā", "ying"],
    "精神": ["jīng", "shen"],
    "热闹": ["rè", "nao"],
    "休息": ["xiū", "xi"],
    "问题": ["wèn", "tí"],
    "眼睛": ["yǎn", "jing"],
    "耳朵": ["ěr", "duo"],
    "窗户": ["chuāng", "hu"],
    "容易": ["róng", "yì"],
    "实在": ["shí", "zài"],
    "厉害": ["lì", "hai"],
    "抱怨": ["bào", "yuàn"],
    "叙述": ["xù", "shù"],
    "因为": ["yīn", "wèi"],
    "为了": ["wèi", "le"],
    "认为": ["rèn", "wéi"],
    "作为": ["zuò", "wéi"],
    "行为": ["xíng", "wéi"],
    "觉得": ["jué", "de"],
    "睡觉": ["shuì", "jiào"],
    "头发": ["tóu", "fa"],
    "发现": ["fā", "xiàn"],
    "发生": ["fā", "shēng"],
    "音乐": ["yīn", "yuè"],
    "快乐": ["kuài", "lè"],
    "好听": ["hǎo", "tīng"],
    "好看": ["hǎo", "kàn"],
    "爱好": ["ài", "hào"],
    "多少": ["duō", "shao"],
    "看见": ["kàn", "jiàn"],
    "看着": ["kàn", "zhe"],
    "靠着": ["kào", "zhe"],
    "笑着": ["xiào", "zhe"],
    "红着": ["hóng", "zhe"],
    "睡着": ["shuì", "zháo"],
    "睡着了": ["shuì", "zháo", "le"],
    "走了": ["zǒu", "le"],
    "站了起来": ["zhàn", "le", "qǐ", "lái"],
    "了起来": ["le", "qǐ", "lái"],
    "重重": ["zhòng", "zhòng"],
    "重要": ["zhòng", "yào"],
    "重点": ["zhòng", "diǎn"],
    "重新": ["chóng", "xīn"],
    "重复": ["chóng", "fù"],
    "无数": ["wú", "shù"],
    "数学": ["shù", "xué"],
    "数一数": ["shǔ", "yi", "shǔ"],
    "难受": ["nán", "shòu"],
    "患难": ["huàn", "nàn"],
    "苦难": ["kǔ", "nàn"],
    "空着": ["kōng", "zhe"],
    "空气": ["kōng", "qì"],
    "有空": ["yǒu", "kòng"],
    "没空": ["méi", "kòng"],
    "还": ["hái"],
}

SINGLE_NEUTRAL = {
    "了": "le",
    "的": "de",
    "地": "de",
    "着": "zhe",
    "吗": "ma",
    "呢": "ne",
    "吧": "ba",
    "啊": "a",
    "呀": "ya",
    "们": "men",
}


def get_zh_pinyin_list(zh_run: str):
    """Return a list of pinyin strings aligned 1-to-1 with characters in zh_run."""
    base_pys = [p[0] for p in pypinyin.pinyin(zh_run, style=pypinyin.Style.TONE, heteronym=False)]
    if len(base_pys) != len(zh_run):
        # Fallback char-by-char if pypinyin returns mismatched length
        base_pys = [pypinyin.pinyin(ch, style=pypinyin.Style.TONE, heteronym=False)[0][0] for ch in zh_run]

    # Single-char neutral particle overrides first
    for i, ch in enumerate(zh_run):
        if ch in SINGLE_NEUTRAL:
            base_pys[i] = SINGLE_NEUTRAL[ch]

    # Multi-char dictionary overrides (longest match wins)
    i = 0
    n = len(zh_run)
    while i < n:
        matched = False
        for length in (5, 4, 3, 2):
            if i + length <= n:
                sub = zh_run[i : i + length]
                if sub in POLYPHONE_OVERRIDES:
                    rep = POLYPHONE_OVERRIDES[sub]
                    if len(rep) == length:
                        base_pys[i : i + length] = rep
                        i += length
                        matched = True
                        break
        if not matched:
            i += 1
    return base_pys


def line_char_pinyin(text: str):
    """Return list of (char, pinyin_or_None) aligned to every char in text."""
    result = [None] * len(text)
    for m in re.finditer(r"[\u4e00-\u9fff]+", text):
        run = m.group(0)
        pys = get_zh_pinyin_list(run)
        for idx, py in enumerate(pys):
            result[m.start() + idx] = py
    return list(zip(text, result))


def char_weight(ch: str) -> float:
    o = ord(ch)
    if 0x4E00 <= o <= 0x9FFF or 0x3000 <= o <= 0x303F or 0xFF00 <= o <= 0xFFEF:
        return 1.0
    if ch.isspace():
        return 0.35
    return 0.48


def is_peach_shengci_bg(img: np.ndarray, scale: float, x0: float, y0: float, x1: float, y1: float) -> bool:
    """Detect whether a box sits inside the peach/tan 生词 (New Words) sidebar."""
    if x0 < 305:
        return False
    px0 = max(0, int(x0 / scale))
    py0 = max(0, int(y0 / scale))
    px1 = min(img.shape[1], int(x1 / scale))
    py1 = min(img.shape[0], int(y1 / scale))
    if px1 <= px0 or py1 <= py0:
        return False
    patch = img[py0:py1, px0:px1]
    # Sample brightest 35% of pixels (paper background behind text) to avoid dark ink bias
    luma = patch.mean(axis=2)
    thresh = np.percentile(luma, 65)
    bg = patch[luma >= thresh]
    if len(bg) == 0:
        return False
    r, g, b = bg.mean(axis=0)
    # Peach background on HSK5 scans typically has noticeably lower blue than red/green (R-B >= 14, R > 220)
    return (r > 218) and (r - b >= 12) and (g - b >= 5)


def has_adjacent_latin_pinyin(boxes, idx: int) -> bool:
    """Detect printed pinyin/POS to the immediate right of a 生词 word in right column."""
    x0, y0, x1, y1, txt, _ = boxes[idx]
    if x0 < 310:
        return False
    yc = 0.5 * (y0 + y1)
    for j, (ox0, oy0, ox1, oy1, otxt, _) in enumerate(boxes):
        if j == idx:
            continue
        oyc = 0.5 * (oy0 + oy1)
        if abs(oyc - yc) < 9.0 and ox0 > x1 - 4 and ox0 - x1 < 85:
            if re.search(r"[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]", otxt):
                return True
    return False


def annotate_page(page, ocr: RapidOCR, font: pymupdf.Font, dpi: int, base_fs: float, y_offset: float):
    pix = page.get_pixmap(dpi=dpi)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
    if pix.n == 4:
        img = img[:, :, :3]

    raw, _ = ocr(img)
    if not raw:
        return 0

    scale = 72.0 / dpi
    pw, ph = page.rect.width, page.rect.height
    boxes = []
    for box, txt, score in raw:
        xs = [pt[0] * scale for pt in box]
        ys = [pt[1] * scale for pt in box]
        boxes.append((min(xs), min(ys), max(xs), max(ys), txt, float(score)))

    placed = 0
    for idx, (x0, y0, x1, y1, txt, score) in enumerate(boxes):
        if score < 0.52:
            continue
        if not re.search(r"[\u4e00-\u9fff]", txt):
            continue
        # Skip running headers, footers, right-edge vertical title, and edge noise
        if y0 < 52.0 or y1 > ph - 42.0 or x0 > pw - 52.0:
            continue
        # Skip rotated/vertical boxes (h significantly > w) except 1-char horizontal lines
        box_w, box_h = x1 - x0, y1 - y0
        if box_h > 26.0 and box_h > box_w * 1.35:
            continue
        # Skip 生词 (New Words) sidebar which already prints Pinyin & Vietnamese
        if is_peach_shengci_bg(img, scale, x0, y0, x1, y1) or has_adjacent_latin_pinyin(boxes, idx):
            continue

        # Compute tightest vertical gap to any box directly above this line
        min_vgap = 999.0
        for j, (ox0, oy0, ox1, oy1, otxt, _) in enumerate(boxes):
            if j == idx:
                continue
            if ox0 < x1 - 2 and ox1 > x0 + 2 and oy1 <= y0 + 1.5 and y0 - oy1 < min_vgap:
                min_vgap = y0 - oy1

        pairs = line_char_pinyin(txt)
        weights = [char_weight(ch) for ch, _ in pairs]
        tot_w = sum(weights)
        if tot_w <= 0:
            continue

        cur_x = x0
        span_w = x1 - x0
        for (ch, py), wt in zip(pairs, weights):
            slot_w = span_w * (wt / tot_w)
            cx = cur_x + 0.5 * slot_w
            cur_x += slot_w
            if not py:
                continue
            fs = base_fs
            # Slightly bigger pinyin when printed heading text itself is taller
            if 17.5 <= box_h <= 25.0:
                fs = min(6.4, base_fs + 0.6)
            # Shrink pinyin slightly in tight multi-line table cells so it never touches the line above
            local_y_off = y_offset
            if min_vgap < 5.2:
                fs = min(fs, max(3.7, (min_vgap + 1.2) * 0.78))
                local_y_off = -0.3 if min_vgap < 3.5 else 0.2
            tw = font.text_length(py, fontsize=fs)
            max_w = max(slot_w * 0.96, 6.0)
            if tw > max_w:
                fs = max(3.8, fs * (max_w / tw))
                tw = font.text_length(py, fontsize=fs)
            tx = cx - 0.5 * tw
            ty = y0 - local_y_off
            page.insert_text(
                (tx, ty),
                py,
                fontname="pyfont",
                fontsize=fs,
                color=PINYIN_COLOR,
            )
            placed += 1
    return placed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--extra-outs", nargs="*", default=[])
    parser.add_argument("--pages", default="", help="Comma-separated 1-based page numbers for subset testing")
    parser.add_argument("--dpi", type=int, default=150)
    parser.add_argument("--fontsize", type=float, default=5.6)
    parser.add_argument("--y-offset", type=float, default=0.8)
    parser.add_argument("--preview-dir", default="")
    args = parser.parse_args()

    t0 = time.time()
    ocr = RapidOCR()
    font = pymupdf.Font(fontfile=FONT_PATH)
    src_doc = pymupdf.open(args.src)

    if args.pages:
        page_nums = [int(p.strip()) for p in args.pages.split(",") if p.strip()]
        out_doc = pymupdf.open()
        for pno in page_nums:
            out_doc.insert_pdf(src_doc, from_page=pno - 1, to_page=pno - 1)
        src_doc.close()
        target_indices = list(range(out_doc.page_count))
        real_nums = page_nums
    else:
        out_doc = src_doc
        target_indices = list(range(out_doc.page_count))
        real_nums = [i + 1 for i in target_indices]

    total_chars = 0
    for idx, real_p in zip(target_indices, real_nums):
        page = out_doc[idx]
        page.insert_font(fontname="pyfont", fontfile=FONT_PATH)
        if real_p == 1:
            continue  # Skip front cover
        cnt = annotate_page(page, ocr, font, args.dpi, args.fontsize, args.y_offset)
        total_chars += cnt
        if (idx + 1) % 20 == 0 or args.pages:
            print(f"[{idx+1}/{len(target_indices)}] real_p={real_p}: annotated {cnt} chars ({time.time()-t0:.1f}s)")

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    out_doc.save(args.out, deflate=True, garbage=3)

    if args.preview_dir:
        os.makedirs(args.preview_dir, exist_ok=True)
        for idx, real_p in zip(target_indices, real_nums):
            pix = out_doc[idx].get_pixmap(dpi=150)
            pix.save(os.path.join(args.preview_dir, f"test_p{real_p:03d}.png"))

    out_doc.close()

    sz = os.path.getsize(args.out)
    print(f"DONE: {args.out} ({sz} bytes, total_chars={total_chars}, elapsed={time.time()-t0:.1f}s)")
    for extra in args.extra_outs:
        os.makedirs(os.path.dirname(extra), exist_ok=True)
        shutil.copy2(args.out, extra)
        print(f"COPIED: {extra} ({os.path.getsize(extra)} bytes)")


if __name__ == "__main__":
    main()
