# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 8 (Pages 93 to 104 / Textbook 083 to 094)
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
    "长城": [("长", "cháng"), ("城", "chéng")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "一点儿": [("一", "yì"), ("点", "diǎnr")],
    "晚点儿": [("晚", "wǎn"), ("点", "diǎnr")],
    "有点儿": [("有", "yǒu"), ("点", "diǎnr")],
    "早点儿": [("早", "zǎo"), ("点", "diǎnr")],
    "多点儿": [("多", "duō"), ("点", "diǎnr")],
    "工作": [("工", "gōng"), ("作", "zuò")],
    "出差": [("出", "chū"), ("差", "chāi")],
    "经验": [("经", "jīng"), ("验", "yàn")],
    "打扰": [("打", "dǎ"), ("扰", "rǎo")],
    "调查": [("调", "diào"), ("查", "chá")],
    "计划": [("计", "jì"), ("划", "huà")],
    "想法": [("想", "xiǎng"), ("法", "fǎ")],
    "任务": [("任", "rèn"), ("务", "wu")],
    "及时": [("及", "jí"), ("时", "shí")],
    "真正": [("真", "zhēn"), ("正", "zhèng")],
    "细心": [("细", "xì"), ("心", "xīn")],
    "便于": [("便", "biàn"), ("于", "yú")],
    "既然": [("继", "jì"), ("然", "rán")],
    "生意": [("生", "shēng"), ("意", "yi")],
    "困难": [("困", "kùn"), ("难", "nan")],
    "效果": [("效", "xiào"), ("果", "guǒ")],
    "实际": [("实", "shí"), ("际", "jì")],
    "实际上": [("实", "shí"), ("际", "jì"), ("上", "shang")],
    "积累": [("积", "jī"), ("累", "lěi")],
    "基础": [("基", "jī"), ("础", "chǔ")],
    "社会": [("社", "shè"), ("会", "huì")],
    "进入": [("进", "jìn"), ("入", "rù")],
    "今后": [("今", "jīn"), ("后", "hòu")],
    "管理": [("管", "guǎn"), ("理", "lǐ")],
    "能力": [("能", "néng"), ("力", "lì")],
    "采访": [("采", "cǎi"), ("访", "fǎng")],
    "客户": [("客", "kè"), ("户", "hù")],
    "产品": [("产", "chǎn"), ("品", "pǐn")],
    "看法": [("看", "kàn"), ("法", "fǎ")],
    "提前": [("提", "tí"), ("前", "qián")],
    "内容": [("内", "nèi"), ("容", "róng")],
    "市场": [("市", "shì"), ("场", "chǎng")],
    "紧张": [("紧", "jǐn"), ("张", "zhāng")],
    "放松": [("放", "fàng"), ("松", "sōng")],
    "外出": [("外", "wài"), ("出", "chū")],
    "主意": [("主", "zhǔ"), ("意", "yi")],
    "帽子": [("帽", "mào"), ("子", "zi")],
    "郊区": [("郊", "jiāo"), ("区", "qū")],
    "游玩": [("游", "yóu"), ("玩", "wán")],
    "好汉": [("好", "hǎo"), ("汉", "hàn")],
    "项目": [("项", "xiàng"), ("目", "mù")],
    "加班": [("加", "jiā"), ("班", "bān")],
    "熬夜": [("熬", "áo"), ("夜", "yè")],
    "否则": [("否", "fǒu"), ("则", "zé")],
    "失去": [("失", "shī"), ("去", "qù")],
    "值得": [("值", "zhí"), ("得", "dé")],
    "暂停": [("暂", "zàn"), ("停", "tíng")],
    "之后": [("之", "zhī"), ("后", "hòu")],
    "风景": [("风", "fēng"), ("景", "jǐng")],
    "效率": [("效", "xiào"), ("率", "lǜ")],
    "下降": [("下", "xià"), ("降", "jiàng")],
    "相比": [("相", "xiāng"), ("比", "bǐ")],
    "因此": [("因", "yīn"), ("此", "cǐ")],
    "提醒": [("提", "tí"), ("醒", "xǐng")],
    "大自然": [("大", "dà"), ("自", "zì"), ("然", "rán")],
    "美丽": [("美", "měi"), ("丽", "lì")],
    "景色": [("景", "jǐng"), ("色", "sè")],
    "首都": [("首", "shǒu"), ("都", "dū")],
    "市区": [("市", "shì"), ("区", "qū")],
    "眼前": [("眼", "yǎn"), ("前", "qián")],
    "美景": [("美", "měi"), ("景", "jǐng")],
    "参观": [("参", "cān"), ("观", "guān")],
    "景点": [("景", "jǐng"), ("点", "diǎn")],
    "交通": [("交", "jiāo"), ("通", "tōng")],
    "乘坐": [("乘", "chéng"), ("坐", "zuò")],
    "十分": [("十", "shí"), ("分", "fēn")],
    "故宫": [("故", "gù"), ("宫", "gōng")],
    "农家乐": [("农", "nóng"), ("家", "jiā"), ("乐", "lè")],
    "八达岭": [("八", "bā"), ("达", "dá"), ("岭", "lǐng")],
    "不到长城非好汉": [("不", "bú"), ("到", "dào"), ("长", "cháng"), ("城", "chéng"), ("非", "fēi"), ("好", "hǎo"), ("汉", "hàn")],
    "呀": [("呀", "ya")],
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
                for length in (7, 6, 5, 4, 3, 2):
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
p93_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p93_photos.png")).replace("\\", "/")
p94_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p94_photo.png")).replace("\\", "/")
p96_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p96_photo.png")).replace("\\", "/")
p98_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p98_photo.png")).replace("\\", "/")
p100_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p100_photo.png")).replace("\\", "/")
p102_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p102_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p94 = [
    ("①", "紧张", "jǐnzhāng", "adj.", "tense; nervous"),
    ("②", "放松", "fàngsōng", "v.", "relax"),
    ("③", "呀", "ya", "int.", "ah; oh"),
    ("④", "不管", "bùguǎn", "conj.", "no matter"),
    ("⑤", "郊区", "jiāoqū", "n.", "suburbs"),
    ("⑥", "游玩", "yóuwán", "v.", "go sightseeing"),
    ("⑦", "主意", "zhǔyi", "n.", "idea"),
    ("⑧", "外出", "wàichū", "v.", "go out"),
    ("⑨", "戴", "dài", "v.", "wear; put on"),
    ("⑩", "帽子", "màozi", "n.", "cap; hat"),
]

v_p96 = [
    ("⑪", "项目", "xiàngmù", "n.", "project"),
    ("⑫", "加班", "jiābān", "v.", "work overtime"),
    ("⑬", "熬夜", "áoyè", "v.", "stay up late"),
    ("⑭", "否则", "fǒuzé", "conj.", "otherwise"),
    ("⑮", "失去", "shīqù", "v.", "lose"),
    ("⑯", "值得", "zhídé", "v.", "be worth"),
    ("⑰", "暂停", "zàntíng", "v.", "suspend"),
    ("⑱", "之后", "zhīhòu", "n.", "after"),
    ("⑲", "风景", "fēngjǐng", "n.", "scenery"),
]

v_p98 = [
    ("⑳", "效率", "xiàolǜ", "n.", "efficiency"),
    ("㉑", "下降", "xiàjiàng", "v.", "decline; fall"),
    ("㉒", "相比", "xiāngbǐ", "v.", "compare"),
    ("㉓", "因此", "yīncǐ", "conj.", "therefore"),
    ("㉔", "提醒", "tíxǐng", "v.", "remind"),
    ("㉕", "与", "yǔ", "prep./conj.", "with; and"),
    ("㉖", "大自然", "dàzìrán", "n.", "nature"),
    ("㉗", "美丽", "měilì", "adj.", "beautiful"),
    ("㉘", "景色", "jǐngsè", "n.", "scenery"),
]

v_p100 = [
    ("㉙", "首都", "shǒudū", "n.", "capital (of a country)"),
    ("㉚", "市区", "shìqū", "n.", "urban district"),
    ("㉛", "眼前", "yǎnqián", "n.", "before one's eyes"),
    ("㉜", "美景", "měijǐng", "n.", "beautiful scenery"),
    ("㉝", "参观", "cānguān", "v.", "visit"),
    ("㉞", "景点", "jǐngdiǎn", "n.", "scenic site"),
    ("㉟", "交通", "jiāotōng", "n.", "traffic"),
    ("㊱", "乘坐", "chéngzuò", "v.", "take; ride"),
    ("㊲", "十分", "shífēn", "adv.", "very"),
    ("㊳", "实际上", "shíjìshang", "adv.", "actually"),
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
  }

  .sec-title {
    display: inline-flex;
    align-items: baseline;
    gap: 8px;
    background: #e8f5e9;
    color: #1b5e20;
    padding: 4px 14px;
    border-radius: 14px;
    font-weight: bold;
    font-size: 14px;
    margin-bottom: 8px;
  }
  .sec-title-en {
    font-size: 12px;
    color: #2e7d32;
    font-weight: normal;
  }

  .obj-box {
    border-left: 3.5px solid #43a047;
    padding: 6px 12px;
    margin-bottom: 14px;
    background: #f1f8e9;
    border-radius: 0 6px 6px 0;
  }
  .obj-item {
    margin-bottom: 6px;
    font-size: 12.8px;
  }
  .obj-item:last-child { margin-bottom: 0; }
  .obj-zh { font-weight: 500; color: #2e7d32; }
  .obj-en { font-size: 11.2px; color: #558b2f; margin-top: 1px; }

  .two-col-layout {
    display: flex;
    gap: 16px;
    margin-top: 10px;
  }
  .col-dialogue {
    flex: 1 1 58%;
  }
  .col-sidebar {
    flex: 1 1 42%;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .col-sidebar img {
    width: 100%;
    border-radius: 6px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  }

  .speech-row {
    margin-bottom: 10px;
    display: flex;
    align-items: flex-start;
  }
  .speaker {
    font-weight: bold;
    color: #1b5e20;
    min-width: 54px;
    padding-top: 2px;
    font-size: 13.5px;
  }
  .speech-text {
    flex: 1;
    line-height: 2.2;
    font-size: 13.8px;
  }

  .text-box {
    background: #fafafa;
    border: 1px solid #e0e0e0;
    border-radius: 6px;
    padding: 10px 14px;
    line-height: 2.25;
    font-size: 13.6px;
    margin-bottom: 12px;
  }

  .tip-box {
    background: #fff8e1;
    border: 1px solid #ffe082;
    border-radius: 6px;
    padding: 8px 12px;
    font-size: 11.8px;
    line-height: 1.5;
    color: #795548;
  }
  .tip-header {
    display: flex;
    align-items: center;
    gap: 6px;
    font-weight: bold;
    color: #b78103;
    margin-bottom: 4px;
    font-size: 12.5px;
  }

  .vocab-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.8px;
  }
  .vocab-table td {
    padding: 3.5px 4px;
    vertical-align: baseline;
    border-bottom: 1px solid #f0f0f0;
  }
  .v-num { width: 18px; color: #43a047; font-weight: bold; font-size: 11.5px; }
  .v-han { width: 62px; font-weight: bold; font-size: 13.5px; color: #212121; }
  .v-py { width: 78px; color: #e65100; font-family: sans-serif; font-size: 11.8px; }
  .v-pos { width: 36px; color: #757575; font-style: italic; font-size: 11px; }
  .v-eng { color: #424242; font-size: 11.5px; }
  .v-divider { width: 12px; }

  .prop-box {
    border-top: 1px dashed #c8e6c9;
    padding-top: 6px;
    margin-top: 6px;
  }

  .grammar-card {
    background: #fcfcfc;
    border: 1px solid #e2e8f0;
    border-left: 4.5px solid #2e7d32;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 14px;
  }
  .gc-title-zh { font-size: 14.5px; font-weight: bold; color: #1b5e20; }
  .gc-title-en { font-size: 12px; color: #4a5568; margin-bottom: 6px; }
  .gc-desc { font-size: 12.2px; line-height: 1.6; color: #4a5568; margin-bottom: 8px; }
  .gc-example {
    line-height: 2.2;
    font-size: 13.5px;
    padding-left: 8px;
    border-left: 2px solid #81c784;
    margin-bottom: 6px;
  }

  .qa-item {
    margin-bottom: 6px;
    line-height: 2.1;
    font-size: 13.5px;
  }
  .instruction-row {
    display: flex;
    align-items: baseline;
    gap: 8px;
    font-weight: bold;
    color: #2e7d32;
    margin: 8px 0 4px 0;
    font-size: 13px;
  }
  .instruction-en {
    font-weight: normal;
    font-size: 11.5px;
    color: #718096;
  }

  .blank-line {
    display: inline-block;
    border-bottom: 1px solid #718096;
    min-width: 140px;
    margin: 0 4px;
    vertical-align: baseline;
  }
  .blank-line-short {
    display: inline-block;
    border-bottom: 1px solid #718096;
    min-width: 70px;
    margin: 0 4px;
    vertical-align: baseline;
  }

  .opt-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 6px 14px;
    margin-bottom: 8px;
  }
  .opt-item {
    font-size: 13.5px;
    line-height: 2.1;
  }
  .opt-letter {
    font-weight: bold;
    color: #2e7d32;
    margin-right: 2px;
  }

  .summary-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
    border: 1px solid #cbd5e1;
  }
  .summary-table th, .summary-table td {
    border: 1px solid #cbd5e1;
    padding: 10px 12px;
    text-align: left;
    font-size: 12.8px;
  }
  .summary-table th {
    background: #f1f8e9;
    color: #1b5e20;
    text-align: center;
    font-weight: bold;
  }
  .summary-table td:not(:first-child) {
    text-align: center;
    width: 16%;
  }
  .checkbox-circle {
    display: inline-block;
    width: 18px;
    height: 18px;
    border: 2px solid #94a3b8;
    border-radius: 50%;
  }

  .task-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 12px;
  }
  .task-title {
    font-size: 13.5px;
    font-weight: bold;
    color: #1b5e20;
    margin-bottom: 4px;
  }
  .task-desc {
    font-size: 12.2px;
    color: #4a5568;
    line-height: 1.6;
  }
"""

def build_lesson_08():
    pages = []

    # =========================================================================
    # PAGE 1 / Textbook 083 (PDF 93)
    # =========================================================================
    p1_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第8课 该放松时就放松</span>
        <span class="hb-pinyin">Dì 8 Kè  Gāi fàngsōng shí jiù fàngsōng</span>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 8</div>
        <div class="lb-title-zh">{to_ruby("该放松时就放松")}</div>
        <div class="lb-title-en">Relax when it's time to relax</div>
      </div>

      <div class="sec-title">{to_ruby("目标")} <span class="sec-title-en">Objectives</span></div>
      <div class="obj-box">
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够听懂并交流关于减压方式和做法的话题。")}</div>
          <div class="obj-en">Be able to understand and discuss topics related to stress relief methods and practices.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够口头或书面表达关于减压和放松的观点。")}</div>
          <div class="obj-en">Be able to express opinions on stress relief and relaxation orally or in writing.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("了解周末时中国人一般去哪儿放松。")}</div>
          <div class="obj-en">Understand where Chinese people usually go to relax on weekends.</div>
        </div>
      </div>

      <div class="sec-title">{to_ruby("热身")} <span class="sec-title-en">Warm-Up</span></div>
      <div class="instruction-row">
        <span>{to_ruby("给下面的词语选择对应的图片。")}</span>
        <span class="instruction-en">Match the words with the pictures.</span>
      </div>

      <div class="opt-grid">
        {fmt_options([
          ("A", "参观"),
          ("B", "加班"),
          ("C", "下降"),
          ("D", "风景"),
          ("E", "乘坐"),
          ("F", "帽子")
        ])}
      </div>

      <div style="text-align: center; margin: 10px 0;">
        <img src="file:///{p93_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);" />
      </div>

      <div class="instruction-row">
        <span>{to_ruby("两人一组，根据实际情况互相问答。")}</span>
        <span class="instruction-en">Work in pairs and ask each other questions based on real-life situations.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("压力大时，你会怎样放松自己？")}</div>
      <div class="qa-item">（2）{to_ruby("外出游玩时，你喜欢看风景还是参观历史文化景点？")}</div>

      <div class="page-footer">083</div>
    </div>
    """
    pages.append(p1_html)

    # =========================================================================
    # PAGE 2 / Textbook 084 (PDF 94)
    # =========================================================================
    p2_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文1")} <span class="sec-title-en">Text 1</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("周五晚上，安妮给白家月打电话。")} <span style="font-size: 11px; color: #718096;">On Friday night, Annie was on the phone with Bai Jiayue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 8-1</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("安妮想外出放松一下，白家月呢？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 16px; margin-left: 20px;">
          <span>A {to_ruby("没时间出去")}</span>
          <span>B {to_ruby("想在家复习")}</span>
          <span>C {to_ruby("有别的计划")}</span>
          <span>D {to_ruby("正好也想出去")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("安妮和白家月最后决定去哪里？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 24px; margin-left: 20px;">
          <span>A {to_ruby("郊区")}</span>
          <span>B {to_ruby("长城")}</span>
          <span>C {to_ruby("世界公园")}</span>
          <span>D {to_ruby("首都机场")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("家月，最近学习太紧张了，咱们明天出去放松放松吧。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("呀，正好我也想出去呢。咱们去哪儿好呢？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("不管去哪儿，能放松的地方都行。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("郊区怎么样？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("天中说，下周王老师要带咱们去郊区游玩呢。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("是吗？那咱们明天去爬长城吧，不是说“不到长城非好汉”吗？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("好主意！不过明天是个大晴天，外出记得戴帽子。")}</div>
          </div>

          <div class="tip-box" style="margin-top: 10px;">
            <div class="tip-header">💡 小语助力 Xiaoyu's Tip</div>
            {to_ruby("“不到长城非好汉”意思是如果不登上长城就不是真正的英雄。")}<br/>
            <span style="font-size: 11px; color: #8d6e63;">It means that you are not a true hero unless you climb the Great Wall.</span>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p94_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 8-2
          </div>
          {fmt_vocab_table(v_p94)}
          <div class="prop-box">
            <div style="font-size: 11px; font-weight: bold; color: #2e7d32; margin-bottom: 2px;">专有名词 Proper Noun</div>
            <div style="font-size: 12px;">① <b>长城</b> Chángchéng <i>Great Wall</i></div>
          </div>
        </div>
      </div>

      <div class="page-footer">084</div>
    </div>
    """
    pages.append(p2_html)

    # =========================================================================
    # PAGE 3 / Textbook 085 (PDF 95)
    # =========================================================================
    p3_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第8课 该放松时就放松</span>
        <span class="hb-pinyin">Lesson 8 Relax when it's time to relax</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("安妮为什么想出去放松放松？")}</div>
      <div class="qa-item">（2）{to_ruby("安妮觉得白家月提的爬长城的建议怎么样？")}</div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="margin-bottom: 12px;">
        {to_ruby("安妮最近学习……，于是她给白家月打电话，想……。去哪儿好呢？安妮觉得……都行。白家月问……，安妮告诉白家月，陈天中说下周王老师要带他们……。白家月又建议去……，安妮觉得这是个……，并提醒白家月，明天……，外出记得……。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("条件复句“不管……，都/也……”")}</div>
        <div class="gc-title-en">Conditional Complex Sentence “不管……，都/也……”</div>
        <div class="gc-desc">
          前一分句是可能性条件，后一分句表示结果不会变。基本结构：不管 + 条件/情况/变化，（主语）+ 都/也 + 结果。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The first clause presents a potential condition, while the second clause indicates that the result remains unchanged. Basic structure: 不管 + Condition/Situation/Change, (Subject) + 都/也 + Result. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("不管去哪儿，能放松的地方都行。")}</div>
        <div class="gc-example">（2）{to_ruby("不管有什么想法，你都要说出来，让我们知道。")}</div>
        <div class="gc-example">（3）{to_ruby("不管遇到多大困难，我们也要坚持，最后一定能完成任务。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("这个房子不太大，你还租吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("不管这个房子大还是小，我")}<span class="blank-line" style="min-width: 180px;"></span>，{to_ruby("因为这里离我的公司最近。")}
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("外边雨特别大，你们还去看电影吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("票都买了，所以")}<span class="blank-line" style="min-width: 140px;"></span>，{to_ruby("我们都")}<span class="blank-line" style="min-width: 140px;"></span>。
      </div>
      <div class="qa-item">
        （3）A：{to_ruby("时间不早了，你还要回家吃晚饭吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line" style="min-width: 320px;"></span>。
      </div>

      <div class="page-footer">085</div>
    </div>
    """
    pages.append(p3_html)

    # =========================================================================
    # PAGE 4 / Textbook 086 (PDF 96)
    # =========================================================================
    p4_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文2")} <span class="sec-title-en">Text 2</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("周末，李文、杨同乐等人去郊区游玩。")} <span style="font-size: 11px; color: #718096;">On the weekend, Li Wen, Yang Tongle, and others were on an outing in the suburbs.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 8-3</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("杨同乐以前工作怎么样？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("经常加班")}</span>
          <span>B {to_ruby("经常出差")}</span>
          <span>C {to_ruby("总是迟到")}</span>
          <span>D {to_ruby("压力不大")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("杨同乐周末来郊区是为了什么？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 24px; margin-left: 20px;">
          <span>A {to_ruby("种树")}</span>
          <span>B {to_ruby("做调查")}</span>
          <span>C {to_ruby("放松自己")}</span>
          <span>D {to_ruby("参加活动")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("同乐哥，你们平时工作忙吗？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("杨同乐")}：</div>
            <div class="speech-text">{to_ruby("挺忙的。以前我总觉得年轻时要多学多干，所以参加了公司里的很多项目，经常加班、熬夜，身体也亮起了红灯。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("还是别给自己太大压力，否则，失去健康就不值得了。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("杨同乐")}：</div>
            <div class="speech-text">{to_ruby("是啊，后来我就不接那么多项目了。我发现暂停下来、好好休息之后，我能把工作做得更快更好。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("对，该工作时就工作，该放松时就要放松。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("杨同乐")}：</div>
            <div class="speech-text">{to_ruby("是的，现在我周末常来郊区，在好山好水好风景中放松自己。")}</div>
          </div>

          <div class="tip-box" style="margin-top: 10px;">
            <div class="tip-header">💡 小语助力 Xiaoyu's Tip</div>
            {to_ruby("“亮红灯”是汉语俗语，表示出现严重问题。")}<br/>
            <span style="font-size: 11px; color: #8d6e63;">“亮红灯” is a Chinese common saying, which means a serious problem has occurred.</span>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p96_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 8-4
          </div>
          {fmt_vocab_table(v_p96)}
        </div>
      </div>

      <div class="page-footer">086</div>
    </div>
    """
    pages.append(p4_html)

    # =========================================================================
    # PAGE 5 / Textbook 087 (PDF 97)
    # =========================================================================
    p5_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第8课 该放松时就放松</span>
        <span class="hb-pinyin">Lesson 8 Relax when it's time to relax</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("杨同乐以前为什么经常加班、熬夜？")}</div>
      <div class="qa-item">（2）{to_ruby("李文为什么说别给自己太大压力？")}</div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("假设复句“……，否则……”")}</div>
        <div class="gc-title-en">Hypothetical Complex Sentence “……，否则……”</div>
        <div class="gc-desc">
          前一分句提出要求、建议或条件，后一分句说明如果前一分句的情况没能实现会导致的后果。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The first clause puts forward a requirement, suggestion, or condition, while the second clause explains the consequences that will occur if the situation in the first clause is not realized. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("还是别给自己太大压力，否则，失去健康就不值得了。")}</div>
        <div class="gc-example">（2）{to_ruby("今晚早点儿睡吧，否则明天早上起不来，又该迟到了。")}</div>
        <div class="gc-example">（3）{to_ruby("吃不完的菜要放进冰箱，否则很容易坏。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("妈妈，我不想吃药。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("快吃吧，否则")}<span class="blank-line" style="min-width: 260px;"></span>。
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("你们一定要今天下午出发吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("对，")}<span class="blank-line" style="min-width: 290px;"></span>。
      </div>
      <div class="qa-item">
        （3）A：{to_ruby("咱们吃完饭就出去跑步吧。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("刚吃完饭应该先休息半小时再运动，")}<span class="blank-line" style="min-width: 170px;"></span>。
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 12px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文3 学会放松")} <span class="sec-title-en">Text 3 Learning to Relax</span></div>
      <div class="instruction-row">
        <span>{to_ruby("听课文，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the text and choose the correct answer. 🎧 8-5</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("根据课文，经常加班、熬夜会怎么样？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("工作效率变高")}</span>
          <span>B {to_ruby("学习成绩提高")}</span>
          <span>C {to_ruby("心情变得很差")}</span>
          <span>D {to_ruby("健康受到影响")}</span>
        </div>
      </div>

      <div class="page-footer">087</div>
    </div>
    """
    pages.append(p5_html)

    # =========================================================================
    # PAGE 6 / Textbook 088 (PDF 98)
    # =========================================================================
    p6_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="qa-item" style="margin-bottom: 8px;">
        （2）{to_ruby("周末好好休息，给杨同乐带来了什么变化？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 24px; margin-left: 20px;">
          <span>A {to_ruby("工作少了")}</span>
          <span>B {to_ruby("朋友多了")}</span>
          <span>C {to_ruby("心情更差")}</span>
          <span>D {to_ruby("工作效率更高")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("以前杨同乐总觉得自己年轻，就应该多学多干、积累经验。很多年轻人和他想法一样。但是，由于工作紧张，他们经常加班、熬夜，休息不够，结果工作效率下降，健康也受到了影响。")}<br/><br/>
            {to_ruby("现在越来越多的人认识到，跟一直加班相比，休息好了再工作，效率更高。因此，很多人开始做出改变，提醒自己减轻压力、多多放松。比如，杨同乐周末时或者与朋友们去郊区游玩，在大自然美丽的景色中好好放松自己；或者就在家里安安静静地看看书。休息好了，再回去上班时，心情愉快，工作效率也更高。")}
          </div>

          <div class="instruction-row">
            <span>{to_ruby("大声朗读课文。")}</span>
            <span class="instruction-en">Read the text aloud.</span>
          </div>

          <div class="instruction-row">
            <span>{to_ruby("根据课文内容回答问题。")}</span>
            <span class="instruction-en">Answer the questions according to the text.</span>
          </div>
          <div class="qa-item">（1）{to_ruby("跟一直加班相比，现在人们认识到，怎样才能效率更高？")}</div>
          <div class="qa-item">（2）{to_ruby("现在杨同乐周末时一般会怎样放松自己？")}</div>

          <div class="instruction-row">
            <span>{to_ruby("根据给出的提示复述课文。")}</span>
            <span class="instruction-en">Retell the text using the provided prompts.</span>
          </div>
          <div class="text-box" style="font-size: 13px; line-height: 2.1; margin-bottom: 0;">
            {to_ruby("以前杨同乐总觉得……，就应该……、积累经验。很多年轻人……。但是，由于……，他们经常……，休息不够，结果……，健康……")}
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p98_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 8-6
          </div>
          {fmt_vocab_table(v_p98)}
        </div>
      </div>

      <div class="page-footer">088</div>
    </div>
    """
    pages.append(p6_html)

    # =========================================================================
    # PAGE 7 / Textbook 089 (PDF 99)
    # =========================================================================
    p7_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第8课 该放松时就放松</span>
        <span class="hb-pinyin">Lesson 8 Relax when it's time to relax</span>
      </div>

      <div class="text-box" style="margin-bottom: 12px; line-height: 2.15;">
        {to_ruby("也……。现在越来越多的人认识到，跟……相比，休息好了……更高。因此，很多人开始……，提醒自己……。比如，杨同乐周末时或者……，在……中好好放松自己；或者就在家里……。休息好了，再……时，心情……，……也更高。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("比较句“跟……相比”")}</div>
        <div class="gc-title-en">Comparative Sentence “跟……相比”</div>
        <div class="gc-desc">
          “跟……相比”是表示比较的结构。介词“跟”一般在口语中、不太正式的场合中使用。在书面语、正式的场合中多用“与”。例如：<br/>
          <span style="font-size: 11px; color: #718096;">“跟……相比” is a structure used for comparison. The preposition “跟” is generally used in spoken Chinese and informal settings. In written Chinese and formal settings, “与” is more commonly used. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("跟一直加班相比，休息好了再工作，效率更高。")}</div>
        <div class="gc-example">（2）{to_ruby("跟读研究生相比，我更想直接工作。")}</div>
        <div class="gc-example">（3）{to_ruby("跟用现金相比，手机支付更方便些。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("跟在家里看电视相比，")}<span class="blank-line" style="min-width: 220px;"></span>。（{to_ruby("大自然")}）
      </div>
      <div class="qa-item">
        （2）<span class="blank-line" style="min-width: 140px;"></span>，{to_ruby("我更爱读和历史有关的书。")}（{to_ruby("法律")}）
      </div>
      <div class="qa-item">
        （3）<span class="blank-line" style="min-width: 80px;"></span>{to_ruby("相比，第一份工作更重要的是积累经验。")}（{to_ruby("工资")}）
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 12px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文4 去哪儿放松好")} <span class="sec-title-en">Text 4 Where Is a Good Place to Relax</span></div>
      <div class="instruction-row">
        <span>{to_ruby("快速阅读短文，选择正确答案。")}</span>
        <span class="instruction-en">Read the passage quickly and choose the correct answer. 🎧 8-7</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("根据课文，周末的时候，很多人都喜欢做什么？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("外出游玩")}</span>
          <span>B {to_ruby("在家看书")}</span>
          <span>C {to_ruby("去商场购物")}</span>
          <span>D {to_ruby("去公司加班")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("他和家人为什么喜欢坐公交车去郊区？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("公交车快")}</span>
          <span>B {to_ruby("公交车人少")}</span>
          <span>C {to_ruby("可以看风景")}</span>
          <span>D {to_ruby("北京交通方便")}</span>
        </div>
      </div>

      <div class="page-footer">089</div>
    </div>
    """
    pages.append(p7_html)

    # =========================================================================
    # PAGE 8 / Textbook 090 (PDF 100)
    # =========================================================================
    p8_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("一到周末，很多人都喜欢外出游玩。你一般去哪里呢？")}<br/><br/>
            {to_ruby("我生活在中国的首都——北京。在北京，周末的时候，有人会在市区公园走走，看看眼前的美景；有人喜欢去参观长城、故宫等有名的景点，放松心情的同时，也能了解历史文化。北京交通很方便，所以我和家人更爱乘坐公交车去郊区，偶尔也会自己开车。郊区有山有水，还有很多农家乐，吃、玩、住都十分方便。")}<br/><br/>
            {to_ruby("在我看来，不管去哪里玩，实际上都是为了放松。也可以说，只要能放松，去哪儿都合适。")}
          </div>

          <div class="tip-box" style="margin-bottom: 10px;">
            <div class="tip-header">💡 小语助力 Xiaoyu's Tip</div>
            {to_ruby("农家乐，是在乡村由农户提供餐饮、住宿及农事体验的休闲旅游地。到了周末，城里人常常去农家乐游玩。")}<br/>
            <span style="font-size: 11px; color: #8d6e63;">Nongjiale refers to a rural leisure destination run by local farm families, offering food, accommodation, and farming experiences. On weekends, city dwellers often go to nongjiale for recreation.</span>
          </div>

          <div class="instruction-row">
            <span>{to_ruby("大声朗读课文。")}</span>
            <span class="instruction-en">Read the text aloud.</span>
          </div>

          <div class="instruction-row">
            <span>{to_ruby("根据课文内容回答问题。")}</span>
            <span class="instruction-en">Answer the questions according to the text.</span>
          </div>
          <div class="qa-item">（1）{to_ruby("在北京，周末外出游玩，人们一般会去哪里？")}</div>
          <div class="qa-item">（2）{to_ruby("农家乐怎么样？")}</div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p100_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 8-8
          </div>
          {fmt_vocab_table(v_p100)}
          <div class="prop-box">
            <div style="font-size: 11px; font-weight: bold; color: #2e7d32; margin-bottom: 2px;">专有名词 Proper Noun</div>
            <div style="font-size: 12px;">② <b>故宫</b> Gùgōng <i>Palace Museum (in Beijing)</i></div>
          </div>
        </div>
      </div>

      <div class="page-footer">090</div>
    </div>
    """
    pages.append(p8_html)

    # =========================================================================
    # PAGE 9 / Textbook 091 (PDF 101)
    # =========================================================================
    p9_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第8课 该放松时就放松</span>
        <span class="hb-pinyin">Lesson 8 Relax when it's time to relax</span>
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("固定短语“有A有B”")}</div>
        <div class="gc-title-en">Set Phrase “有A有B”</div>
        <div class="gc-desc">
          固定短语“有A有B”中，A、B多是单音节形式，少数为双音节形式。A和B一般意义相关、相近或相对。例如：<br/>
          <span style="font-size: 11px; color: #718096;">In the set phrase “有A有B”, A and B are mostly monosyllabic, with only a few being disyllabic. In terms of meaning, A and B are generally related, similar, or opposite to each other. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("郊区有山有水，还有很多农家乐。")}</div>
        <div class="gc-example">（2）{to_ruby("超市里的苹果有大有小，有红有绿，看起来都非常好吃。")}</div>
        <div class="gc-example">（3）{to_ruby("春天，公园里到处都是人，有男有女，有大人有孩子，特别热闹。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("小花园里")}<span class="blank-line" style="min-width: 180px;"></span>，{to_ruby("非常漂亮。")}
      </div>
      <div class="qa-item">
        （2）{to_ruby("他们在一起")}<span class="blank-line" style="min-width: 180px;"></span>，{to_ruby("特别开心。")}
      </div>
      <div class="qa-item">
        （3）{to_ruby("每个人的生活都不是一直顺顺利利的，总是")}<span class="blank-line" style="min-width: 200px;"></span>。
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 12px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("综合练习")} <span class="sec-title-en">Comprehensive Exercises</span></div>
      <div class="instruction-row">
        <span>{to_ruby("选词填空。")}</span>
        <span class="instruction-en">Choose the proper words to fill in the blanks.</span>
      </div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 4px;">第一组 Group 1</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "戴"),
          ("B", "主意"),
          ("C", "乘坐"),
          ("D", "提醒"),
          ("E", "紧张")
        ])}
      </div>
      <div class="qa-item">（1）{to_ruby("从北京")}<span class="blank-line-short"></span>{to_ruby("高铁去上海，四五个小时就能到，特别快。")}</div>
      <div class="qa-item">（2）{to_ruby("下雨天妈妈总是")}<span class="blank-line-short"></span>{to_ruby("我，出门时别忘了带雨伞。")}</div>
      <div class="qa-item">（3）{to_ruby("夏天比较热，出汗多，所以我一般不")}<span class="blank-line-short"></span>{to_ruby("手表。")}</div>
      <div class="qa-item">（4）{to_ruby("他今天是第一次参加比赛，所以十分")}<span class="blank-line-short"></span>。</div>
      <div class="qa-item">（5）{to_ruby("大家正不知道怎么办时，小文想出了一个好")}<span class="blank-line-short"></span>，{to_ruby("这个难题马上就解决了。")}</div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 6px;">第二组 Group 2</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "风景"),
          ("B", "下降"),
          ("C", "否则"),
          ("D", "景点"),
          ("E", "实际上")
        ])}
      </div>
      <div class="qa-item">
        （6）A：{to_ruby("明天有什么安排？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("明天就安排了一个")}<span class="blank-line-short"></span>——{to_ruby("八达岭（Bādálǐng）长城。因为有些远，需要坐高铁去。")}
      </div>

      <div class="page-footer">091</div>
    </div>
    """
    pages.append(p9_html)

    # =========================================================================
    # PAGE 10 / Textbook 092 (PDF 102)
    # =========================================================================
    p10_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="qa-item">
        （7）A：{to_ruby("八达岭长城的")}<span class="blank-line-short"></span>{to_ruby("太美了，我很喜欢。你以前来过吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("来过，这是我第三次来了。")}
      </div>
      <div class="qa-item">
        （8）A：{to_ruby("你怎么了？感觉这段时间你的工作效率")}<span class="blank-line-short"></span>{to_ruby("了。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("可能是因为最近晚上睡不着，休息不好。")}
      </div>
      <div class="qa-item">
        （9）A：{to_ruby("这道菜看着不太好吃，我不想吃。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line-short"></span>{to_ruby("挺好吃的，你尝尝。")}
      </div>
      <div class="qa-item">
        （10）A：{to_ruby("我刚收到通知，今天下午要停水。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那咱们赶快多接点儿水，")}<span class="blank-line-short"></span>{to_ruby("做不了饭了。")}
      </div>

      <div class="instruction-row" style="margin-top: 10px;">
        <span>{to_ruby("选择合适的内容完成短文。")}</span>
        <span class="instruction-en">Choose the appropriate options to complete the passage.</span>
      </div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "累了就休息"),
          ("B", "这样效率才能更高"),
          ("C", "还经常感冒"),
          ("D", "中午也不按时吃饭")
        ])}
      </div>
      <div class="text-box" style="margin-bottom: 10px; line-height: 2.2;">
        {to_ruby("工作或学习时间长了就要休息一会儿，")}（ 1 ）<span class="blank-line-short"></span>。{to_ruby("我以前在学校读书时，很长一段时间里，除了上课，就是在图书馆学习，")}（ 2 ）<span class="blank-line-short"></span>。{to_ruby("结果是不仅学习效果不好，")}（ 3 ）<span class="blank-line-short"></span>。{to_ruby("后来，我开始注意锻炼身体，")}（ 4 ）<span class="blank-line-short"></span>，{to_ruby("学习效率也提高了。")}
      </div>

      <div class="instruction-row">
        <span>{to_ruby("看图，用词语造句。")}</span>
        <span class="instruction-en">Look at the pictures and write sentences using the given words.</span>
      </div>
      <div style="text-align: center; margin: 6px 0;">
        <img src="file:///{p102_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px;" />
      </div>
      <div style="display: flex; justify-content: space-around; font-size: 13px; font-weight: bold; color: #1b5e20; margin-bottom: 6px;">
        <span>（1）{to_ruby("市区")}</span>
        <span>（2）{to_ruby("景色")}</span>
        <span>（3）{to_ruby("交通")}</span>
      </div>
      <div class="qa-item">（1）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（2）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（3）<span class="blank-line" style="min-width: 90%;"></span></div>

      <div class="page-footer">092</div>
    </div>
    """
    pages.append(p10_html)

    # =========================================================================
    # PAGE 11 / Textbook 093 (PDF 103)
    # =========================================================================
    p11_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第8课 该放松时就放松</span>
        <span class="hb-pinyin">Lesson 8 Relax when it's time to relax</span>
      </div>

      <div class="sec-title">{to_ruby("任务活动")} <span class="sec-title-en">Task-Based Activities</span></div>

      <div class="task-box">
        <div class="task-title">👥 {to_ruby("小组讨论")} Group Discussion</div>
        <div class="task-desc">
          {to_ruby("三至五人一组，以“人应该不应该有压力”为题进行讨论。讨论后，由一个人代表小组说一说大家的观点。")}<br/>
          <span style="font-size: 11px; color: #718096;">Work in groups of three to five. Discuss the topic “Whether People Should Have Stress”. After the discussion, one representative from each group will share their views.</span>
        </div>
      </div>

      <div class="task-box">
        <div class="task-title">✍️ {to_ruby("写作")} Writing</div>
        <div class="task-desc">
          {to_ruby("你去过哪些地方游玩？请选择一个你印象最深的地方，介绍一下你是怎么去那里的，那里有什么样的风景，等等，不少于120字。")}<br/>
          <span style="font-size: 11px; color: #718096;">Which places have you visited for sightseeing? Please choose the place that impressed you the most and describe how you got there, what kind of scenery you saw, etc., with at least 120 characters.</span>
        </div>
        <div style="margin-top: 10px; border-bottom: 1px dashed #cbd5e1; height: 26px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 26px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 26px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 26px;"></div>
      </div>

      <div class="sec-title">{to_ruby("小语的彩蛋")} <span class="sec-title-en">Xiaoyu's Bonus Content 🎧 8-1</span></div>
      <div class="task-box" style="background: #fdfbf7; border-color: #fde68a;">
        <div style="font-size: 14.5px; font-weight: bold; color: #92400e; margin-bottom: 6px;">
          🇨🇳 {to_ruby("中国长城")} <span style="font-size: 12px; font-weight: normal; color: #b45309;">The Great Wall of China</span>
        </div>
        <div style="font-size: 12.8px; line-height: 2.1; color: #374151;">
          {to_ruby("长城是中国古代著名的军事防御工程，也是世界文化遗产之一。长城东起辽宁虎山，西至甘肃嘉峪关，总长超过两万公里。中国有句古话叫“不到长城非好汉”，意思是登上长城象征着战胜困难、坚强勇敢。每年都有来自世界各地的数百万游客前来参观长城，感受中华民族悠久的历史和灿烂的文化。")}
        </div>
      </div>

      <div class="page-footer">093</div>
    </div>
    """
    pages.append(p11_html)

    # =========================================================================
    # PAGE 12 / Textbook 094 (PDF 104)
    # =========================================================================
    p12_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("学习小结")} <span class="sec-title-en">Learning Summary</span></div>
      <div style="font-size: 12.5px; color: #4a5568; line-height: 1.6; margin-bottom: 10px;">
        {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于减压和放松的话题，你能表达了吗？请想一想，填写下边的表格：")}<br/>
        <span style="font-size: 11px; color: #718096;">How much did you learn in this lesson? How many words do you remember? Can you apply the language points from “Xiaoyu's Classroom”? Can you communicate effectively on the topic of stress relief and relaxation? Please reflect on these questions and complete the table below:</span>
      </div>

      <table class="summary-table">
        <thead>
          <tr>
            <th style="width: 52%;">{to_ruby("内容")} Content</th>
            <th>{to_ruby("没问题")}<br/><span style="font-size: 10.5px; font-weight: normal;">No Problem</span></th>
            <th>{to_ruby("还可以")}<br/><span style="font-size: 10.5px; font-weight: normal;">It's OK</span></th>
            <th>{to_ruby("需要努力")}<br/><span style="font-size: 10.5px; font-weight: normal;">Need to Improve</span></th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>
              {to_ruby("能使用本课“紧张、放松、游玩、加班、风景、提醒”等词语，谈论减压和放松的话题。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to use key vocabulary from this lesson, such as “紧张”, “放松”, “游玩”, “加班”, “风景”, and “提醒”, to discuss the topic of stress relief and relaxation.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能理解并运用“不管……，都/也……”、“……，否则……”、“跟……相比”、“有A有B”等语言点。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to understand and apply language points such as “不管……，都/也……”, “……，否则……”, “跟……相比”, and “有A有B”.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能向别人介绍减压放松的好地方。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to introduce good places for stress relief and relaxation to others.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
        </tbody>
      </table>

      <div style="text-align: right; margin-top: 40px; padding-right: 30px;">
        <img src="file:///{p21_xiaoyu_p}" style="height: 120px; width: auto;" />
      </div>

      <div class="page-footer">094</div>
    </div>
    """
    pages.append(p12_html)

    # Output full HTML
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 8 (Pages 083-094) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_08_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_08_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 8)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson8_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

def main():
    build_lesson_08()

if __name__ == "__main__":
    main()
