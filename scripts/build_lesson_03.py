# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 3 (Pages 33 to 44 / Textbook 023 to 034)
with full typography Ruby Pinyin annotations and exact textbook layout matching Lesson 1 and 2.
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
    "随着": [("随", "suí"), ("着", "zhe")],
    "看着": [("看", "kàn"), ("着", "zhe")],
    "长": [("长", "cháng")],
    "长大": [("长", "zhǎng"), ("大", "dà")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "一点儿": [("一", "yì"), ("点", "diǎnr")],
    "晚点儿": [("晚", "wǎn"), ("点", "diǎnr")],
    "有点儿": [("有", "yǒu"), ("点", "diǎnr")],
    "好好儿": [("好", "hǎo"), ("好", "hāo"), ("儿", "r")],
    "十字路口": [("十", "shí"), ("字", "zì"), ("路", "lù"), ("口", "kǒu")],
    "目的地": [("目", "mù"), ("的", "dì"), ("地", "dì")],
    "正好": [("正", "zhèng"), ("好", "hǎo")],
    "熟悉": [("熟", "shú"), ("悉", "xi")],
    "不仅": [("不", "bù"), ("仅", "jǐn")],
    "不光": [("不", "bù"), ("光", "guāng")],
    "下载": [("下", "xià"), ("载", "zǎi")],
    "进行": [("进", "jìn"), ("行", "xíng")],
    "支付": [("支", "zhī"), ("付", "fù")],
    "软件": [("软", "ruǎn"), ("件", "jiàn")],
    "扫码": [("扫", "sǎo"), ("码", "mǎ")],
    "结账": [("结", "jié"), ("账", "zhàng")],
    "购物": [("购", "gòu"), ("物", "wù")],
    "快递": [("快", "kuài"), ("递", "dì")],
    "快递员": [("快", "kuài"), ("递", "dì"), ("员", "yuán")],
    "微信": [("微", "wēi"), ("信", "xìn")],
    "支付宝": [("支", "zhī"), ("付", "fù"), ("宝", "bǎo")],
    "现金": [("现", "xiàn"), ("金", "jīn")],
    "网购": [("网", "wǎng"), ("购", "gòu")],
    "甚至": [("甚", "shèn"), ("至", "zhì")],
    "改变": [("改", "gǎi"), ("变", "biàn")],
    "手指": [("手", "shǒu"), ("指", "zhǐ")],
    "乱花钱": [("乱", "luàn"), ("花", "huā"), ("钱", "qián")],
    "提供": [("提", "tí"), ("供", "gōng")],
    "身份证": [("身", "shēn"), ("份", "fèn"), ("证", "zhèng")],
    "个人": [("个", "gè"), ("人", "rén")],
    "能否": [("能", "néng"), ("否", "fǒu")],
    "保护": [("保", "bǎo"), ("护", "hù")],
    "于是": [("于", "yú"), ("是", "shì")],
    "密码": [("密", "mì"), ("码", "mǎ")],
    "随便": [("随", "suí"), ("便", "biàn")],
    "技术": [("技", "jì"), ("术", "shù")],
    "法律": [("法", "fǎ"), ("律", "lǜ")],
    "手段": [("手", "shǒu"), ("段", "duàn")],
    "保证": [("保", "bǎo"), ("证", "zhèng")],
    "网络": [("网", "wǎng"), ("络", "luò")],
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
p33_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p33_photos.png")).replace("\\", "/")
p34_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p34_photo.png")).replace("\\", "/")
p36_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p36_photo.png")).replace("\\", "/")
p38_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p38_photo.png")).replace("\\", "/")
p40_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p40_photo.png")).replace("\\", "/")
p42_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p42_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p34 = [
    ("①", "十字路口", "shízìlùkǒu", "n.", "crossroads"),
    ("②", "直接", "zhíjiē", "adj./adv.", "direct; directly"),
    ("③", "转", "zhuǎn", "v.", "turn; change"),
    ("④", "正好", "zhènghǎo", "adv./adj.", "coincidentally; just right"),
    ("⑤", "熟悉", "shúxi", "v./adj.", "be familiar with"),
    ("⑥", "正", "zhèng", "adj.", "straight; upright"),
    ("⑦", "目的地", "mùdìdì", "n.", "destination"),
]

v_p36 = [
    ("⑧", "下载", "xiàzài", "v.", "download"),
    ("⑨", "进行", "jìnxíng", "v.", "carry out; conduct"),
    ("⑩", "支付", "zhīfù", "v.", "pay"),
    ("⑪", "软件", "ruǎnjiàn", "n.", "software; app"),
    ("⑫", "不仅", "bùjǐn", "conj.", "not only"),
    ("⑬", "扫码", "sǎomǎ", "v.", "scan the QR code"),
    ("⑭", "结账", "jiézhàng", "v.", "settle one's bill"),
    ("⑮", "购物", "gòuwù", "v.", "do shopping"),
    ("⑯", "订", "dìng", "v.", "order; book"),
    ("⑰", "快递", "kuàidì", "n.", "express delivery"),
]

v_p38 = [
    ("⑱", "现金", "xiànjīn", "n.", "cash"),
    ("⑲", "网购", "wǎnggòu", "v.", "shop online"),
    ("⑳", "寄", "jì", "v.", "send; post"),
    ("㉑", "等", "děng", "part.", "etc."),
    ("㉒", "货", "huò", "n.", "goods"),
    ("㉓", "甚至", "shènzhì", "conj.", "even"),
    ("㉔", "改变", "gǎibiàn", "v.", "change"),
    ("㉕", "手指", "shǒuzhǐ", "n.", "finger"),
    ("㉖", "乱", "luàn", "adv./adj.", "indiscriminately; messy"),
    ("㉗", "管", "guǎn", "v.", "control; manage"),
]

v_p40 = [
    ("㉘", "提供", "tígōng", "v.", "provide"),
    ("㉙", "身份证", "shēnfènzhèng", "n.", "ID card"),
    ("㉚", "个人", "gèrén", "n.", "individual; personal"),
    ("㉛", "能否", "néngfǒu", "v.", "whether or not"),
    ("㉜", "保护", "bǎohù", "v.", "protect"),
    ("㉝", "于是", "yúshì", "conj.", "so; thereupon"),
    ("㉞", "密码", "mìmǎ", "n.", "password"),
    ("㉟", "随便", "suíbiàn", "adj./adv.", "careless; as one pleases"),
    ("㊱", "技术", "jìshù", "n.", "technology"),
    ("㊲", "法律", "fǎlǜ", "n.", "law"),
    ("㊳", "手段", "shǒuduàn", "n.", "means; measure"),
    ("㊴", "保证", "bǎozhèng", "v./n.", "ensure; guarantee"),
    ("㊵", "网络", "wǎngluò", "n.", "network; internet"),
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

def build_page_33():
    # Textbook 023
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">Lesson 3</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 023</div>
        </div>

        <div class="lesson-banner">
            <div class="lb-num">LESSON 3</div>
            <div class="lb-title-zh">{to_ruby("第三课 手机扫一下")}</div>
            <div class="lb-title-en">Lesson 3 Just scan with your phone</div>
        </div>

        <div class="obj-card">
            <div class="obj-title">🎯 学习目标 OBJECTIVES</div>
            <div class="obj-item">• 能够听懂并交流下载App、网购、手机支付等话题。(Be able to understand and discuss topics such as downloading apps, shopping online, and making mobile payments.)</div>
            <div class="obj-item">• 能够口头或书面表达手机的各种用处。(Be able to describe various uses of mobile phones orally or in writing.)</div>
            <div class="obj-item">• 了解网络时代保护个人信息的做法。(Understand the practices for protecting personal information in the digital age.)</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">热身</span>
            <span class="en">Warm-up</span>
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px;">
            给下面的词语选择对应的图片。Match the words/phrases with the pictures.
        </div>

        <div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-bottom: 10px; font-size: 13px; text-align: center;">
            <div><span class="opt-letter">A</span> {to_ruby("法律")}</div>
            <div><span class="opt-letter">B</span> {to_ruby("扫码支付")}</div>
            <div><span class="opt-letter">C</span> {to_ruby("网购")}</div>
            <div><span class="opt-letter">D</span> {to_ruby("快递员")}</div>
            <div><span class="opt-letter">E</span> {to_ruby("管")}</div>
            <div><span class="opt-letter">F</span> {to_ruby("保护")}</div>
        </div>

        <div style="text-align: center; margin: 8px 0 14px 0;">
            <img src="{p33_photos_p}" style="max-width: 98%; max-height: 175px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 6px;">
            两人一组，根据实际情况互相问答。Work in pairs and ask each other questions based on real-life situations.
        </div>

        <div class="qa-item">
            （1）{to_ruby("你在网上购物吗？如果你网购，说说你是怎么进行网购的；如果你不网购，为什么？")}
        </div>
        <div class="qa-item">
            （2）{to_ruby("用手机时，你会怎样保护自己的信息？")}
        </div>

        <div class="page-footer">023</div>
    </div>
    """

def build_page_34():
    # Textbook 024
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
                <span class="audio-icon">🔊 3-1 · 3-2</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("一天，陈天中从学校出来迷路了，就向一位同学问路。")}</div>
            <div class="en">One day, after leaving school, Chen Tianzhong got lost and asked a fellow student for directions.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 3-1</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("陈天中到十字路口后，应该怎么走？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "向前走"), ("B", "向右转"), ("C", "向左转"), ("D", "向南走")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("为了找到目的地，同学建议陈天中：")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "坐地铁"), ("B", "买张地图"), ("C", "用手机地图"), ("D", "问出租车司机")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p34_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 6px; font-weight: 500;">
                朗读对话。Read the dialogue.
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("请问，花园小区怎么走？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同学")}：</span>
                <span class="dia-txt">{to_ruby("你往前走，到十字路口不要过马路，直接右转就到小区门口了。正好我也去那边，一起走吧。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("好的。我刚来中国，不熟悉路。北京真是太大了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同学")}：</span>
                <span class="dia-txt">{to_ruby("北京大是大，不过这边的路基本上都是正南正北、正东正西的，很好找。你也可以用手机地图，很容易就能找到目的地。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("嗯，不过很多中文地名我还不认识。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同学")}：</span>
                <span class="dia-txt">{to_ruby("没关系，你很快就会熟悉的。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 3-2</span>
            </div>
            {fmt_vocab_table(v_p34, cols=2)}
        </div>

        <div class="page-footer">024</div>
    </div>
    """

def build_page_35():
    # Textbook 025
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("手机扫一下")}</span>
                <span class="hb-pinyin">· Lesson 3</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 025</div>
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
            (1) {to_ruby("陈天中为什么找不到花园小区了？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("陈天中为什么没用手机地图？")}
        </div>

        <div class="section-h2" style="margin-top: 8px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 8px 12px; font-size: 12.5px; line-height: 2.2; margin-bottom: 12px;">
            {to_ruby("陈天中从学校出来，不知道怎么去……，就向一位同学问路。同学告诉他，先往前走，到十字路口，直接右转就到。正好同学……，就和他……。陈天中说，还……。同学告诉他，北京的路基本上都是……，很好找。他也可以用……，很容易就能……。不过，很多……陈天中还……。同学说，他很快就会……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 1</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 转折复句“……X是X，就是/不过……”</div>
            <div class="g-explain">
                该复句里的“X是X”是固定格式，表示肯定某种情况或属性，后边用“就是、不过”等词语表示转折或补充说明，指出前一小句的内容有局限性。<br>
                <span style="font-size: 11px; color: #718096;">
                    "X是X" is a fixed pattern indicating affirmation of a certain situation or attribute, followed by words like "就是" or "不过" to show a transition or limitation in meaning.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("北京大是大，不过这边的路基本上都是正南正北、正东正西的，很好找。")}</div>
                <div class="g-ex-item">（2）{to_ruby("这个房子便宜是便宜，就是离我的公司太远了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("我们想是想了，就是没想出更好的办法。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("你们那里凉快了吧？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 100px;"></span>，{to_ruby("不过夏天还没结束，过几天又会热起来了。")}
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("网购真是太方便了！")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("方便是方便，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("你们的作业写完了吗？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
            </div>
        </div>

        <div class="page-footer">025</div>
    </div>
    """

def build_page_36():
    # Textbook 026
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
                <span class="audio-icon">🔊 3-3 · 3-4</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("中午下课后，白家月和陈天中在学校食堂相遇，两人边吃饭边聊天儿。")}</div>
            <div class="en">After class at noon, Bai Jiayue and Chen Tianzhong met in the school canteen and chatted while eating.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 3-3</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("李文帮陈天中下载了什么软件？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "快递软件"), ("B", "网购软件"), ("C", "中国银行软件"), ("D", "微信和支付宝")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("陈天中为什么着急回去？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "要上课了"), ("B", "李文找他"), ("C", "快递员快到了"), ("D", "网购的手机到了")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p36_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("前两天和李文喝咖啡时，他帮我下载了微信和支付宝，教我认识里边的汉字，还教我用手机进行支付。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("他也教了我怎么用这两个软件。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("现在我不仅会扫码结账，还会用手机在网上购物了。昨天我就在网上订了一台电脑，今天下午一点送到。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("学会了这些，我们在中国生活真是方便了不少。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("对。快递员要到了，我得马上回去！家月，明天见！")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("好的，天中，再见。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 3-4</span>
            </div>
            {fmt_vocab_table(v_p36, cols=2)}
        </div>

        <div class="page-footer">026</div>
    </div>
    """

def build_page_37():
    # Textbook 027
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("手机扫一下")}</span>
                <span class="hb-pinyin">· Lesson 3</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 027</div>
        </div>

        <div style="background: #f7fafc; border: 1px solid #edf2f7; border-radius: 4px; padding: 6px 12px; margin-bottom: 10px; display: flex; gap: 24px; align-items: center;">
            <div style="font-size: 11.5px; font-weight: bold; color: #4a5568;">专有名词 Proper Nouns</div>
            <div style="font-size: 12.2px;">{to_ruby("微信")} <span style="color: #2e7d32; font-weight: 500;">Wēixìn</span> <span style="color: #718096; font-size: 11px;">WeChat</span></div>
            <div style="font-size: 12.2px;">{to_ruby("支付宝")} <span style="color: #2e7d32; font-weight: 500;">Zhìfùbǎo</span> <span style="color: #718096; font-size: 11px;">Alipay</span></div>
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
            (1) {to_ruby("前几天李文帮陈天中做什么了？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("陈天中现在会用手机做什么了？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 10px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 2</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 递进复句“……不仅/不光……，还/而且……”</div>
            <div class="g-explain">
                “不仅/不光（bùguāng, not only）……，还/而且……”表示递进关系。后一分句是前一分句的延伸或补充，表示语意更进一步。本课学习由一个主语构成的复句：主语 + 不仅/不光……，还/而且……。<br>
                <span style="font-size: 11px; color: #718096;">
                    "不仅/不光……，还/而且……" indicates a progressive relationship, where the second clause extends the meaning further. Pattern: Subject + 不仅/不光……，还/而且…….
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("现在我不仅会扫码结账，还会用手机在网上购物了。")}</div>
                <div class="g-ex-item">（2）{to_ruby("王老师不光教我们说中文，而且带我们了解中国文化。")}</div>
                <div class="g-ex-item">（3）{to_ruby("现在很多书店不仅卖书，还卖咖啡和奶茶。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("她中文怎么说得这么好了？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("她不仅每天认真听课，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("你妹妹一年前就开始学唱中文歌，现在已经会唱了吧？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("她")}<span class="p-blank" style="min-width: 100px;"></span>，{to_ruby("而且唱得很好。")}
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("你们都去看了这个电影，觉得怎么样？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
            </div>
        </div>

        <div class="page-footer">027</div>
    </div>
    """

def build_page_38():
    # Textbook 028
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
                <span class="audio-icon">🔊 3-5 · 3-6</span>
            </div>
        </div>

        <div class="setting-box">
            <div style="font-weight: bold; color: #2e7d32;">{to_ruby("生活新体验")}</div>
            <div class="en">New Life Experiences</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 3-5</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("白家月和陈天中发现中国人在饭馆吃饭有什么习惯？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "用现金结账"), ("B", "用手机支付"), ("C", "喜欢用筷子"), ("D", "吃完饭再结账")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("根据课文，留学生网购时会担心什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "乱花钱"), ("B", "价格高"), ("C", "送货太慢"), ("D", "银行卡会丢")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p38_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="article-p">
            {to_ruby("白家月和陈天中刚到北京时就发现，中国人在饭馆或超市结账时，几乎都用手机支付，只有他们用现金结账。")}
        </div>
        <div class="article-p">
            {to_ruby("在李文的帮助下，白家月和陈天中也都学会了用手机支付、网购、寄快递等等。在中国网购，不仅选择多、价格不高，而且送货很快，很多留学生甚至改变了自己的购物习惯。不过，由于网购太方便了，动动手指就能买到想要的东西，他们也开始担心自己在网购时会乱花钱。怎么才能管住自己不乱花钱呢？")}
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 8px; font-size: 11.2px; color: #166534; margin: 4px 0 6px 0;">
            💡 <b>小语助力 Xiaoyu's Tip:</b> “等”也可以叠用，即“等等”。("等" can also be reduplicated as "等等".)
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 3-6</span>
            </div>
            {fmt_vocab_table(v_p38, cols=2)}
        </div>

        <div class="page-footer">028</div>
    </div>
    """

def build_page_39():
    # Textbook 029
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("手机扫一下")}</span>
                <span class="hb-pinyin">· Lesson 3</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 029</div>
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
            (1) {to_ruby("白家月和陈天中学会用手机做什么了？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("留学生为什么也喜欢网购？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("白家月和陈天中就发现，中国人在……结账时，几乎都……，只有他们……。后来，在……帮助下，他们也都学会了……、网购、寄快递等等。在中国网购，不仅……、价格不高，而且……，很多留学生甚至改变了……。不过，由于网购……，动动手指就能……，他们也开始担心自己在网购时……。怎么才能……？")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 3</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 连词“甚至”</div>
            <div class="g-explain">
                连词“甚至”强调某种情况更突出，超出常规预期。<br>
                <span style="font-size: 11px; color: #718096;">
                    The conjunction "甚至" emphasizes that a certain situation is especially prominent or exceeds normal expectations.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("在中国网购，不仅选择多、价格不高，而且送货很快，很多留学生甚至改变了自己的购物习惯。")}</div>
                <div class="g-ex-item">（2）{to_ruby("高铁速度真快，甚至还没看清楚，它就已经开过去了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("这个小区真不错，有小花园、球场，甚至还有一个超市。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）<span class="p-blank" style="min-width: 140px;"></span>，{to_ruby("上午寄出下午就收到了。（快递）")}
                </div>
                <div class="p-item">
                    （2）{to_ruby("这家咖啡店很有名，")}<span class="p-blank" style="min-width: 140px;"></span>。（名人）
                </div>
                <div class="p-item">
                    （3）{to_ruby("他太了解我了，")}<span class="p-blank" style="min-width: 100px;"></span>{to_ruby("他就知道我想做什么。（说话）")}
                </div>
            </div>
        </div>

        <div class="page-footer">029</div>
    </div>
    """

def build_page_40():
    # Textbook 030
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
                <span class="audio-icon">🔊 3-7 · 3-8</span>
            </div>
        </div>

        <div class="setting-box">
            <div style="font-weight: bold; color: #2e7d32;">{to_ruby("用手机时如何保护个人信息")}</div>
            <div class="en">How to Protect Personal Information When Using Mobile Phones</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    快速阅读短文，选择正确答案。Read the passage quickly and choose the correct answer. <span class="audio-icon">🔊 3-7</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("网上购物或者订票时，经常需要提供哪些信息？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "身份证号"), ("B", "个人姓名"), ("C", "手机号码"), ("D", "以上都需要")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("下列哪项不是课文中的建议？")} ( &nbsp; )
                </div>
                <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                    {fmt_options([("A", "不发自己的车票信息"), ("B", "不随便告诉别人密码"), ("C", "不在咖啡馆收发邮件"), ("D", "不发自己的机票信息")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p40_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="article-p">
            {to_ruby("网上购物或者订票时，我们经常需要提供姓名、手机号、身份证号等个人信息。在提供这些信息时，我们也会担心：我的个人信息能否得到保护？于是，有人在网上说出了自己的担心，很快就有人给出了一些建议。比如，别把密码随便告诉别人，不在网上发自己的车票、机票信息……")}
        </div>
        <div class="article-p">
            {to_ruby("现在，很多国家也通过技术、法律等手段来保证个人信息安全。比如中国的网络安全法、个人信息保护法等就很好地保护了人们的个人信息。")}
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 3-8</span>
            </div>
            {fmt_vocab_table(v_p40, cols=2)}
        </div>

        <div class="page-footer">030</div>
    </div>
    """

def build_page_41():
    # Textbook 031
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("手机扫一下")}</span>
                <span class="hb-pinyin">· Lesson 3</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 031</div>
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
            (1) {to_ruby("人们为什么会担心个人信息安全问题？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("国家会通过什么手段来保证个人信息安全？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 4</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 承接复句“……，于是……”</div>
            <div class="g-explain">
                两个分句按顺序描述连续动作或事件，“于是”用在后一分句的开头。两个分句之间存在先后关系，逻辑上有承接关系。<br>
                <span style="font-size: 11px; color: #718096;">
                    Two clauses describe consecutive actions or events, with "于是" (thereupon, so) placed at the beginning of the second clause to show sequential succession.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("在提供这些信息时，我们也会担心：我的个人信息能否得到保护？于是，有人在网上说出了自己的担心。")}</div>
                <div class="g-ex-item">（2）{to_ruby("她从小就想当医生，于是上大学时就选择了学医。")}</div>
                <div class="g-ex-item">（3）{to_ruby("最近总感冒，于是他决定病好后就开始锻炼身体。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("弟弟找到了一个新工作，但离家远，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）{to_ruby("我昨天一天都在看书，很累，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）{to_ruby("大家都不说话，")}<span class="p-blank" style="min-width: 140px;"></span>。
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
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("结账")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("于是")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("转")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("寄")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("正好")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            （1）{to_ruby("丽丽去快递站拿快递时，又")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("了一个快递。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （2）{to_ruby("从这儿走到十字路口，再向左")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("，就是超市了。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （3）{to_ruby("在十字路口等了半个小时，他们也没来，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("我就一个人去图书馆了。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （4）{to_ruby("在商场购物的时候，我喜欢用信用卡")}<span class="p-blank" style="min-width: 60px;"></span>。
        </div>

        <div class="page-footer">031</div>
    </div>
    """

def build_page_42():
    # Textbook 032
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div class="qa-item" style="margin-bottom: 6px;">
            （5）{to_ruby("我们到电影院的时候，电影")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("开始了。")}
        </div>

        <div style="display: flex; gap: 14px; margin-top: 6px; margin-bottom: 4px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("保证")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("现金")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("购物")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("提供")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("技术")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （6）A：{to_ruby("我用")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("结账可以吗？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("当然，这些一共125块。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （7）A：{to_ruby("这个工作要求对网络")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("很了解，你可以吗？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没问题，我做这方面的工作已经有五年了。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （8）A：{to_ruby("你们能")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("这些货下午就送到吗？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("您放心，我们有“闪送”服务，下午两点前就能送到。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （9）A：{to_ruby("这个商场特别漂亮，在这里")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("很舒服。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，周末过来走走、看看，累了还可以坐下来喝喝咖啡或者茶。")}
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            （10）A：{to_ruby("您好，办入住需要您")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("身份证和手机号后四位。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，这是我的身份证，手机号后四位是5063。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            选择合适的内容完成短文。Choose the appropriate options to complete the passage.
        </div>

        <div style="display: flex; gap: 8px; margin-bottom: 6px; background: #f7fafc; padding: 4px 8px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 11.2px; justify-content: space-around;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("马上给她提供帮助")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("爱丽觉得太方便了")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("第一次点外卖时")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("爱丽刚来北京留学时")}</span>
        </div>

        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.2; margin-bottom: 8px;">
            {to_ruby("在中国，用手机支付、网购和寄快递都很方便，所以很多人觉得自己快要离不开手机了。")}<span class="p-blank" style="min-width: 80px;"></span>{to_ruby("还不会用中国人常用的手机App，她很着急。她的中国朋友知道后，")}<span class="p-blank" style="min-width: 80px;"></span>{to_ruby("，教她怎么用，她很快就学会用手机支付和网购了。")}<span class="p-blank" style="min-width: 80px;"></span>{to_ruby("不到40分钟，外卖员就把饭送来了，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("现在，她几乎每天都用手机点外卖或网购。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            看图，用词语造句。Look at the pictures and write sentences using the given words.
        </div>

        <div style="display: flex; justify-content: space-around; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #2e7d32;">
            <div>（1）{to_ruby("结账")}</div>
            <div>（2）{to_ruby("密码")}</div>
            <div>（3）{to_ruby("身份证")}</div>
        </div>

        <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p42_photos_p}" style="max-width: 95%; max-height: 85px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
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

        <div class="page-footer">032</div>
    </div>
    """

def build_page_43():
    # Textbook 033
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("手机扫一下")}</span>
                <span class="hb-pinyin">· Lesson 3</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 033</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">任务活动</span>
            <span class="en">Task-Based Activities</span>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #166534; font-size: 12.5px; margin-bottom: 4px;">
                小组辩论 Group Debate
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #1e293b; margin-bottom: 4px;">
                {to_ruby("以“手机带来的好处多还是问题多”为题，分正方组和反方组进行辩论，一位同学主持辩论，并公布辩论结果。")}
            </div>
            <div style="font-size: 10.8px; color: #64748b; line-height: 1.4; margin-bottom: 6px;">
                Hold a debate on the topic "Do Mobile Phones Bring More Benefits or Problems" with a pro side and a con side. One student will moderate the debate and announce the result.
            </div>
            <div style="font-size: 11.5px; line-height: 1.8; color: #334155; background: white; padding: 6px 10px; border-radius: 4px; border: 1px dashed #86efac;">
                <b>提示（Tips）：</b><br>
                <b>正方（Pro side）：</b>{to_ruby("手机带来的好处多，因为用手机可以购物，可以结账……")}<br>
                <b>反方（Con side）：</b>{to_ruby("手机带来的问题多，因为手机上的信息太多，看多了，很浪费时间……")}
            </div>
        </div>

        <div style="background: #fffaf0; border: 1px solid #feebc8; border-radius: 6px; padding: 10px 14px; margin-bottom: 14px;">
            <div style="font-weight: bold; color: #c05621; font-size: 13px; margin-bottom: 4px;">
                写作 Writing
            </div>
            <div style="font-size: 12.5px; line-height: 2.1; color: #2d3748; margin-bottom: 4px;">
                {to_ruby("生活中手机有很多用处。比如，在中国，可以用手机扫码支付，还可以点外卖、网购等。请写一篇短文，介绍一下你会用手机做什么，不少于120字。")}
            </div>
            <div style="font-size: 11px; color: #718096; line-height: 1.4; margin-bottom: 8px;">
                In our daily life, mobile phones have many uses. For example, in China, people can use their phones to make payments by scanning QR codes, order takeout, shop online, and so on. Please write a short passage to describe what you use your mobile phone for, with at least 120 characters.
            </div>
            <div style="height: 100px; border: 1px dashed #cbd5e0; background: white; border-radius: 4px; padding: 8px; font-size: 11px; color: #a0aec0;">
                （请在此处写下你的短文…… Write your short passage here...）
            </div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">学习小结</span>
            <span class="en">Learning Summary</span>
        </div>

        <div style="font-size: 12px; color: #4a5568; line-height: 1.5; margin-bottom: 6px;">
            {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于手机支付、网购等话题，你能表达了吗？请想一想，填写下页表格：")}<br>
            <span style="font-size: 10.8px; color: #718096;">
                How much did you learn in this lesson? How many words do you remember? Can you use the language points from "Xiaoyu Classroom"? Can you express yourself on topics such as mobile payments and online shopping? Please reflect on these questions and complete the table on the next page:
            </span>
        </div>

        <div class="page-footer">033</div>
    </div>
    """

def build_page_44():
    # Textbook 034
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <table class="summary-table" style="margin-top: 14px;">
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
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能使用本课“支付、扫码、结账、订、快递、网购”等词语，谈论手机支付、网购等话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to use key vocabulary from this lesson, such as “支付”, “扫码”, “结账”, “订”, “快递”, and “网购”, to discuss topics such as mobile payments and online shopping.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能理解并运用“……X是X，就是/不过……”“不仅/不光……，还/而且……”“甚至”“……，于是……”等语言点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to understand and apply language points such as “……X是X，就是/不过……”, “不仅/不光……，还/而且……”, “甚至”, and “……，于是……”.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能表达使用手机时如何保护个人信息的想法。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to express your views on how to protect personal information when using a mobile phone.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
            </tbody>
        </table>

        <div style="display: flex; justify-content: flex-end; margin-top: 30px; margin-right: 20px;">
            <img src="{p21_xiaoyu_p}" style="height: 75px; opacity: 0.9;">
        </div>

        <div class="page-footer">034</div>
    </div>
    """

def main():
    pages = [
        build_page_33(),
        build_page_34(),
        build_page_35(),
        build_page_36(),
        build_page_37(),
        build_page_38(),
        build_page_39(),
        build_page_40(),
        build_page_41(),
        build_page_42(),
        build_page_43(),
        build_page_44(),
    ]

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 3 (Pages 023-034) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_03_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_03_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 3)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson3_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
