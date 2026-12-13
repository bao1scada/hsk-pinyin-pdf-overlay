# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 5 (Pages 57 to 68 / Textbook 047 to 058)
with full typography Ruby Pinyin annotations and exact textbook layout.
"""
import os
import re
import subprocess
import pymupdf
import pypinyin

WORK_DIR = r"D:\hsk_pinyin\work"
OUT_DIR = r"D:\hsk_pinyin\out"
CROPS_DIR = r"D:\hsk_pinyin\work\crops"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(WORK_DIR, exist_ok=True)

# Custom tone and polyphone overrides
PINYIN_OVERRIDES = {
    "办好": [("办", "bàn"), ("好", "hǎo")],
    "在这": [("在", "zài"), ("这", "zhè")],
    "哪儿": [("哪", "nǎ"), ("儿", "r")],
    "不客气": [("不", "bú"), ("客", "kè"), ("气", "qi")],
    "谢谢": [("谢", "xiè"), ("谢", "xie")],
    "什么": [("什", "shén"), ("么", "me")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "角色": [("角", "jué"), ("色", "sè")],
    "扮演": [("扮", "bàn"), ("演", "yǎn")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "给": [("给", "gěi")],
    "随着": [("随", "suí"), ("着", "zhe")],
    "看着": [("看", "kàn"), ("着", "zhe")],
    "长": [("长", "cháng")],
    "长大": [("长", "zhǎng"), ("大", "dà")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "一点儿": [("一", "yì"), ("点", "diǎnr")],
    "晚点儿": [("晚", "wǎn"), ("点", "diǎnr")],
    "有点儿": [("有", "yǒu"), ("点", "diǎnr")],
    "不怕辣": [("不", "bú"), ("怕", "pà"), ("辣", "là")],
    "怕不辣": [("怕", "pà"), ("不", "bù"), ("辣", "là")],
    "辣子鸡": [("辣", "là"), ("子", "zi"), ("鸡", "jī")],
    "水煮鱼": [("水", "shuǐ"), ("煮", "zhǔ"), ("鱼", "yú")],
    "松鼠鳜鱼": [("松", "sōng"), ("鼠", "shǔ"), ("鳜", "guì"), ("鱼", "yú")],
    "红烧羊肉": [("红", "hóng"), ("烧", "shāo"), ("羊", "yáng"), ("肉", "ròu")],
    "酸汤米线": [("酸", "suān"), ("汤", "tāng"), ("米", "mǐ"), ("线", "xiàn")],
    "贵州": [("贵", "guì"), ("州", "zhōu")],
    "至少": [("至", "zhì"), ("少", "shǎo")],
    "中餐": [("中", "zhōng"), ("餐", "cān")],
    "专门": [("专", "zhuān"), ("门", "mén")],
    "辣椒": [("辣", "là"), ("椒", "jiāo")],
    "肚子": [("肚", "dù"), ("子", "zi")],
    "不够": [("不", "bù"), ("够", "gòu")],
    "各个": [("各", "gè"), ("个", "ge")],
    "各付各的": [("各", "gè"), ("付", "fù"), ("各", "gè"), ("的", "de")],
    "各忙各的": [("各", "gè"), ("忙", "máng"), ("各", "gè"), ("的", "de")],
    "各看各的": [("各", "gè"), ("看", "kàn"), ("各", "gè"), ("的", "de")],
    "聚餐": [("聚", "jù"), ("餐", "cān")],
    "安排": [("安", "ān"), ("排", "pái")],
    "尊重": [("尊", "zūn"), ("重", "zhòng")],
    "重视": [("重", "zhòng"), ("视", "shì")],
    "面对": [("面", "miàn"), ("对", "duì")],
    "主人": [("主", "zhǔ"), ("人", "rén")],
    "座位": [("座", "zuò"), ("位", "wèi")],
    "按照": [("按", "àn"), ("照", "zhào")],
    "普通": [("普", "pǔ"), ("通", "tōng")],
    "随意": [("随", "suí"), ("意", "yì")],
    "年龄": [("年", "nián"), ("龄", "líng")],
    "午餐": [("午", "wǔ"), ("餐", "cān")],
    "相同": [("相", "xiāng"), ("同", "tóng")],
    "顺序": [("顺", "shùn"), ("序", "xù")],
    "达到": [("达", "dá"), ("到", "dào")],
    "习惯": [("习", "xí"), ("惯", "guàn")],
}

def to_ruby(text):
    tokens = re.findall(r'[\u4e00-\u9fff]+|[^\u4e00-\u9fff]+', text)
    html_parts = []
    
    for token in tokens:
        if re.match(r'[\u4e00-\u9fff]+', token):
            pairs = []
            i = 0
            while i < len(token):
                matched = False
                for length in (5, 4, 3, 2):
                    sub = token[i:i+length]
                    if sub in PINYIN_OVERRIDES:
                        pairs.extend(PINYIN_OVERRIDES[sub])
                        i += length
                        matched = True
                        break
                if not matched:
                    ch = token[i]
                    if ch in PINYIN_OVERRIDES:
                        pairs.extend(PINYIN_OVERRIDES[ch])
                    else:
                        py = pypinyin.pinyin(ch, style=pypinyin.Style.TONE)[0][0]
                        pairs.append((ch, py))
                    i += 1
            
            for ch, py in pairs:
                html_parts.append(f'<ruby>{ch}<rt>{py}</rt></ruby>')
        else:
            escaped = (token.replace("&", "&amp;")
                            .replace("<", "&lt;")
                            .replace(">", "&gt;"))
            html_parts.append(f'<span class="plain">{escaped}</span>')
            
    return "".join(html_parts)

def fmt_options(opts):
    items = []
    for letter, word in opts:
        items.append(f'<span class="opt-item"><span class="opt-letter">{letter}</span> {to_ruby(word)}</span>')
    return "".join(items)

def fmt_vocab_table(items, cols=1):
    if cols == 1:
        rows = ""
        for num, han, py, pos, eng in items:
            rows += f"""
            <tr>
                <td class="v-num">{num}</td>
                <td class="v-han">{han}</td>
                <td class="v-py">{py}</td>
                <td class="v-pos">{pos}</td>
                <td class="v-eng">{eng}</td>
            </tr>"""
        return f'<table class="vocab-table">{rows}</table>'
    else:
        mid = (len(items) + 1) // 2
        col1 = items[:mid]
        col2 = items[mid:]
        rows = ""
        for i in range(max(len(col1), len(col2))):
            rows += "<tr>"
            if i < len(col1):
                num, han, py, pos, eng = col1[i]
                rows += f'<td class="v-num">{num}</td><td class="v-han">{han}</td><td class="v-py">{py}</td><td class="v-pos">{pos}</td><td class="v-eng">{eng}</td>'
            else:
                rows += '<td colspan="5"></td>'
            rows += '<td class="v-divider"></td>'
            if i < len(col2):
                num, han, py, pos, eng = col2[i]
                rows += f'<td class="v-num">{num}</td><td class="v-han">{han}</td><td class="v-py">{py}</td><td class="v-pos">{pos}</td><td class="v-eng">{eng}</td>'
            else:
                rows += '<td colspan="5"></td>'
            rows += "</tr>"
        return f'<table class="vocab-table vocab-table-2col">{rows}</table>'

# Asset paths
p57_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p57_photos.png")).replace("\\", "/")
p58_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p58_photo.png")).replace("\\", "/")
p60_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p60_photo.png")).replace("\\", "/")
p62_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p62_photo.png")).replace("\\", "/")
p64_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p64_photo.png")).replace("\\", "/")
p66_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p66_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p58 = [
    ("①", "至少", "zhìshǎo", "adv.", "at (the) least"),
    ("②", "中餐", "zhōngcān", "n.", "Chinese food; meal"),
    ("③", "专门", "zhuānmén", "adv./adj.", "specialized; on purpose"),
    ("④", "煮", "zhǔ", "v.", "boil; cook"),
    ("⑤", "油", "yóu", "n.", "oil; fat"),
    ("⑥", "道", "dào", "m.", "for courses in meal"),
    ("⑦", "熟", "shú/shóu", "adj.", "cooked; ripe; familiar"),
    ("⑧", "倒", "dào", "v.", "pour; tip"),
    ("⑨", "辣椒", "làjiāo", "n.", "chili pepper"),
    ("⑩", "辣", "là", "adj.", "spicy; hot"),
]

v_p60 = [
    ("⑪", "敢", "gǎn", "v.", "dare; have courage"),
    ("⑫", "肚子", "dùzi", "n.", "belly; abdomen"),
    ("⑬", "相同", "xiāngtóng", "adj.", "same; identical"),
    ("⑭", "顺序", "shùnxù", "n.", "sequence; order"),
    ("⑮", "够", "gòu", "adv./v.", "enough; reach"),
    ("⑯", "不够", "búgòu", "adv./v.", "not enough"),
    ("⑰", "达到", "dádào", "v.", "reach; achieve"),
]

v_p62 = [
    ("⑱", "聚", "jù", "v.", "gather; assemble"),
    ("⑲", "午餐", "wǔcān", "n.", "lunch"),
    ("⑳", "咸", "xián", "adj.", "salty"),
    ("㉑", "凉", "liáng", "adj.", "cold; cool"),
    ("㉒", "酸", "suān", "adj.", "sour; tart"),
    ("㉓", "汤", "tāng", "n.", "soup; broth"),
    ("㉔", "各", "gè", "adv./pron.", "each; respective"),
    ("㉕", "付", "fù", "v.", "pay"),
    ("㉖", "聚餐", "jùcān", "v.", "dine together"),
]

v_p64 = [
    ("㉗", "随意", "suíyì", "adj.", "as one pleases"),
    ("㉘", "正式", "zhèngshì", "adj.", "formal; official"),
    ("㉙", "普通", "pǔtōng", "adj.", "ordinary; common"),
    ("㉚", "重视", "zhòngshì", "v.", "attach importance to"),
    ("㉛", "座位", "zuòwèi", "n.", "seat"),
    ("㉜", "安排", "ānpái", "v.", "arrange; plan"),
    ("㉝", "按照", "ànzhào", "prep.", "according to"),
    ("㉞", "年龄", "niánlíng", "n.", "age"),
    ("㉟", "面对", "miànduì", "v.", "face; confront"),
    ("㊱", "主人", "zhǔrén", "n.", "host; master"),
    ("㊲", "等", "děng", "prep.", "till; wait until"),
    ("㊳", "尊重", "zūnzhòng", "v.", "respect; value"),
]

# Shared CSS styles
css_shared = """
  @page {
    size: 210mm 297mm;
    margin: 10mm 15mm 8mm 15mm;
  }
  * { box-sizing: border-box; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
    color: #1a202c;
    margin: 0; padding: 0;
    font-size: 13.2px; line-height: 1.5;
    background: #ffffff;
  }
  .page-sheet {
    page-break-after: always;
    height: 279mm;
    position: relative;
    overflow: hidden;
  }
  .page-sheet:last-child {
    page-break-after: avoid;
  }

  ruby {
    ruby-align: center;
    ruby-position: over;
    font-size: 14px;
    line-height: 2.22;
    margin: 0 0.5px;
  }
  rt {
    font-size: 9.3px;
    font-weight: 500;
    color: #4a5568;
    line-height: 1;
    user-select: none;
    letter-spacing: -0.2px;
  }

  .header-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-left: 3.5px solid #2e7d32;
    padding-left: 8px;
    margin-bottom: 10px;
  }
  .header-bar-alt {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 8px;
    margin-bottom: 10px;
    font-size: 11.5px;
    color: #718096;
    font-weight: bold;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 4px;
  }
  .hb-title { font-weight: bold; font-size: 12.5px; color: #2d3748; }
  .hb-pinyin { font-size: 11px; color: #718096; }

  .page-footer {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 11.5px;
    font-weight: bold;
    color: #a0aec0;
    border-top: 1px solid #edf2f7;
    padding-top: 4px;
  }

  .lesson-banner {
    background: linear-gradient(135deg, #1b5e20, #2e7d32, #388e3c);
    color: white;
    padding: 16px 22px;
    border-radius: 8px;
    margin-bottom: 16px;
    box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
  }
  .lesson-banner rt {
    color: #e8f5e9 !important;
  }
  .lb-num {
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    opacity: 0.9;
    margin-bottom: 4px;
  }
  .lb-title-zh {
    font-size: 26px;
    font-weight: bold;
    letter-spacing: 1px;
    margin-bottom: 4px;
  }
  .lb-title-en {
    font-size: 14.5px;
    opacity: 0.95;
    font-weight: 300;
  }

  .obj-card {
    background: #f0fdf4;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 16px;
    border-left: 3.5px solid #22c55e;
  }
  .obj-title {
    font-weight: bold;
    font-size: 12.5px;
    color: #166534;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .obj-item {
    font-size: 11.8px;
    color: #374151;
    margin-bottom: 4px;
    line-height: 1.4;
  }

  .lesson-ribbon {
    display: flex;
    align-items: center;
    background: #2e7d32;
    color: white;
    padding: 4px 10px;
    border-radius: 4px;
    font-size: 13px;
    font-weight: bold;
    margin-bottom: 8px;
    margin-top: 10px;
    width: fit-content;
    gap: 8px;
  }
  .lesson-ribbon .en {
    font-size: 11px;
    font-weight: normal;
    opacity: 0.9;
  }

  .section-h2 {
    font-size: 13.5px;
    font-weight: bold;
    color: #1a202c;
    margin-top: 10px;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .sec-en {
    font-size: 11.2px;
    color: #718096;
    font-weight: normal;
  }

  .audio-icon {
    display: inline-block;
    color: #2e7d32;
    font-size: 12px;
    margin-left: 4px;
  }

  .opt-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
    margin: 4px 0 10px 0;
    padding-left: 14px;
  }
  .opt-item {
    display: inline-flex;
    align-items: center;
    gap: 4px;
  }
  .opt-letter {
    font-weight: bold;
    color: #2b6cb0;
  }

  .setting-box {
    background: #f7fafc;
    border-left: 3px solid #cbd5e0;
    padding: 6px 10px;
    font-size: 12px;
    color: #4a5568;
    margin-bottom: 10px;
    border-radius: 0 4px 4px 0;
  }
  .setting-box .en {
    font-size: 11px;
    color: #718096;
    margin-top: 2px;
  }

  .dialogue-box {
    margin-bottom: 12px;
  }
  .dia-row {
    display: flex;
    margin-bottom: 5px;
    align-items: baseline;
    line-height: 2.1;
  }
  .dia-spk {
    font-weight: bold;
    color: #2e7d32;
    min-width: 65px;
    flex-shrink: 0;
    font-size: 13px;
  }
  .dia-txt {
    flex-grow: 1;
    color: #1a202c;
  }

  .article-p {
    text-indent: 2em;
    margin-bottom: 8px;
    line-height: 2.25;
    text-align: justify;
  }

  .vocab-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.5px;
    margin-top: 4px;
  }
  .vocab-table td {
    padding: 2.5px 4px;
    vertical-align: middle;
  }
  .v-num { width: 18px; color: #718096; font-size: 11px; }
  .v-han { font-weight: bold; font-size: 12.8px; color: #1a202c; }
  .v-py { color: #2e7d32; font-weight: 500; font-size: 11.8px; }
  .v-pos { color: #805ad5; font-style: italic; font-size: 10.5px; }
  .v-eng { color: #4a5568; font-size: 11.2px; }
  .v-divider { width: 14px; border-left: 1px dashed #e2e8f0; }

  .qa-item {
    margin-bottom: 6px;
    line-height: 2.1;
    padding-left: 10px;
  }

  .grammar-card {
    background: #f7fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 12px;
  }
  .g-badge {
    display: inline-block;
    background: #dd6b20;
    color: white;
    font-size: 10px;
    font-weight: bold;
    padding: 1px 6px;
    border-radius: 3px;
    margin-right: 6px;
    text-transform: uppercase;
  }
  .g-title {
    font-weight: bold;
    color: #2d3748;
    font-size: 13.5px;
    margin-bottom: 4px;
  }
  .g-explain {
    font-size: 11.8px;
    color: #4a5568;
    line-height: 1.5;
    margin-bottom: 8px;
    padding: 4px 8px;
    background: white;
    border-radius: 4px;
    border-left: 3px solid #dd6b20;
  }
  .g-ex-list {
    margin-bottom: 8px;
    padding-left: 4px;
  }
  .g-ex-item {
    margin-bottom: 4px;
    line-height: 2.1;
    font-size: 12.5px;
  }

  .practice-box {
    margin-top: 6px;
    padding: 8px 10px;
    background: white;
    border: 1px dashed #cbd5e0;
    border-radius: 4px;
  }
  .p-title {
    font-size: 11.8px;
    font-weight: bold;
    color: #2d3748;
    margin-bottom: 4px;
  }
  .p-item {
    margin-bottom: 5px;
    line-height: 2.1;
    font-size: 12.2px;
  }
  .p-blank {
    display: inline-block;
    min-width: 140px;
    border-bottom: 1px solid #4a5568;
    margin: 0 4px;
  }

  .summary-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11px;
    margin-top: 8px;
  }
  .summary-table th, .summary-table td {
    border: 1px solid #cbd5e0;
    padding: 6px 8px;
    text-align: left;
    vertical-align: middle;
  }
  .summary-table th {
    background: #edf2f7;
    color: #2d3748;
    text-align: center;
    font-weight: bold;
  }
  .sum-col-check {
    width: 65px;
    text-align: center !important;
  }
  .sum-cell-box {
    display: inline-block;
    width: 13px;
    height: 13px;
    border: 1px solid #a0aec0;
    border-radius: 2px;
  }
"""

def build_page_57():
    # Textbook 047
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">Lesson 5</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 047</div>
        </div>

        <div class="lesson-banner">
            <div class="lb-num">LESSON 5</div>
            <div class="lb-title-zh">{to_ruby("第五课 “不怕辣”和“怕不辣”")}</div>
            <div class="lb-title-en">Lesson 5 "Not afraid of spicy" vs. "Afraid of not spicy"</div>
        </div>

        <div class="obj-card">
            <div class="obj-title">🎯 学习目标 OBJECTIVES</div>
            <div class="obj-item">• 能够听懂并交流饮食习惯和聚餐的话题。(Be able to understand and discuss topics related to eating habits and social dining.)</div>
            <div class="obj-item">• 能够口头或书面表达个人的饮食偏好和用餐体验。(Be able to express personal dietary preferences and dining experiences orally or in writing.)</div>
            <div class="obj-item">• 了解中国人的饮食习惯和正式宴请中的座次礼仪。(Understand Chinese eating habits and seating etiquette at formal banquets.)</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">热身</span>
            <span class="en">Warm-up</span>
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px;">
            给下面的菜品选择对应的菜名和味道。Match the dishes below with their corresponding names and flavors.
        </div>

        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 6px; font-size: 12.5px; text-align: center;">
            <div><span class="opt-letter">A</span> {to_ruby("辣子鸡")}</div>
            <div><span class="opt-letter">B</span> {to_ruby("红烧羊肉")}</div>
            <div><span class="opt-letter">C</span> {to_ruby("松鼠鳜鱼")}</div>
            <div><span class="opt-letter">D</span> {to_ruby("酸汤米线")}</div>
        </div>

        <div style="display: flex; justify-content: center; gap: 20px; font-size: 12.5px; margin-bottom: 8px;">
            <span><span class="opt-letter">E</span> {to_ruby("酸")}</span>
            <span><span class="opt-letter">F</span> {to_ruby("甜")}</span>
            <span><span class="opt-letter">G</span> {to_ruby("咸")}</span>
            <span><span class="opt-letter">H</span> {to_ruby("辣")}</span>
        </div>

        <div style="text-align: center; margin: 4px 0 10px 0;">
            <img src="{p57_photos_p}" style="max-width: 98%; max-height: 165px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 6px;">
            两人一组，根据实际情况互相问答。Work in pairs and ask each other questions based on real-life situations.
        </div>

        <div class="qa-item">
            （1）{to_ruby("你吃过哪些中国菜？觉得怎么样？")}
        </div>
        <div class="qa-item">
            （2）{to_ruby("你喜欢什么味道的菜？")}
        </div>

        <div class="page-footer">047</div>
    </div>
    """

def build_page_58():
    # Textbook 048
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 6px;">
            <div class="lesson-ribbon">
                <span class="zh">课文一</span>
                <span class="en">Text 1</span>
            </div>
            <div style="font-size: 11.5px; color: #718096; padding-top: 10px;">
                <span class="audio-icon">🔊 5-1 · 5-2</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在刘明和王一雪家，夫妻两人请白家月和李文吃饭。")}</div>
            <div class="en">At Liu Ming and Wang Yixue's home, the couple were having Bai Jiayue and Li Wen over for a meal.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 5-1</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("白家月来中国多久了？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "不到两个月"), ("B", "两个月"), ("C", "两个多月"), ("D", "两年多")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("白家月觉得水煮鱼怎么样？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "不好吃"), ("B", "没做熟"), ("C", "不太辣"), ("D", "比较辣")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p58_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("刘明")}：</span>
                <span class="dia-txt">{to_ruby("家月，你来中国至少两个月了，习惯吃中餐了吗？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("习惯了，而且我很喜欢吃中国菜。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("你还没吃过水煮鱼吧？这是我专门为你做的。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("看起来不像水煮鱼，更像“油煮鱼”。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("这道菜是先用水把鱼煮熟，最后再倒上辣椒油，其实只有最上面那一层是油。你尝尝，对你来说辣不辣？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("辣是辣，但是非常好吃！")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("那你多吃点儿，不要客气。")}</span>
            </div>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 8px; font-size: 11px; color: #166534; margin-bottom: 4px;">
            💡 <b>小语助力:</b> “熟”字口语常读作“shóu”，如“菜熟了”；书面语和双音节常读作“shú”，如“熟悉”。
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 5-2</span>
            </div>
            {fmt_vocab_table(v_p58, cols=2)}
        </div>

        <div class="page-footer">048</div>
    </div>
    """

def build_page_59():
    # Textbook 049
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("“不怕辣”和“怕不辣”")}</span>
                <span class="hb-pinyin">· Lesson 5</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 049</div>
        </div>

        <div class="section-h2">
            <span>分角色朗读对话。</span>
            <span class="sec-en">Role-play the dialogue.</span>
        </div>

        <div class="section-h2" style="margin-top: 4px;">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("白家月习惯吃中餐了吗？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("水煮鱼是怎么做的？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("白家月……，她习惯……，而且……。王一雪让她尝尝……。白家月觉得这道菜看起来……，更……。王一雪告诉她，这道菜是先……，最后再……，其实只有……。白家月尝了以后，觉得……，不过……。王一雪让她……，不要……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 1</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 范围副词“至少”</div>
            <div class="g-explain">
                范围副词“至少”表示时间、数量、程度等不低于某个最低限度。<br>
                <span style="font-size: 11px; color: #718096;">
                    The adverb of scope "至少" indicates that the time, quantity, or degree is at (the) least a certain minimum.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("家月，你来中国至少两个月了，习惯吃中餐了吗？")}</div>
                <div class="g-ex-item">（2）{to_ruby("每年至少有两百名留学生来我校学习中文专业。")}</div>
                <div class="g-ex-item">（3）{to_ruby("我们虽然没有见过面，但至少在网上聊过很多次，也算比较熟悉了。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("这个房子是不是有点儿旧？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("旧是旧，不过")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
            </div>
        </div>

        <div class="page-footer">049</div>
    </div>
    """

def build_page_60():
    # Textbook 050
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div class="practice-box" style="margin-bottom: 10px;">
            <div class="p-item">
                （2）A：{to_ruby("老师，我刚入学，不知道应该选几门课。")}<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("研究生一年级的时候，")}<span class="p-blank" style="min-width: 140px;"></span>。
            </div>
            <div class="p-item">
                （3）A：{to_ruby("你现在怎么不坐公交车，每天骑电动车了？")}<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("骑电动车")}<span class="p-blank" style="min-width: 100px;"></span>，{to_ruby("我早上就不用太早出发了。")}
            </div>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 6px;">
            <div class="lesson-ribbon">
                <span class="zh">课文二</span>
                <span class="en">Text 2</span>
            </div>
            <div style="font-size: 11.5px; color: #718096; padding-top: 10px;">
                <span class="audio-icon">🔊 5-3 · 5-4</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在刘明和王一雪家，夫妻两人和白家月、李文边吃边聊。")}</div>
            <div class="en">At Liu Ming and Wang Yixue's home, the couple were chatting over the meal with Bai Jiayue and Li Wen.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 5-3</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("关于王一雪一家，可以知道什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "现在不吃辣"), ("B", "现在能吃辣"), ("C", "以前敢吃辣"), ("D", "以前爱吃辣")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("白家月现在的口味是什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "不吃辣"), ("B", "爱吃辣"), ("C", "不怕辣"), ("D", "怕不辣")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p60_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("我听李文说，你现在也爱吃辣了？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("是的，来中国以后，我越来越喜欢吃辣了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("我们以前不太敢吃辣，吃完可能会肚子不舒服，不过现在也慢慢适应了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("刘明")}：</span>
                <span class="dia-txt">{to_ruby("对，我们现在都不怕辣了。家月，你是“不怕辣”还是“怕不辣”？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("中文真有意思，相同的字，顺序一换，意思就变了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("你的中文水平够高的，这都听懂了！你说得对，“不怕辣”是说不怕吃辣的菜，“怕不辣”是担心菜还不够辣呢。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("我还达不到“怕不辣”的水平，甚至也不能算“不怕辣”，只是喜欢吃辣。")}</span>
            </div>
        </div>

        <div class="page-footer">050</div>
    </div>
    """

def build_page_61():
    # Textbook 051
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("“不怕辣”和“怕不辣”")}</span>
                <span class="hb-pinyin">· Lesson 5</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 051</div>
        </div>

        <div style="border-bottom: 1px dashed #cbd5e0; padding-bottom: 6px; margin-bottom: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 5-4</span>
            </div>
            {fmt_vocab_table(v_p60, cols=2)}
        </div>

        <div class="section-h2">
            <span>分角色朗读对话。</span>
            <span class="sec-en">Role-play the dialogue.</span>
        </div>

        <div class="section-h2" style="margin-top: 4px;">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("王一雪一家以前敢不敢吃辣？为什么？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("“不怕辣”“怕不辣”都是什么意思？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 2</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 副词/动词“够”</div>
            <div class="g-explain">
                “够”有两种词性：（1）副词，表示程度高，常用在固定格式“够……的”中；（2）动词，表示数量上满足需要或者达到某个标准或程度。<br>
                <span style="font-size: 11px; color: #718096;">
                    "够" can be: (1) an adverb indicating a high degree in the pattern "够……的"; (2) a verb meaning to be enough or reach a certain standard.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("你的中文水平够高的，这都听懂了！")}</div>
                <div class="g-ex-item">（2）{to_ruby("明天请家月和李文来家里吃饭，四个菜够不够？")}</div>
                <div class="g-ex-item">（3）{to_ruby("我尝了一下，还不够甜，再加一点儿糖吧。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("这个箱子")}<span class="p-blank" style="min-width: 100px;"></span>{to_ruby("，放不下这么多东西。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那我再看看有没有别的箱子。")}
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("你家房子")}<span class="p-blank" style="min-width: 80px;"></span>{to_ruby("，不仅有上下两层，还有一个小花园。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我买房的时候就想着要能住下一家五口人。")}
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("完成这个工作需要三天，现在只有两天，时间")}<span class="p-blank" style="min-width: 100px;"></span>。<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那我再去跟经理说一下。")}
                </div>
            </div>
        </div>

        <div class="page-footer">051</div>
    </div>
    """

def build_page_62():
    # Textbook 052
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 6px;">
            <div class="lesson-ribbon">
                <span class="zh">课文三</span>
                <span class="en">Text 3</span>
            </div>
            <div style="font-size: 11.5px; color: #718096; padding-top: 10px;">
                <span class="audio-icon">🔊 5-5 · 5-6</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在餐厅里，白家月、陈天中、李文和安妮聚餐。")}</div>
            <div class="en">At the restaurant, Bai Jiayue, Chen Tianzhong, Li Wen, and Annie had lunch together.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 5-5</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("陈天中点了什么菜？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "辣子鸡"), ("B", "松鼠鱼"), ("C", "红烧羊肉"), ("D", "酸汤米线")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("李文喜欢吃什么口味的菜？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "辣的"), ("B", "甜的"), ("C", "咸的"), ("D", "酸的")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p62_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="article-p">
            {to_ruby("周末，白家月、陈天中、李文和安妮聚在一起吃午餐。白家月想吃辣的，要了辣子鸡；陈天中爱吃甜的，想尝尝松鼠鳜鱼；李文更喜欢吃咸的，选了红烧羊肉和一道凉菜；安妮听说贵州酸汤很有名，点了酸汤米线。他们边吃边聊，非常愉快。")}
        </div>
        <div class="article-p">
            {to_ruby("结账时，李文想请客，但大家觉得还是各付各的更合适。于是，李文付完钱后，大家把钱转给了他，还笑着说下次再一起聚餐。")}
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 8px; font-size: 11px; color: #166534; margin: 4px 0 6px 0;">
            💡 <b>小语助力:</b> “转”在这里指用手机转账 (transferring money via phone)。
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 5-6</span>
            </div>
            {fmt_vocab_table(v_p62, cols=2)}
        </div>

        <div class="page-footer">052</div>
    </div>
    """

def build_page_63():
    # Textbook 053
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("“不怕辣”和“怕不辣”")}</span>
                <span class="hb-pinyin">· Lesson 5</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 053</div>
        </div>

        <div style="background: #f7fafc; border: 1px solid #edf2f7; border-radius: 4px; padding: 6px 12px; margin-bottom: 8px;">
            <div style="font-size: 11.5px; font-weight: bold; color: #4a5568; margin-bottom: 2px;">专有名词 Proper Nouns</div>
            <div style="display: flex; gap: 14px; font-size: 12px; flex-wrap: wrap;">
                <span>{to_ruby("辣子鸡")} <i style="color: #718096;">Làzǐjī</i></span>
                <span>{to_ruby("松鼠鳜鱼")} <i style="color: #718096;">Sōngshǔ Guìyú</i></span>
                <span>{to_ruby("红烧羊肉")} <i style="color: #718096;">Hóngshāo Yángròu</i></span>
                <span>{to_ruby("贵州")} <i style="color: #718096;">Guìzhōu</i></span>
                <span>{to_ruby("酸汤米线")} <i style="color: #718096;">Suāntāng Mǐxiàn</i></span>
            </div>
        </div>

        <div class="section-h2">
            <span>大声朗读课文。</span>
            <span class="sec-en">Read the text aloud.</span>
        </div>

        <div class="section-h2" style="margin-top: 4px;">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("白家月点了什么菜？为什么？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("他们是怎么结账的？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("周末，白家月、陈天中、李文和安妮……吃午餐。白家月……，要了辣子鸡；陈天中……，想尝尝松鼠鳜鱼；李文更喜欢……，选了红烧羊肉和……；安妮听说贵州酸汤……，点了酸汤米线。他们……，非常愉快。结账时，李文……，但大家觉得还是……更合适。于是，李文……，大家……，还笑着说……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 3</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 固定格式“各X各的”</div>
            <div class="g-explain">
                固定格式“各X各的”表示每个人独立进行同一类动作，互不影响。<br>
                <span style="font-size: 11px; color: #718096;">
                    The pattern "各X各的" indicates that each person independently carries out the same action without interfering with each other.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("大家觉得还是各付各的更合适。")}</div>
                <div class="g-ex-item">（2）{to_ruby("到了办公室，大家就开始各忙各的了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("在图书馆里，大家都很安静，各看各的书。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("他们想买的东西不一样，到了商场以后就")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）{to_ruby("他们虽然住在一起，但是口味不同，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）{to_ruby("老师说完作业怎么做以后，大家就")}<span class="p-blank" style="min-width: 120px;"></span>{to_ruby("，不再说话了。")}
                </div>
            </div>
        </div>

        <div class="page-footer">053</div>
    </div>
    """

def build_page_64():
    # Textbook 054
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 6px;">
            <div class="lesson-ribbon">
                <span class="zh">课文四</span>
                <span class="en">Text 4</span>
            </div>
            <div style="font-size: 11.5px; color: #718096; padding-top: 10px;">
                <span class="audio-icon">🔊 5-7 · 5-8</span>
            </div>
        </div>

        <div class="setting-box">
            <div style="font-weight: bold; color: #2e7d32;">{to_ruby("中国餐桌上的座位安排")}</div>
            <div class="en">Seating Arrangement at the Chinese Dining Table</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    快速阅读短文，选择正确答案。Read the passage quickly and choose the correct answer. <span class="audio-icon">🔊 5-7</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("一般来说，什么人会坐面对门口的座位？")} ( &nbsp; )
                </div>
                <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                    {fmt_options([("A", "主人"), ("B", "主人的家人"), ("C", "年龄小的客人"), ("D", "年龄大的客人")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("一般来说，正式聚餐时，谁先坐下？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "主人"), ("B", "老人"), ("C", "小孩子"), ("D", "年轻人")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p64_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="article-p">
            {to_ruby("今天吃饭的时候，大家坐得比较随意。李文告诉白家月，在中国，正式聚餐和普通聚餐不同，正式聚餐时人们比较重视座位的安排，比如可以按照年龄大小来安排，年龄比较大的客人往往会坐在中间或者面对门口的座位。大家坐下时，主人会请客人先坐。如果聚餐时有老人，年轻人要等老人坐下后再坐。")}
        </div>
        <div class="article-p">
            {to_ruby("白家月听后觉得很有意思，她认为这么做是照顾客人、尊重老人的表现。")}
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 5-8</span>
            </div>
            {fmt_vocab_table(v_p64, cols=2)}
        </div>

        <div class="page-footer">054</div>
    </div>
    """

def build_page_65():
    # Textbook 055
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("“不怕辣”和“怕不辣”")}</span>
                <span class="hb-pinyin">· Lesson 5</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 055</div>
        </div>

        <div class="section-h2">
            <span>大声朗读课文。</span>
            <span class="sec-en">Read the text aloud.</span>
        </div>

        <div class="section-h2" style="margin-top: 4px;">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("正式聚餐时，可以怎么安排座位？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("白家月怎么看这种座位安排方式？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 4</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 介词“等”</div>
            <div class="g-explain">
                本课中“等”是介词，表示“等到”，用于引出时间、条件。<br>
                <span style="font-size: 11px; color: #718096;">
                    In this lesson, "等" is used as a preposition meaning "till" or "when", introducing a time or condition.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("如果聚餐时有老人，年轻人要等老人坐下后再坐。")}</div>
                <div class="g-ex-item">（2）{to_ruby("等我写完作业，再跟你出去玩。")}</div>
                <div class="g-ex-item">（3）{to_ruby("等我们到火车站的时候，火车已经开走了。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("别着急，")}<span class="p-blank" style="min-width: 140px;"></span>{to_ruby("就去找你。")}
                </div>
                <div class="p-item">
                    （2）<span class="p-blank" style="min-width: 140px;"></span>，{to_ruby("你就能先花钱再还钱了。")}
                </div>
                <div class="p-item">
                    （3）<span class="p-blank" style="min-width: 140px;"></span>，{to_ruby("走路十分钟就到公司了。")}
                </div>
            </div>
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">综合练习</span>
            <span class="en">Comprehensive Exercises</span>
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
            选词填空。Choose the proper words to fill in the blanks.
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 6px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("熟")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("敢")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("油")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("专门")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("肚子")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            （1）{to_ruby("家里没")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("了，你去超市买一瓶吧。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （2）{to_ruby("这道菜看起来太辣了，我不")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("吃。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （3）{to_ruby("我")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("有点儿不舒服，想休息一下。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （4）{to_ruby("已经煮了十多分钟了，饺子")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("了吧？")}
        </div>
        <div class="qa-item" style="margin-bottom: 5px;">
            （5）{to_ruby("这是我")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("为你准备的礼物，希望你喜欢。")}
        </div>

        <div class="page-footer">055</div>
    </div>
    """

def build_page_66():
    # Textbook 056
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; gap: 14px; margin-top: 4px; margin-bottom: 4px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("凉")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("咸")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("付")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("重视")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("座位")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （6）A：{to_ruby("请问，这个")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("有人吗？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没有人，您坐吧。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （7）A：{to_ruby("你尝尝，这道菜是不是做得太")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("了？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("嗯，是的，我跟服务员说一下。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （8）A：{to_ruby("你们怎么还不吃？一会儿菜都")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("了。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我们在等你呢，一起吃更热闹。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （9）A：{to_ruby("我发现早上出来跑步的人变多了。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，因为人们越来越")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("身体健康了。")}
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            （10）A：{to_ruby("这是我去超市帮你带的东西。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("谢谢！多少钱？我把钱")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("给你。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            选择合适的内容完成短文。Choose the appropriate options to complete the passage.
        </div>

        <div style="display: flex; gap: 8px; margin-bottom: 6px; background: #f7fafc; padding: 4px 8px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 11px; justify-content: space-around;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("不够再加")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("刘明和两个孩子也各点了一道菜")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("大家聚在一起")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("感谢他们这段时间对自己的照顾")}</span>
        </div>

        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.2; margin-bottom: 8px;">
            {to_ruby("周末，白家月请大家一起吃饭，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("点菜时，白家月让大家想吃什么就点什么，并说自己很喜欢这家饭店的菜，味道特别好。王一雪建议每个人先点一个自己喜欢的菜，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("王一雪要了一个汤，李文选了一道凉菜，")}<span class="p-blank" style="min-width: 80px;"></span>，{to_ruby("白家月最后点了一道肉菜。")}<span class="p-blank" style="min-width: 80px;"></span>，{to_ruby("边吃边聊，非常开心。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            看图，用词语造句。Look at the pictures and write sentences using the given words.
        </div>

        <div style="display: flex; justify-content: space-around; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #2e7d32;">
            <div>（1）{to_ruby("午餐")}</div>
            <div>（2）{to_ruby("辣")}</div>
            <div>（3）{to_ruby("汤")}</div>
        </div>

        <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p66_photos_p}" style="max-width: 95%; max-height: 85px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            (1) <span class="p-blank" style="width: 88%;"></span>
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            (2) <span class="p-blank" style="width: 88%;"></span>
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            (3) <span class="p-blank" style="width: 88%;"></span>
        </div>

        <div class="page-footer">056</div>
    </div>
    """

def build_page_67():
    # Textbook 057
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("“不怕辣”和“怕不辣”")}</span>
                <span class="hb-pinyin">· Lesson 5</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 057</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">任务活动</span>
            <span class="en">Task-Based Activities</span>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #166534; font-size: 12.5px; margin-bottom: 4px;">
                角色扮演 Role-Play
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #1e293b; margin-bottom: 4px;">
                {to_ruby("你邀请中国朋友来家里做客，边吃边聊各自国家的饮食文化，包括饭菜的种类和口味、用餐感受、餐桌礼仪等等。")}
            </div>
            <div style="font-size: 10.8px; color: #64748b; line-height: 1.4;">
                You invite Chinese friends to your home as guests. While chatting over dinner, you discuss the food cultures of your respective countries, including the types and flavors of dishes, dining experiences, table manners, and so on.
            </div>
        </div>

        <div style="background: #fffaf0; border: 1px solid #feebc8; border-radius: 6px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #c05621; font-size: 12.5px; margin-bottom: 4px;">
                写作 Writing
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #2d3748; margin-bottom: 4px;">
                {to_ruby("校园美食节就要到了。为了让大家更好地了解你们国家的饮食文化，请根据上面谈论的内容，写一篇短文进行介绍，不少于120字。")}
            </div>
            <div style="height: 75px; border: 1px dashed #cbd5e0; background: white; border-radius: 4px; padding: 6px; font-size: 11px; color: #a0aec0;">
                （请在此处写下你的短文…… Write your short passage here...）
            </div>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px 12px;">
            <div style="font-weight: bold; color: #2b6cb0; font-size: 12px; margin-bottom: 3px;">
                🎁 小语的彩蛋 Xiaoyu's Bonus Content <span style="font-size: 11px; color: #718096; font-weight: normal;">🔊 5-1</span>
            </div>
            <div style="font-weight: bold; color: #2d3748; font-size: 12.5px; margin-bottom: 2px;">
                {to_ruby("中国的地方美食")}
            </div>
            <div style="font-size: 11px; color: #718096;">Local Flavors of China</div>
        </div>

        <div class="page-footer">057</div>
    </div>
    """

def build_page_68():
    # Textbook 058
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">学习小结</span>
            <span class="en">Learning Summary</span>
        </div>

        <div style="font-size: 12px; color: #4a5568; line-height: 1.5; margin-bottom: 6px;">
            {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于饮食的话题，你能表达了吗？请想一想，填写下边的表格：")}<br>
            <span style="font-size: 10.8px; color: #718096;">
                How much did you learn in this lesson? How many words do you remember? Can you apply the language points from "Xiaoyu's Classroom"? Can you communicate effectively on the topic of food and dining? Please reflect on these questions and complete the table below:
            </span>
        </div>

        <table class="summary-table">
            <thead>
                <tr>
                    <th style="width: 58%; text-align: left; padding-left: 10px;">
                        内容 Content
                    </th>
                    <th class="sum-col-check">
                        没问题<br><span style="font-size: 9.5px; font-weight: normal;">No Problem</span>
                    </th>
                    <th class="sum-col-check">
                        还可以<br><span style="font-size: 9.5px; font-weight: normal;">It's OK</span>
                    </th>
                    <th class="sum-col-check">
                        需要努力<br><span style="font-size: 9.5px; font-weight: normal;">Need to Improve</span>
                    </th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能使用本课“油、熟、辣、咸、凉、酸、汤”等词语，谈论饮食话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to use key vocabulary from this lesson, such as “油”, “熟”, “辣”, “咸”, “凉”, “酸”, and “汤”, to discuss the topic of food and dining.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能理解并运用“至少”“够”“各X各的”“等”等语言点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to understand and apply language points such as “至少”, “够”, “各X各的”, and “等”.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能谈论饮食习惯和聚餐的话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to discuss topics related to eating habits and social dining.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能表达个人的饮食偏好和用餐体验。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to express personal dietary preferences and dining experiences.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
            </tbody>
        </table>

        <div style="display: flex; justify-content: flex-end; margin-top: 15px; margin-right: 15px;">
            <img src="{p21_xiaoyu_p}" style="height: 65px; opacity: 0.85;">
        </div>

        <div class="page-footer">058</div>
    </div>
    """

def main():
    pages = [
        build_page_57(),
        build_page_58(),
        build_page_59(),
        build_page_60(),
        build_page_61(),
        build_page_62(),
        build_page_63(),
        build_page_64(),
        build_page_65(),
        build_page_66(),
        build_page_67(),
        build_page_68(),
    ]

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 5 (Pages 047-058) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_05_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_05_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 5)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson5_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
