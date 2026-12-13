# -*- coding: utf-8 -*-
"""
Generate complete 11-page PDF for HSK 4A - Lesson 2 (Pages 22 to 32 / Textbook 012 to 022)
with full typography Ruby Pinyin annotations and exact textbook layout matching Lesson 1.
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

# Custom tone and polyphone overrides for textbook perfection
PINYIN_OVERRIDES = {
    "办好": [("办", "bàn"), ("好", "hǎo")],
    "试听": [("试", "shì"), ("听", "tīng")],
    "在这": [("在", "zài"), ("这", "zhè")],
    "哪儿": [("哪", "nǎ"), ("儿", "r")],
    "不客气": [("不", "bú"), ("客", "kè"), ("气", "qi")],
    "谢谢": [("谢", "xiè"), ("谢", "xie")],
    "什么时候": [("什", "shén"), ("么", "me"), ("时", "shí"), ("候", "hou")],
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
    "便宜": [("便", "pián"), ("宜", "yi")],
    "学医": [("学", "xué"), ("医", "yī")],
    "音乐": [("音", "yīn"), ("乐", "yuè")],
    "随着": [("随", "suí"), ("着", "zhe")],
    "看着": [("看", "kàn"), ("着", "zhe")],
    "长": [("长", "cháng")],
    "长大": [("长", "zhǎng"), ("大", "dà")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "一点儿": [("一", "yì"), ("点", "diǎnr")],
    "晚点儿": [("晚", "wǎn"), ("点", "diǎnr")],
    "有点儿": [("有", "yǒu"), ("点", "diǎnr")],
    "好好儿": [("好", "hǎo"), ("好", "hāo"), ("儿", "r")],
    "了解": [("了", "liǎo"), ("解", "jiě")],
    "不了解": [("不", "bù"), ("了", "liǎo"), ("解", "jiě")],
    "这门": [("这", "zhè"), ("门", "mén")],
    "收拾": [("收", "shōu"), ("拾", "shi")],
    "热闹": [("热", "rè"), ("闹", "nao")],
    "合适": [("合", "hé"), ("适", "shì")],
    "由于": [("由", "yóu"), ("于", "yú")],
    "因此": [("因", "yīn"), ("此", "cǐ")],
    "毛巾": [("毛", "máo"), ("巾", "jīn")],
    "厨房": [("厨", "chú"), ("房", "fáng")],
    "客厅": [("客", "kè"), ("厅", "tīng")],
    "房租": [("房", "fáng"), ("租", "zū")],
    "房东": [("房", "fáng"), ("东", "dōng")],
    "出租": [("出", "chū"), ("租", "zū")],
    "入住": [("入", "rù"), ("住", "zhù")],
    "毕业": [("毕", "bì"), ("业", "yè")],
    "种": [("种", "zhòng")],
    "周围": [("周", "zhōu"), ("围", "wéi")],
    "不过": [("不", "bù"), ("过", "guò")],
    "恐怕": [("恐", "kǒng"), ("怕", "pà")],
    "日记": [("日", "rì"), ("记", "jì")],
    "顺利": [("顺", "shùn"), ("利", "lì")],
    "基本上": [("基", "jī"), ("本", "běn"), ("上", "shang")],
    "整个": [("整", "zhěng"), ("个", "gè")],
    "建议": [("建", "jiàn"), ("议", "yì")],
    "查看": [("查", "chá"), ("看", "kàn")],
    "信息": [("信", "xìn"), ("息", "xī")],
    "查找": [("查", "chá"), ("找", "zhǎo")],
    "接着": [("接", "jiē"), ("着", "zhe")],
    "同时": [("同", "tóng"), ("时", "shí")],
    "位置": [("位", "wèi"), ("置", "zhi")],
    "价格": [("价", "jià"), ("格", "gé")],
    "理想": [("理", "lǐ"), ("想", "xiǎng")],
    "工资": [("工", "gōng"), ("资", "zī")],
    "安全感": [("安", "ān"), ("全", "quán"), ("感", "gǎn")],
}

def to_ruby(text):
    """Convert Chinese text into HTML <ruby> tags, preserving English, numbers, punctuation."""
    tokens = re.findall(r'[\u4e00-\u9fff]+|[^\u4e00-\u9fff]+', text)
    html_parts = []
    
    for token in tokens:
        if re.match(r'[\u4e00-\u9fff]+', token):
            pairs = []
            i = 0
            while i < len(token):
                matched = False
                for length in (4, 3, 2):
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
p22_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p22_photos.png")).replace("\\", "/")
p23_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p23_photo.png")).replace("\\", "/")
p25_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p25_photo.png")).replace("\\", "/")
p27_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p27_photo.png")).replace("\\", "/")
p29_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p29_photo.png")).replace("\\", "/")
p31_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p31_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p23 = [
    ("①", "房东", "fángdōng", "n.", "landlord / landlady"),
    ("②", "出租", "chūzū", "v.", "rent out; lease"),
    ("③", "房租", "fángzū", "n.", "rent"),
    ("④", "收拾", "shōushi", "v.", "put in order; tidy up"),
    ("⑤", "租", "zū", "v.", "rent; hire"),
    ("⑥", "嗯", "ǹg", "int.", "(expressing agreement)"),
    ("⑦", "亮", "liàng", "adj.", "bright; light"),
    ("⑧", "就是", "jiùshì", "adv.", "only; just"),
]

v_p25 = [
    ("⑨", "种", "zhòng", "v.", "plant; grow"),
    ("⑩", "周围", "zhōuwéi", "n.", "surroundings; around"),
    ("⑪", "不过", "bùguò", "conj.", "but; however"),
    ("⑫", "毕业", "bìyè", "v.", "graduate"),
    ("⑬", "恐怕", "kǒngpà", "adv.", "perhaps; I'm afraid"),
    ("⑭", "热闹", "rènao", "adj.", "lively; bustling"),
    ("⑮", "入住", "rùzhù", "v.", "move in; check in"),
]

v_p27 = [
    ("⑯", "日记", "rìjì", "n.", "diary"),
    ("⑰", "顺利", "shùnlì", "adj.", "smooth; successful"),
    ("⑱", "并", "bìng", "conj./adv.", "and; also"),
    ("⑲", "客厅", "kètīng", "n.", "living room"),
    ("⑳", "台", "tái", "m.", "for machines, TV, etc."),
    ("㉑", "厨房", "chúfáng", "n.", "kitchen"),
    ("㉒", "平常", "píngcháng", "n./adj.", "ordinary; usually"),
    ("㉓", "基本上", "jīběnshang", "adv.", "basically"),
    ("㉔", "整个", "zhěnggè", "adj.", "whole; entire"),
    ("㉕", "毛巾", "máojīn", "n.", "towel"),
]

v_p29 = [
    ("㉖", "建议", "jiànyì", "v./n.", "suggest; suggestion"),
    ("㉗", "查看", "chákàn", "v.", "look over; examine"),
    ("㉘", "信息", "xìnxī", "n.", "information; news"),
    ("㉙", "查找", "cházhǎo", "v.", "search for; look up"),
    ("㉚", "接着", "jiēzhe", "adv.", "next; then"),
    ("㉛", "同时", "tóngshí", "n./adv.", "at the same time"),
    ("㉜", "位置", "wèizhi", "n.", "location; position"),
    ("㉝", "价格", "jiàgé", "n.", "price"),
    ("㉞", "理想", "lǐxiǎng", "adj./n.", "ideal; dream"),
    ("㉟", "由于", "yóuyú", "conj./prep.", "owing to; due to"),
    ("㊱", "工资", "gōngzī", "n.", "wages; salary"),
    ("㊲", "感", "gǎn", "n./v.", "sense; feel"),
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
    min-width: 60px;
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
    padding: 5px 8px;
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

def build_page_22():
    # Textbook 012
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">Lesson 2</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 012</div>
        </div>

        <div class="lesson-banner">
            <div class="lb-num">LESSON 2</div>
            <div class="lb-title-zh">{to_ruby("第二课 租到了合适的房子")}</div>
            <div class="lb-title-en">Lesson 2 I rented a suitable apartment.</div>
        </div>

        <div class="obj-card">
            <div class="obj-title">🎯 学习目标 LEARNING OBJECTIVES</div>
            <div class="obj-item">• 能够听懂并交流关于租房的话题。(Be able to understand and discuss topics related to renting an apartment.)</div>
            <div class="obj-item">• 能够口头或书面表达租房意愿、要求等。(Be able to express rental intentions and requirements orally or in writing.)</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">热身</span>
            <span class="en">Warm-up</span>
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px;">
            看图片，选择对应的词语。Match the pictures with the corresponding words.
        </div>

        <div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-bottom: 10px; font-size: 13px; text-align: center;">
            <div><span class="opt-letter">A</span> {to_ruby("客厅")}</div>
            <div><span class="opt-letter">B</span> {to_ruby("种")}</div>
            <div><span class="opt-letter">C</span> {to_ruby("收拾")}</div>
            <div><span class="opt-letter">D</span> {to_ruby("毕业")}</div>
            <div><span class="opt-letter">E</span> {to_ruby("厨房")}</div>
            <div><span class="opt-letter">F</span> {to_ruby("价格")}</div>
        </div>

        <div style="text-align: center; margin: 8px 0 14px 0;">
            <img src="{p22_photos_p}" style="max-width: 98%; max-height: 175px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 6px;">
            想一想，说一说。Think and discuss.
        </div>

        <div class="qa-item">
            （1）{to_ruby("你觉得租房子好，还是买房子好？为什么？")}
            <div style="font-size: 11px; color: #718096; margin-left: 20px;">Do you think it's better to rent or buy a house? Why?</div>
        </div>
        <div class="qa-item">
            （2）{to_ruby("如果租房子，你喜欢租什么样的房子？")}
            <div style="font-size: 11px; color: #718096; margin-left: 20px;">If you rent an apartment, what kind of apartment do you like to rent?</div>
        </div>

        <div class="page-footer">012</div>
    </div>
    """

def build_page_23():
    # Textbook 013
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
                <span class="audio-icon">🔊 2-1 · 2-2 · 2-3</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("白家月想租房，李文陪白家月去看房。")}</div>
            <div class="en">Bai Jiayue wanted to rent an apartment, and Li Wen accompanied her to view the apartment.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 2-1</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("白家月在看的房子每个月房租是多少？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "1500元"), ("B", "2000元"), ("C", "2500元"), ("D", "3000元")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("白家月在看的房子离哪里近？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "学校"), ("B", "公司"), ("C", "地铁站"), ("D", "超市")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p23_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 6px; font-weight: 500;">
                朗读对话。Read the dialogue. <span class="audio-icon">🔊 2-2</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("家月，这个房子真不错，不仅大，而且很干净。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("房东")}：</span>
                <span class="dia-txt">{to_ruby("你们来以前，我已经把房间好好儿收拾了一下。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("谢谢房东！您这套房子这么好，房租也不贵，怎么一直没出租呢？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("房东")}：</span>
                <span class="dia-txt">{to_ruby("主要是因为我想把房子租给学生。学生一般比较安静，生活也规律。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("那您放心，我们一定把房子照顾好。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("房东")}：</span>
                <span class="dia-txt">{to_ruby("嗯，另外这个房间的窗户很大，采光很好，白天不用开灯就很亮。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("确实很亮！家具也都很齐全。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("房东")}：</span>
                <span class="dia-txt">{to_ruby("你们满意就是了，有什么需要随时给我打电话。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 2-3</span>
            </div>
            {fmt_vocab_table(v_p23, cols=2)}
        </div>

        <div class="page-footer">013</div>
    </div>
    """

def build_page_24():
    # Textbook 014
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("租到了合适的房子")}</span>
                <span class="hb-pinyin">· Lesson 2</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 014</div>
        </div>

        <div class="section-h2">
            <span>分角色朗读对话。</span>
            <span class="sec-en">Role-play the dialogue.</span>
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("房东在他们来以前做了什么？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("房东为什么想把房子租给学生？")}
        </div>
        <div class="qa-item">
            (3) {to_ruby("这个房子有什么特点？")}
        </div>

        <div class="section-h2" style="margin-top: 8px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 8px 12px; font-size: 12.6px; line-height: 2.2; margin-bottom: 12px;">
            {to_ruby("白家月想租房，李文……。房东在他们来以前……。因为学生……，所以房东……。这个房间的窗户……，家具也……。房东最后说，只要他们……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu Classroom 1</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 助词“就是了”</div>
            <div class="g-explain">
                用在句末，表示事情简单、容易解决或不用多考虑，带有劝告、安慰或肯定的语气。<br>
                <span style="font-size: 11px; color: #718096;">
                    The auxiliary phrase "就是了" is used at the end of a sentence to indicate that something is simple, easy to resolve, or needs no extra worry, conveying reassurance or encouragement.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("你们满意就是了，有什么需要随时给我打电话。")}</div>
                <div class="g-ex-item">（2）{to_ruby("别担心，有什么不懂的地方问我就是了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("你想去就去就是了，不用想那么多。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">（1）{to_ruby("如果你想买这本书，")}<span class="p-blank"></span>。</div>
                <div class="p-item">（2）{to_ruby("这道题其实不难，")}<span class="p-blank"></span>。</div>
                <div class="p-item">（3）{to_ruby("要是今天下雨，")}<span class="p-blank"></span>。</div>
            </div>
        </div>

        <div class="page-footer">014</div>
    </div>
    """

def build_page_25():
    # Textbook 015
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 6px;">
            <div class="lesson-ribbon">
                <span class="zh">课文二</span>
                <span class="en">Text 2</span>
            </div>
            <div style="font-size: 11.5px; color: #718096; padding-top: 10px;">
                <span class="audio-icon">🔊 2-4 · 2-5 · 2-6</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在小区里，白家月和李文继续查看周围环境。")}</div>
            <div class="en">In the neighborhood, Bai Jiayue and Li Wen continue checking the surrounding environment.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 2-4</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("白家月觉得小区的环境怎么样？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "很吵"), ("B", "很安静"), ("C", "绿化少"), ("D", "交通不便")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("白家月想什么时候搬进新房子？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "今天"), ("B", "明天"), ("C", "下周"), ("D", "周末")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p25_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 6px; font-weight: 500;">
                朗读对话。Read the dialogue. <span class="audio-icon">🔊 2-5</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("家月，你看，小区里种了好多花草树木，环境真好！")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("是啊，周围也挺安静的，很适合学习。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("不过，从这儿走到地铁站好像要十五分钟，稍微有点儿远。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("没关系，我刚大学毕业，多走几步就当锻炼身体了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("另外，这附近超市不多，买东西恐怕不太方便。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("小区门口就有小超市，买平常吃的东西完全没问题。而且周末的时候，前面那条街挺热闹的。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("那就好，你打算什么时候入住？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("我准备周末就搬过来。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 2-6</span>
            </div>
            {fmt_vocab_table(v_p25, cols=2)}
        </div>

        <div class="page-footer">015</div>
    </div>
    """

def build_page_26():
    # Textbook 016
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("租到了合适的房子")}</span>
                <span class="hb-pinyin">· Lesson 2</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 016</div>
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
            (1) {to_ruby("这个小区周围的环境怎么样？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("从小区去地铁站要多久？")}
        </div>
        <div class="qa-item">
            (3) {to_ruby("白家月打算什么时候搬进新家？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("小区里种了……，环境……。不过，走到地铁站……。白家月觉得没关系，因为……。虽然超市不多，但……。白家月打算……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu Classroom 2</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 连词“不过”</div>
            <div class="g-explain">
                连接分句，表示转折，后一分句对前一分句作补充或修正，语气比“但是、可是”轻。<br>
                <span style="font-size: 11px; color: #718096;">
                    The conjunction "不过" connects clauses to indicate a transition. The second clause supplements or modifies the first clause, with a lighter tone than "但是" or "可是".
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("小区环境真好！不过，从这儿走到地铁站好像要十五分钟。")}</div>
                <div class="g-ex-item">（2）{to_ruby("这件衣服很好看，不过稍微有点儿贵。")}</div>
                <div class="g-ex-item">（3）{to_ruby("他很想参加这次比赛，不过最近实在太忙了。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">（1）{to_ruby("这家饭馆的菜很好吃，不过")}<span class="p-blank"></span>。</div>
                <div class="p-item">（2）{to_ruby("今天天气很晴朗，不过")}<span class="p-blank"></span>。</div>
                <div class="p-item">（3）{to_ruby("我想买这台电脑，不过")}<span class="p-blank"></span>。</div>
            </div>
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 8px; margin-top: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <div class="lesson-ribbon" style="margin: 0;">
                    <span class="zh">课文三</span>
                    <span class="en">Text 3</span>
                </div>
                <div style="font-size: 11.5px; color: #718096;">
                    <span class="audio-icon">🔊 2-7</span>
                </div>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin: 4px 0;">
                听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 2-7</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("白家月租的房子有几个卧室？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "一个"), ("B", "两个"), ("C", "三个"), ("D", "四个")])}
            </div>
        </div>

        <div class="page-footer">016</div>
    </div>
    """

def build_page_27():
    # Textbook 017
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="margin-bottom: 8px;">
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("白家月平常主要在哪儿吃饭？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "学校食堂"), ("B", "饭馆"), ("C", "家里做"), ("D", "点外卖")])}
            </div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 13.5px; font-weight: bold; color: #2e7d32; margin-bottom: 6px;">
                    {to_ruby("8月25日 晴")}
                </div>
                <div class="article-p">
                    {to_ruby("昨天我顺利办好了租房手续，今天李文帮我搬了家。搬进去的时候，房东又向我热情地介绍了房间里的各种电器，并告诉我怎么使用。")}
                </div>
                <div class="article-p">
                    {to_ruby("我租的房子有一个卧室、一个客厅和一个厨房。房间采光非常好，基本上不用开灯。虽然不大，但整个屋子非常干净整齐。客厅里有一台大电视，厨房里各种厨具也很齐全，平常我可以在家做饭。李文还提醒我，明天要去超市买一些毛巾、洗发水等生活用品。")}
                </div>
                <div class="article-p">
                    {to_ruby("住进属于自己的小天地，我感到非常开心！")}
                </div>
            </div>
            <div style="width: 155px; text-align: center; flex-shrink: 0;">
                <img src="{p27_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); margin-top: 4px;">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 2-8</span>
            </div>
            {fmt_vocab_table(v_p27, cols=2)}
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 6px; margin-top: 6px;">
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin-bottom: 2px;">
                根据课文内容回答问题。Answer the questions according to the text.
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                (1) {to_ruby("白家月租的房间里都有什么？")}
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                (2) {to_ruby("白家月准备去买什么？")}
            </div>
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin: 4px 0 2px 0;">
                根据给出的提示复述课文。Retell the text using the provided prompts.
            </div>
            <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 5px 10px; font-size: 12.2px; line-height: 2.1;">
                {to_ruby("昨天白家月顺利……，今天李文帮她……。搬进去的时候，房东又向白家月……，并告诉她……。白家月看到，客厅里有……，还……。")}
            </div>
        </div>

        <div class="page-footer">017</div>
    </div>
    """

def build_page_28():
    # Textbook 018
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("租到了合适的房子")}</span>
                <span class="hb-pinyin">· Lesson 2</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 018</div>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.2px; line-height: 2.1; margin-bottom: 12px;">
            {to_ruby("……厨房里有……。李文提醒她……。白家月感到……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu Classroom 3</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 连词/副词“并”</div>
            <div class="g-explain">
                （1）作连词，连接动词或动词短语，表示动作的顺承或并列，常用于书面语；（2）作副词，用在否定词“不、没”前，加强否定语气，带有反驳或澄清事实的意味。<br>
                <span style="font-size: 11px; color: #718096;">
                    "并" has two usages: (1) as a conjunction connecting verbs or verb phrases to indicate succession or coordination; (2) as an adverb placed before negative words like "不" or "没" to reinforce negation, often with a clarifying tone.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("房东向我热情地介绍了房间里的各种电器，并告诉我怎么使用。")}</div>
                <div class="g-ex-item">（2）{to_ruby("这次租房并没有我想象的那么难。")}</div>
                <div class="g-ex-item">（3）{to_ruby("他虽然同意了这个想法，但并不知道具体怎么做。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">（1）{to_ruby("老师向我们介绍了新同学，并")}<span class="p-blank"></span>。</div>
                <div class="p-item">（2）{to_ruby("这件事情并不是")}<span class="p-blank"></span>。</div>
                <div class="p-item">（3）{to_ruby("我们讨论了这个问题，并")}<span class="p-blank"></span>。</div>
            </div>
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 10px; margin-top: 12px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                <div class="lesson-ribbon" style="margin: 0;">
                    <span class="zh">课文四</span>
                    <span class="en">Text 4</span>
                </div>
                <div style="font-size: 11.5px; color: #718096;">
                    <span class="audio-icon">🔊 2-9</span>
                </div>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin: 6px 0;">
                听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 2-9</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 3px;">
                (1) {to_ruby("刚毕业的年轻人在中国通常怎么解决住房问题？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "马上买房"), ("B", "选择租房"), ("C", "住在公司"), ("D", "住父母家")])}
            </div>
            <div style="font-size: 12.2px; margin-bottom: 3px;">
                (2) {to_ruby("租房时大家通常最关心什么？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "价格和位置"), ("B", "面积和楼层"), ("C", "房东的年龄"), ("D", "邻居是谁")])}
            </div>
        </div>

        <div class="page-footer">018</div>
    </div>
    """

def build_page_29():
    # Textbook 019
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("在李文的帮助下，白家月租到了合适的房子。对白家月来说，这次租房不仅顺利，而且让她学到了很多生活经验。")}
                </div>
                <div class="article-p">
                    {to_ruby("租房的时候，李文告诉白家月，在中国，由于很多刚工作的年轻人工资还不太高，所以他们一开始也不买房，都选择租房。")}
                </div>
                <div class="article-p">
                    {to_ruby("李文建议白家月，租房前要多在网上查看房源信息，查找不同小区的租金，接着去现场看房，同时了解周围的交通和生活环境。")}
                </div>
                <div class="article-p">
                    {to_ruby("一般来说，房子的位置和价格是租房人最看重的两个因素。如果位置离公司近，生活方便，价格又合适，那就是最理想的房子了。工作几年后，随着收入增加，不少人会买一套属于自己的房子，这会让他们更有安全感。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p29_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); margin-top: 6px;">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 2-10</span>
            </div>
            {fmt_vocab_table(v_p29, cols=2)}
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 6px; margin-top: 6px;">
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                根据课文内容回答问题。Answer the questions according to the text.
            </div>
            <div class="qa-item">
                （1）{to_ruby("白家月是怎么租到合适的房子的？")}
            </div>
            <div class="qa-item">
                （2）{to_ruby("在中国，为什么不少人工作几年后会买房？")}
            </div>
        </div>

        <div class="page-footer">019</div>
    </div>
    """

def build_page_30():
    # Textbook 020
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("租到了合适的房子")}</span>
                <span class="hb-pinyin">· Lesson 2</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 020</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu Classroom 4</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 连词/介词“由于”</div>
            <div class="g-explain">
                “由于”有两种用法：（1）作连词，用在复句的第一分句开头，表示原因，第二分句开头一般有“所以、因此（yīncǐ, therefore）”等词语；（2）作介词，表示原因或理由。<br>
                <span style="font-size: 11px; color: #718096;">
                    "由于" has two usages: (1) as a conjunction at the beginning of the first clause to indicate cause, with the second clause typically starting with "所以" or "因此"; (2) as a preposition indicating cause or reason.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("在中国，由于很多刚工作的年轻人工资还不太高，所以他们一开始也不买房，都选择租房。")}</div>
                <div class="g-ex-item">（2）{to_ruby("由于一直下大雨，所以我们决定不爬山了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("由于大家的努力，这次运动会我们班获得了第一名。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">（1）{to_ruby("由于手机没电了，")}<span class="p-blank"></span>。</div>
                <div class="p-item">（2）{to_ruby("由于这个小区很安静，房子价格也不高，因此，")}<span class="p-blank"></span>。</div>
                <div class="p-item">（3）<span class="p-blank"></span>，{to_ruby("我们很快就完成了这个工作。")}</div>
            </div>
        </div>

        <div class="lesson-ribbon" style="margin-top: 10px;">
            <span class="zh">综合练习</span>
            <span class="en">Comprehensive Exercises</span>
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
            选词填空。Choose the proper words to fill in the blanks.
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 6px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("收拾")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("房租")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("入住")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("租")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("查看")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            （1）{to_ruby("这个小区环境好，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("也不高，一个月才5000元。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （2）{to_ruby("要")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("一个好房子也不容易，需要多多比较。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （3）{to_ruby("我女儿每天都把房间")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("得干干净净的。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （4）{to_ruby("这次比赛的通知已经发到大家的邮箱了，请注意")}<span class="p-blank" style="min-width: 60px;"></span>。
        </div>
        <div class="qa-item" style="margin-bottom: 5px;">
            （5）<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("后我发现，宾馆房间的灯是坏的。")}
        </div>

        <div style="display: flex; gap: 14px; margin-top: 6px; margin-bottom: 4px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("周围")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("建议")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("查找")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("客厅")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("接着")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （6）A：{to_ruby("我最近打算在公司附近租个房子。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那你上网")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("租房信息时，一定要小心，不要只看价格。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （7）A：{to_ruby("你假期打算做什么？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我要先回家住几天，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("跟朋友去上海玩。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （8）A：{to_ruby("听说小区")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("有很多公司，很多年轻人都租住在附近。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，所以周末时特别热闹。")}
        </div>

        <div class="page-footer">020</div>
    </div>
    """

def build_page_31():
    # Textbook 021
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （9）A：{to_ruby("这个房子怎么样？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("很大，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("也大，里边除了沙发以外，还有一台大电视。")}
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            （10）A：{to_ruby("关于租什么样的房子合适，你还有什么好")}<span class="p-blank" style="min-width: 60px;"></span>？<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("除了离公司近以外，我觉得生活上方便也很重要。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            选择合适的内容完成短文。Choose the appropriate options to complete the passage.
        </div>

        <div style="display: flex; gap: 10px; margin-bottom: 6px; background: #f7fafc; padding: 4px 8px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 11.5px; justify-content: space-around;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("就给房东打了电话")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("觉得房子很不错")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("她决定在公司附近租个房子")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("但是很干净")}</span>
        </div>

        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.2; margin-bottom: 8px;">
            {to_ruby("小张最近换了一个比较理想的工作。由于新公司离她现在住的地方比较远，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("她在网上查找到一条出租信息，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("房东说，小张要租的房子不太大，")}<span class="p-blank" style="min-width: 80px;"></span>，{to_ruby("房租不高，位置也比较好。接着，房东又建议小张过去看看。小张看了以后，")}<span class="p-blank" style="min-width: 80px;"></span>，{to_ruby("就租了下来。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            看图，用词语造句。Look at the pictures and write sentences using the given words.
        </div>

        <div style="display: flex; justify-content: space-around; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #2e7d32;">
            <div>（1）{to_ruby("房东")}</div>
            <div>（2）{to_ruby("毛巾")}</div>
            <div>（3）{to_ruby("理想")}</div>
        </div>

        <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p31_photos_p}" style="max-width: 95%; max-height: 85px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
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

        <div class="lesson-ribbon" style="margin-top: 6px;">
            <span class="zh">任务活动</span>
            <span class="en">Task-Based Activities</span>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 6px 12px; margin-bottom: 6px;">
            <div style="font-weight: bold; color: #166534; font-size: 12.2px; margin-bottom: 3px;">
                角色扮演 Role-Play
            </div>
            <div style="font-size: 12px; line-height: 2.1; color: #1e293b;">
                {to_ruby("一个人扮演租房人，另一个人扮演房东。租房人到房东那儿看房子，询问租房价格、房屋情况及周围环境等，房东一一向租房人介绍。")}
            </div>
            <div style="font-size: 10.8px; color: #64748b; line-height: 1.4; margin-top: 2px;">
                One person plays the tenant, and the other plays the landlord. The tenant visits the landlord to view the apartment, asking about the rental price, the condition of the apartment, and the surrounding environment. The landlord provides a detailed introduction of each aspect to the tenant.
            </div>
        </div>

        <div class="page-footer">021</div>
    </div>
    """

def build_page_32():
    # Textbook 022
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("租到了合适的房子")}</span>
                <span class="hb-pinyin">· Lesson 2</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 022</div>
        </div>

        <div style="background: #fffaf0; border: 1px solid #feebc8; border-radius: 6px; padding: 10px 14px; margin-bottom: 14px;">
            <div style="font-weight: bold; color: #c05621; font-size: 13px; margin-bottom: 4px;">
                写作 Writing
            </div>
            <div style="font-size: 12.5px; line-height: 2.1; color: #2d3748; margin-bottom: 4px;">
                {to_ruby("假如你是一个刚毕业的大学生，想要租房子。请你写一段租房需求信息，不少于120字。")}
            </div>
            <div style="font-size: 11px; color: #718096; line-height: 1.4; margin-bottom: 8px;">
                If you are a recent university graduate looking to rent an apartment, please write a description of your rental requirements with at least 120 characters.
            </div>
            <div style="height: 100px; border: 1px dashed #cbd5e0; background: white; border-radius: 4px; padding: 8px; font-size: 11px; color: #a0aec0;">
                （请在此处写下你的租房需求…… Write your rental requirements here...）
            </div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">学习小结</span>
            <span class="en">Learning Summary</span>
        </div>

        <div style="font-size: 12px; color: #4a5568; line-height: 1.5; margin-bottom: 6px;">
            {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于租房子的话题，你能表达了吗？请想一想，填写下边的表格：")}<br>
            <span style="font-size: 10.8px; color: #718096;">
                How much did you learn in this lesson? How many words do you remember? Can you use the language points from "Xiaoyu Classroom"? Can you express yourself on the topic of renting an apartment? Please reflect on these questions and complete the table below:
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
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能使用本课“房东、出租、房租、收拾、租、入住”等词语，谈论租房话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to use key vocabulary from this lesson, such as “房东”, “出租”, “房租”, “收拾”, “租”, and “入住”, to discuss the topic of renting an apartment.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能理解并运用“×就是了”“……，不过……”“并”“由于”等语言点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to understand and apply language points such as “……就是了”, “……，不过……”, “并”, and “由于”.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能表达租房还是买房的观点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to express your views on renting or buying an apartment.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
            </tbody>
        </table>

        <div style="display: flex; justify-content: flex-end; margin-top: 10px; margin-right: 15px;">
            <img src="{p21_xiaoyu_p}" style="height: 60px; opacity: 0.85;">
        </div>

        <div class="page-footer">022</div>
    </div>
    """

def main():
    pages = [
        build_page_22(),
        build_page_23(),
        build_page_24(),
        build_page_25(),
        build_page_26(),
        build_page_27(),
        build_page_28(),
        build_page_29(),
        build_page_30(),
        build_page_31(),
        build_page_32(),
    ]

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 2 (Pages 012-022) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_02_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_02_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 11 pages (Lesson 2)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 11)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson2_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
