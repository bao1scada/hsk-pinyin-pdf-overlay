# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 19 (Pages 113 to 124 / Textbook 099 to 110)
with full typography Ruby Pinyin annotations and exact textbook layout.
"""
import os
import re
import subprocess
import pymupdf
import pypinyin

WORK_DIR = r"D:\Antigravitypj\hsk_pinyin\work_4b"
OUT_DIR = r"D:\Antigravitypj\hsk_pinyin\out"
CROPS_DIR = r"D:\Antigravitypj\hsk_pinyin\work_4b\crops"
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
    "觉得": [("觉", "jué"), ("得", "de")],
    "一点儿": [("一", "yì"), ("点", "diǎnr")],
    "聊天儿": [("聊", "liáo"), ("天", "tiānr")],
    "国家大剧院": [("国", "guó"), ("家", "jiā"), ("大", "dà"), ("剧", "jù"), ("院", "yuàn")],
    "京剧": [("京", "jīng"), ("剧", "jù")],
    "梅兰芳": [("梅", "méi"), ("兰", "lán"), ("芳", "fāng")],
    "马可·波罗": [("马", "mǎ"), ("可", "kě"), ("·", "·"), ("波", "bō"), ("罗", "luó")],
    "意大利": [("意", "yì"), ("大", "dà"), ("利", "lì")],
    "他们都很棒": [("他", "tā"), ("们", "men"), ("都", "dōu"), ("很", "hěn"), ("棒", "bàng")],
    "差不多": [("差", "chà"), ("不", "bu"), ("多", "duō")],
    "话剧": [("话", "huà"), ("剧", "jù")],
    "艺术": [("艺", "yì"), ("术", "shù")],
    "内心": [("内", "nèi"), ("心", "xīn")],
    "自信": [("自", "zì"), ("信", "xìn")],
    "少年": [("少", "shào"), ("年", "nián")],
    "歌手": [("歌", "gē"), ("手", "shǒu")],
    "歌声": [("歌", "gē"), ("声", "shēng")],
    "度假": [("度", "dù"), ("假", "jià")],
    "演员": [("演", "yǎn"), ("员", "yuán")],
    "演唱": [("演", "yǎn"), ("唱", "chàng")],
    "观众": [("观", "guān"), ("众", "zhòng")],
    "功课": [("功", "gōng"), ("课", "kè")],
    "转发": [("转", "zhuǎn"), ("发", "fā")],
    "入口": [("入", "rù"), ("口", "kǒu")],
    "期待": [("期", "qī"), ("待", "dài")],
    "鼓掌": [("鼓", "gǔ"), ("掌", "zhǎng")],
    "邀请": [("邀", "yāo"), ("请", "qǐng")],
    "庆祝": [("庆", "qìng"), ("祝", "zhù")],
    "点头": [("点", "diǎn"), ("头", "tóu")],
    "作品": [("作", "zuò"), ("品", "pǐn")],
    "作者": [("作", "zuò"), ("者", "zhě")],
    "世纪": [("世", "shì"), ("纪", "jì")],
    "读者": [("读", "dú"), ("者", "zhě")],
    "作家": [("作", "zuò"), ("家", "jiā")],
    "文章": [("文", "wén"), ("章", "zhāng")],
    "整理": [("整", "zhěng"), ("理", "lǐ")],
    "文字": [("文", "wén"), ("字", "zì")],
    "图片": [("图", "tú"), ("片", "piàn")],
    "报考": [("报", "bào"), ("考", "kǎo")],
    "文学": [("文", "wén"), ("学", "xué")],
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

# Asset paths for Lesson 19
p113_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p113_photos.png")).replace("\\", "/")
p114_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p114_photo.png")).replace("\\", "/")
p116_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p116_photo.png")).replace("\\", "/")
p118_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p118_photo.png")).replace("\\", "/")
p120_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p120_photo.png")).replace("\\", "/")
p123_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p123_photos.png")).replace("\\", "/")

# Vocab lists
v_p114 = [
    ("①", "话剧", "huàjù", "n.", "stage play"),
    ("②", "排", "pái", "v.", "rehearse"),
    ("③", "艺术", "yìshù", "n.", "art"),
    ("④", "内心", "nèixīn", "n.", "heart; inner mind"),
    ("⑤", "自信", "zìxìn", "adj./n.", "confident; self-confidence"),
    ("⑥", "少年", "shàonián", "n.", "teenager; young man"),
    ("⑦", "歌手", "gēshǒu", "n.", "singer"),
    ("⑧", "歌声", "gēshēng", "n.", "singing (voice)"),
]

v_p117 = [
    ("⑨", "度假", "dùjià", "v.", "go on holiday"),
    ("⑩", "演员", "yǎnyuán", "n.", "performer; actor/actress"),
    ("⑪", "演唱", "yǎnchàng", "v.", "sing (in performance)"),
    ("⑫", "留下", "liúxià", "v.", "leave; retain"),
    ("⑬", "青年", "qīngnián", "n.", "youth; young people"),
    ("⑭", "观众", "guānzhòng", "n.", "audience"),
    ("⑮", "功课", "gōngkè", "n.", "preparation; schoolwork"),
    ("⑯", "转发", "zhuǎnfā", "v.", "forward; repost"),
    ("⑰", "入口", "rùkǒu", "n.", "entrance"),
]

v_p119 = [
    ("⑱", "入", "rù", "v.", "go into; enter"),
    ("⑲", "指", "zhǐ", "v.", "point at"),
    ("⑳", "功夫", "gōngfu", "n.", "skill; workmanship"),
    ("㉑", "获奖", "huòjiǎng", "v.", "win a prize"),
    ("㉒", "奖", "jiǎng", "n.", "award; prize"),
    ("㉓", "期待", "qīdài", "v.", "look forward to"),
    ("㉔", "鼓掌", "gǔzhǎng", "v.", "clap one's hands"),
    ("㉕", "邀请", "yāoqǐng", "v.", "invite"),
    ("㉖", "庆祝", "qìngzhù", "v.", "celebrate"),
    ("㉗", "点头", "diǎntóu", "v.", "nod (one's head)"),
]

v_p121 = [
    ("㉘", "作品", "zuòpǐn", "n.", "work (of literature/art)"),
    ("㉙", "作者", "zuòzhě", "n.", "author"),
    ("㉚", "世纪", "shìjì", "n.", "century"),
    ("㉛", "读者", "dúzhě", "n.", "reader"),
    ("㉜", "作家", "zuòjiā", "n.", "writer"),
    ("㉝", "版", "bǎn", "n.", "edition"),
    ("㉞", "文章", "wénzhāng", "n.", "essay; article"),
    ("㉟", "全部", "quánbù", "n.", "all; whole"),
    ("㊱", "整理", "zhěnglǐ", "v.", "sort out; organize"),
    ("㊲", "文字", "wénzì", "n.", "writing; text"),
    ("㊳", "图片", "túpiàn", "n.", "picture; image"),
    ("㊴", "报考", "bàokǎo", "v.", "enter exam for"),
    ("㊵", "文学", "wénxué", "n.", "literature"),
]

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
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 1px;
    text-transform: uppercase;
    opacity: 0.9;
    margin-bottom: 4px;
  }
  .lb-title-zh {
    font-size: 26px;
    font-weight: bold;
    letter-spacing: 2px;
  }
  .lb-title-en {
    font-size: 14px;
    font-style: italic;
    opacity: 0.9;
    margin-top: 4px;
  }

  .objectives-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 4px solid #2e7d32;
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 14px;
  }
  .obj-title {
    font-weight: bold;
    color: #2e7d32;
    font-size: 13.5px;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .obj-item {
    font-size: 12px;
    line-height: 1.55;
    margin-bottom: 6px;
    color: #2d3748;
  }
  .obj-item:last-child { margin-bottom: 0; }
  .obj-item .en {
    color: #718096;
    display: block;
    margin-top: 1px;
    font-size: 11px;
  }

  .sec-heading {
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 12px 0 8px 0;
    font-weight: bold;
    color: #2e7d32;
    font-size: 14.5px;
  }
  .sec-badge {
    background: #2e7d32;
    color: white;
    padding: 2px 7px;
    border-radius: 4px;
    font-size: 12px;
  }

  .warmup-box {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 12px;
    margin-bottom: 12px;
    background: #fafafa;
  }
  .warmup-sub {
    font-weight: bold;
    color: #2d3748;
    margin-bottom: 6px;
    font-size: 13px;
  }
  .warmup-sub-en {
    font-weight: normal;
    color: #718096;
    font-size: 11.5px;
    margin-left: 4px;
  }

  .listen-box {
    background: #f1f8e9;
    border: 1px solid #c5e1a5;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 12px;
    font-size: 12.2px;
  }
  .listen-header {
    font-weight: bold;
    color: #33691e;
    margin-bottom: 4px;
  }
  .listen-q {
    margin: 4px 0;
  }
  .listen-opts {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 4px;
    margin-left: 12px;
    color: #374151;
  }

  .text-container {
    display: flex;
    gap: 14px;
    margin-bottom: 12px;
  }
  .text-body {
    flex: 1.35;
  }
  .text-sidebar {
    flex: 0.95;
    background: #fdfbf7;
    border: 1px solid #f0e6d2;
    border-radius: 6px;
    padding: 8px 10px;
  }

  .dialogue-turn {
    margin-bottom: 8px;
    line-height: 2.1;
    font-size: 13px;
  }
  .d-role {
    font-weight: bold;
    color: #2e7d32;
    margin-right: 4px;
    display: inline-block;
  }

  .prose-text {
    line-height: 2.15;
    font-size: 13.2px;
    text-indent: 2em;
    margin-bottom: 8px;
  }

  .vocab-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.5px;
    line-height: 1.35;
  }
  .vocab-table td {
    padding: 3px 2px;
    vertical-align: top;
  }
  .v-num { width: 14px; color: #2e7d32; font-weight: bold; }
  .v-han { font-weight: bold; color: #1a202c; white-space: nowrap; }
  .v-py { color: #4a5568; white-space: nowrap; }
  .v-pos { color: #718096; font-style: italic; white-space: nowrap; }
  .v-eng { color: #4b5563; font-size: 10.8px; }
  .v-divider { width: 10px; border-left: 1px dashed #cbd5e0; }

  .classroom-card {
    background: #f9fbf9;
    border: 1px solid #d4ecd5;
    border-radius: 6px;
    padding: 10px 12px;
    margin-top: 10px;
    margin-bottom: 8px;
  }
  .cr-title {
    font-weight: bold;
    color: #1b5e20;
    font-size: 13.5px;
    margin-bottom: 4px;
  }
  .cr-desc {
    font-size: 11.8px;
    line-height: 1.5;
    color: #374151;
    margin-bottom: 6px;
  }
  .cr-example {
    font-size: 12.5px;
    line-height: 2.0;
    margin: 3px 0;
    padding-left: 10px;
    border-left: 2px solid #81c784;
  }

  .ex-block {
    margin-bottom: 12px;
  }
  .ex-num {
    font-weight: bold;
    color: #2e7d32;
    margin-bottom: 4px;
    font-size: 12.8px;
  }
  .word-bank {
    background: #f0fdf4;
    border: 1px dashed #86efac;
    padding: 6px 12px;
    border-radius: 6px;
    margin: 6px 0 10px 0;
    text-align: center;
    font-size: 12.5px;
    color: #166534;
  }
  .fill-item {
    margin: 6px 0;
    line-height: 2.0;
    font-size: 12.8px;
  }
  .blank {
    display: inline-block;
    border-bottom: 1px solid #1a202c;
    min-width: 70px;
    height: 18px;
    margin: 0 4px;
    vertical-align: bottom;
  }

  .sum-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.8px;
    margin-top: 10px;
  }
  .sum-table th {
    background: #e8f5e9;
    color: #1b5e20;
    border: 1px solid #c8e6c9;
    padding: 8px 6px;
    text-align: center;
  }
  .sum-table td {
    border: 1px solid #e0e0e0;
    padding: 8px 8px;
    vertical-align: middle;
  }
  .st-content { width: 55%; font-size: 11.8px; line-height: 1.55; }
  .st-opt { width: 15%; text-align: center; color: #4a5568; }
"""

def page_099_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第19课 他们都很棒")}</div>
        <div class="hb-pinyin">Dì-19 Kè Tāmen Dōu Hěn Bàng</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 19</div>
        <div class="lb-title-zh">{to_ruby("他们都很棒")}</div>
        <div class="lb-title-en">They were all fantastic</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流文学、艺术方面的话题。")}
          <span class="en">Be able to understand and discuss topics related to literature and art.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面介绍一部作品或一种艺术形式。")}
          <span class="en">Be able to introduce a creative work or an art form orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解中国传统文化精粹之一——京剧。")}
          <span class="en">Learn about Peking Opera, a cornerstone of traditional Chinese culture.</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">热身</span>
        <span>{to_ruby("热身 Warm-Up")}</span>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          1. {to_ruby("给下面的词语选择对应的图片。")}
          <span class="warmup-sub-en">Match the words with the pictures.</span>
        </div>
        <div style="text-align: center; margin: 6px 0;">
          <img src="{p113_photos_p}" style="width: 96%; max-height: 180px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.5px; margin-top: 6px;">
          <span>A {to_ruby("获奖")} (huòjiǎng)</span>
          <span>B {to_ruby("庆祝")} (qìngzhù)</span>
          <span>C {to_ruby("少年")} (shàonián)</span>
          <span>D {to_ruby("入口")} (rùkǒu)</span>
          <span>E {to_ruby("歌手")} (gēshǒu)</span>
          <span>F {to_ruby("图片")} (túpiàn)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.5px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你过生日时会怎么庆祝？")}</div>
          <div>(2) {to_ruby("你平时喜欢看什么书或艺术表演？为什么？")}</div>
        </div>
      </div>

      <div class="page-footer">099</div>
    </div>
    """

def page_100_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第19课</span> • <span>他们都很棒</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px; font-style: italic;">
        {to_ruby("在家里，王一雪和刘小雪谈小雪学校艺术节节目排练情况。")}<br>
        <span style="font-size: 11px; color: #718096;">At home, Wang Yixue and Liu Xiaoxue were talking about the rehearsals for Xiaoxue's school arts festival.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 19-1</div>
        <div class="listen-q">
          (1) {to_ruby("小雪和同学们的话剧排得怎么样了？")}
          <div class="listen-opts">
            <div>A {to_ruby("排好了")}</div>
            <div>B {to_ruby("还差很多")}</div>
            <div>C {to_ruby("还没开始排")}</div>
            <div>D {to_ruby("基本上排好了")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("小雪的同学唱歌怎么样？")}
          <div class="listen-opts">
            <div>A {to_ruby("很爱忘词")}</div>
            <div>B {to_ruby("比较一般")}</div>
            <div>C {to_ruby("很有感情")}</div>
            <div>D {to_ruby("特别好听")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body">
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("小雪，你们的话剧排好了吗？")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("刘小雪：")}</span>{to_ruby("差不多了，妈妈。艺术节周五下午开始，我内心还是有些紧张，有时候不是忘词，就是忘记做动作。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("没事，妈妈相信你一定可以。放松些，再自信些！")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("刘小雪：")}</span>{to_ruby("好的，我同学演少年歌手，他的歌声美极了。我演他的妈妈，不知道像不像呢。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("没问题的，努力做最好的自己就好。演出时，我和你爸都去给你加油。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("刘小雪：")}</span>{to_ruby("好的，谢谢妈妈！")}
          </div>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p114_photo_p}" style="width: 100%; max-height: 125px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 4px;">{to_ruby("生词 New Words 19-2")}</div>
          {fmt_vocab_table(v_p114)}
        </div>
      </div>

      <div class="page-footer">100</div>
    </div>
    """

def page_101_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第19课 他们都很棒")}</div>
        <div class="hb-pinyin">Dì-19 Kè Tāmen Dōu Hěn Bàng</div>
      </div>

      <div style="font-size: 12.5px; line-height: 1.8; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 6px;">
          (1) {to_ruby("小雪紧张时会怎么样？")}<br>
          (2) {to_ruby("小雪演出时，妈妈和爸爸会去看吗？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="padding-left: 12px; color: #4a5568; line-height: 2.1; font-size: 12.8px; background: #f8fafc; border-radius: 6px; padding: 8px 12px;">
          {to_ruby("王一雪问小雪他们的话剧排得怎么样了。小雪说差不多了，艺术节周五下午开始，她内心还是有些紧张，有时候不是忘词，就是忘记做动作。王一雪鼓励小雪，放松些，再自信些。小雪说，她的同学演少年歌手，歌声美极了；她演妈妈，不知道像不像。王一雪鼓励她说，努力做最好的自己就好，演出时她和小雪的爸爸都去加油。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 14px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("选择复句“不是……，就是……”")} Alternative Complex Sentence "不是……，就是……"</div>
        <div class="cr-desc">
          {to_ruby("复句“不是……，就是……”表示选择关系，意思是从两种情况中选择一种。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The complex sentence “不是……，就是……” expresses alternatives. It means choosing one of two options. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("有时候不是忘词，就是忘记做动作。")}<br>
          (2) {to_ruby("周末的时候，小文不是在家看书，就是出去看演出。")}<br>
          (3) {to_ruby("杨同乐最近很忙，不是去外地出差，就是在公司加班。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 6px;">
          ■ {to_ruby("完成对话。")} Complete the dialogues.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.1;">
          <div>(1) A：{to_ruby("明天天气看起来不太好啊。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("是啊，估计不是阴天，就是下雨。")}</div>
          <div>(2) A：{to_ruby("听说老张病好了以后，开始天天锻炼身体了。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("是的，他不是")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("就是")} <span class="blank" style="min-width: 140px;"></span>。</div>
          <div>(3) A：{to_ruby("你明天去哪儿？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("我明天不是")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("就是")} <span class="blank" style="min-width: 140px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">101</div>
    </div>
    """

def page_102_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第19课</span> • <span>他们都很棒</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px; font-style: italic;">
        {to_ruby("周六，李文和白家月、安妮、陈天中视频通话。")}<br>
        <span style="font-size: 11px; color: #718096;">On Saturday, Li Wen was having a video call with Bai Jiayue, Annie, and Chen Tianzhong.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 19-3</div>
        <div class="listen-q">
          (1) {to_ruby("下周六晚上，李文请大家去做什么？")}
          <div class="listen-opts">
            <div>A {to_ruby("散步")}</div>
            <div>B {to_ruby("聚餐")}</div>
            <div>C {to_ruby("看电影")}</div>
            <div>D {to_ruby("看京剧")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("白家月说的“做功课”最可能是什么意思？")}
          <div class="listen-opts">
            <div>A {to_ruby("提前了解")}</div>
            <div>B {to_ruby("完成作业")}</div>
            <div>C {to_ruby("翻译内容")}</div>
            <div>D {to_ruby("学唱京剧")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("李文：")}</span>{to_ruby("下周六晚上，我请大家去国家大剧院看京剧，怎么样？")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("好啊。我小时候在加拿大度假时，在宾馆的电视上看过一次，是梅兰芳等演员演的，演员们都非常棒，他们演唱得好听极了，给我留下的印象特别深。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("李文：")}</span>{to_ruby("梅兰芳先生是中国著名京剧艺术家。咱们要看的这个京剧是青年演员们演的，要去看的观众也特别多。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("咱们先做做功课，提前了解下，能懂一点儿是一点儿。不知道我们能不能看懂。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("对，我先去网上查资料，查完后也转发给你们。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("谢谢天中！")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("李文：")}</span>{to_ruby("那我就在网上订票了，到时候咱们在大剧院入口见。")}
          </div>
        </div>

        <div style="flex: 0.9; text-align: center; display: flex; flex-direction: column; justify-content: center;">
          <img src="{p116_photo_p}" style="width: 100%; max-height: 280px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">102</div>
    </div>
    """

def page_103_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第19课 他们都很棒")}</div>
        <div class="hb-pinyin">Dì-19 Kè Tāmen Dōu Hěn Bàng</div>
      </div>

      <div style="background: #fdfbf7; border: 1px solid #f0e6d2; border-radius: 6px; padding: 6px 12px; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 19-4")}</div>
        {fmt_vocab_table(v_p117, cols=2)}
        <div style="margin-top: 4px; padding-top: 4px; border-top: 1px dashed #e2e8f0; font-size: 11px; color: #4a5568;">
          <strong>{to_ruby("专有名词 Proper Nouns：")}</strong>
          ① {to_ruby("国家大剧院")} Guójiā Dàjùyuàn (National Center for the Performing Arts) &nbsp;
          ② {to_ruby("京剧")} Jīngjù (Peking Opera) &nbsp;
          ③ {to_ruby("梅兰芳")} Méi Lánfāng (Mei Lanfang)
        </div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.7; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("在加拿大时安妮就看过京剧，她觉得怎么样？")}<br>
          (2) {to_ruby("李文最后说他要去做什么？")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("固定格式“动词+一X是一X”")} Fixed Pattern "Verb+一X是一X"</div>
        <div class="cr-desc">
          {to_ruby("固定格式“动词+一X是一X”强调在一定条件下尽力去做。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The fixed pattern “Verb+一X是一X” emphasizes doing as much as possible under the circumstances. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("咱们先做做功课，提前了解下，能懂一点儿是一点儿。")}<br>
          (2) {to_ruby("虽然这本书很厚，但是我还是要看，看一页是一页，最后一定能看完。")}<br>
          (3) {to_ruby("你能多吃一点儿是一点儿，这样身体才能好起来。")}
        </div>
      </div>

      <div class="page-footer">103</div>
    </div>
    """

def page_104_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第19课</span> • <span>他们都很棒</span>
      </div>

      <div style="font-size: 12.5px; line-height: 2.0; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 4px;">
          ■ {to_ruby("完成对话。")} Complete the dialogues.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.0;">
          <div>(1) A：{to_ruby("我们")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("最后一定都能学会。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("是的，现在就开始吧。")}</div>
          <div>(2) A：{to_ruby("事情实在太多了，你能做完吗？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("慢慢做，")} <span class="blank" style="min-width: 160px;"></span>。</div>
          <div>(3) A：{to_ruby("这么多问题能解决完吗？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B： <span class="blank" style="min-width: 180px;"></span>。</div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("精彩的演出 Wonderful Performance")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 19-5</div>
        <div class="listen-q">
          (1) {to_ruby("李文很期待那场演出，因为：")}
          <div class="listen-opts">
            <div>A {to_ruby("演员很专业")}</div>
            <div>B {to_ruby("故事有意思")}</div>
            <div>C {to_ruby("音乐很好听")}</div>
            <div>D {to_ruby("内容很幽默")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("演出结束后，演员们邀请观众一起做什么？")}
          <div class="listen-opts">
            <div>A {to_ruby("回答问题")}</div>
            <div>B {to_ruby("学京剧动作")}</div>
            <div>C {to_ruby("继续演节目")}</div>
            <div>D {to_ruby("庆祝演出成功")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.35;">
          <p class="prose-text">
            {to_ruby("周六晚上，李文等四人来到国家大剧院观看京剧演出。入座后，李文指着节目表说：“这些演员很专业，功夫很深，在京剧比赛中获过很多奖，有的还是国家、国际大奖。我特别期待这场演出。”")}
          </p>
          <p class="prose-text">
            {to_ruby("演出开始后，他们看到演员们做的动作很难，但是做得都特别好，观众们不断鼓掌。因为李文他们提前把故事了解了一遍，所以差不多都看懂了。演出结束后，演员们邀请观众和他们一起庆祝演出成功。")}
          </p>
          <p class="prose-text">
            {to_ruby("回来的路上，大家特别激动，觉得京剧很有意思，演员演得很精彩。李文点头说：“是啊，以后咱们还来看。”")}
          </p>
        </div>
        <div style="flex: 0.95; text-align: center;">
          <img src="{p118_photo_p}" style="width: 100%; max-height: 190px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">104</div>
    </div>
    """

def page_105_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第19课 他们都很棒")}</div>
        <div class="hb-pinyin">Dì-19 Kè Tāmen Dōu Hěn Bàng</div>
      </div>

      <div style="background: #fdfbf7; border: 1px solid #f0e6d2; border-radius: 6px; padding: 6px 12px; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 19-6")}</div>
        {fmt_vocab_table(v_p119, cols=2)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.7; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 4px;">
          (1) {to_ruby("京剧演员们的表演怎么样？")}<br>
          (2) {to_ruby("李文为什么说以后还来看京剧演出？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="padding-left: 10px; color: #4a5568; line-height: 1.9; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("周六晚上，李文等四人来到国家大剧院……。入座后，李文……说：“这些演员很专业，功夫很深，在京剧比赛中……，有的还是国家、国际大奖。我特别期待……”")}<br>
          {to_ruby("演出开始后，他们看到演员们做的动作很难，但是做得……，观众们……。因为李文他们提前……，所以差不多都看懂了。演出结束后，演员们邀请观众……。")}<br>
          {to_ruby("回来的路上，大家……，觉得京剧很有意思，演员演得……。李文点头说：“是啊，以后咱们……”")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("“把”字句“主语+把+宾语+动词+动量补语”")} "把" Sentence "Subject+把+Object+Verb+Complement of Frequency"</div>
        <div class="cr-desc">
          {to_ruby("“主语+把+宾语+动词+动量补语”是“把”字句的一种，强调动作施加于宾语的次数或频率。“动量补语”是“数词+动量词”结构，该结构在动词后做补语。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">"Subject+把+Object+Verb+Complement of Frequency" is a type of "把" sentence. It emphasizes the number of times or the frequency an action is performed on the object. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("因为李文他们提前把故事了解了一遍，所以差不多都看懂了。")}<br>
          (2) {to_ruby("他把这个动作做了好几次，最后终于做对了。")}<br>
          (3) {to_ruby("白家月又把这本书看了几遍，越看越喜欢。")}
        </div>
      </div>

      <div class="page-footer">105</div>
    </div>
    """

def page_106_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第19课</span> • <span>他们都很棒</span>
      </div>

      <div style="font-size: 12.5px; line-height: 2.0; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 4px;">
          ■ {to_ruby("完成句子。")} Complete the sentences.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.0;">
          <div>(1) {to_ruby("他们小组特别认真，")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("最后才定下来。（讨论）")}</div>
          <div>(2) {to_ruby("我把计划书")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("还是不满意。（计划书）")}</div>
          <div>(3) {to_ruby("我们把这个话剧")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("最后所有人都记住了。（排）")}</div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("白家月的日记 Bai Jiayue's Diary")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 19-7</div>
        <div class="listen-q">
          (1) {to_ruby("《马可·波罗游记》介绍了什么内容？")}
          <div class="listen-opts">
            <div>A {to_ruby("中国的经济")}</div>
            <div>B {to_ruby("中国的教育")}</div>
            <div>C {to_ruby("现在的中国")}</div>
            <div>D {to_ruby("13世纪的中国")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("白家月看完中文版的《马可·波罗游记》之后打算做什么？")}
          <div class="listen-opts">
            <div>A {to_ruby("去意大利玩")}</div>
            <div>B {to_ruby("把它翻译给家人")}</div>
            <div>C {to_ruby("完成自己的作品")}</div>
            <div>D {to_ruby("再买一本送给朋友")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("马可·波罗是意大利旅行家，在1275年和家人来到中国，在中国大约生活了17年，最后完成了一部作品——《马可·波罗游记》。在这部影响很大的作品中，作者向世界介绍了13世纪时的中国。")}
          </p>
          <p class="prose-text">
            {to_ruby("作为读者，读完这部作品后，我也很想成为作家，更想来中国看看。来到中国后，我发现现在的中国和书里的中国已有很大不同。")}
          </p>
          <p class="prose-text">
            {to_ruby("前两天，我去书店看到了中文版的《马可·波罗游记》，马上买了一本，到家后又把这本书看了两天。看完后，我决定把自己来中国后写的文章、日记等全部整理出来，完成一部文字加图片的作品——《东方旅行日记》，再次把中国介绍给世界。同时我也想继续学习中文和中国文化，报考中国语言文学专业的研究生。")}
          </p>
        </div>
        <div style="flex: 0.9; text-align: center;">
          <img src="{p120_photo_p}" style="width: 100%; max-height: 190px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">106</div>
    </div>
    """

def page_107_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第19课 他们都很棒")}</div>
        <div class="hb-pinyin">Dì-19 Kè Tāmen Dōu Hěn Bàng</div>
      </div>

      <div style="background: #fdfbf7; border: 1px solid #f0e6d2; border-radius: 6px; padding: 6px 12px; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 19-8")}</div>
        {fmt_vocab_table(v_p121, cols=2)}
        <div style="margin-top: 4px; padding-top: 4px; border-top: 1px dashed #e2e8f0; font-size: 11px; color: #4a5568;">
          <strong>{to_ruby("专有名词 Proper Nouns：")}</strong>
          ④ {to_ruby("马可·波罗")} Mǎkě Bōluó (Marco Polo) &nbsp;
          ⑤ {to_ruby("意大利")} Yìdàlì (Italy) &nbsp;
          ⑥ 《{to_ruby("马可·波罗游记")}》 Mǎkě Bōluó Yóujì &nbsp;
          ⑦ 《{to_ruby("东方旅行日记")}》 Dōngfāng Lǚxíng Rìjì
        </div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.8; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("马可·波罗写的游记怎么样？")}<br>
          (2) {to_ruby("来到中国后，白家月有什么发现？她后来决定读什么专业？")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("“把”字句“主语+把+宾语+动词+时量补语”")} "把" Sentence "Subject+把+Object+Verb+Complement of Duration"</div>
        <div class="cr-desc">
          {to_ruby("“主语+把+宾语+动词+时量补语”是“把”字句的一种，强调主语对宾语施加动作持续的时间长度。表示时间长短的时量词语作补语时被称为“时量补语”。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">"Subject+把+Object+Verb+Complement of Duration" is a type of "把" sentence. It emphasizes the length of time that the subject performs the action on the object. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("（我）到家后又把这本书看了两天。")}<br>
          (2) {to_ruby("王老师把这个问题又讲了十分钟，大家才明白。")}<br>
          (3) {to_ruby("陈天中把这个动作又练了一小时。")}
        </div>
      </div>

      <div class="page-footer">107</div>
    </div>
    """

def page_108_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第19课</span> • <span>他们都很棒</span>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 4px;">
          ■ {to_ruby("完成句子。")} Complete the sentences.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.0;">
          <div>(1) {to_ruby("桌子上的东西太多、太乱了，")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(2) {to_ruby("同学们")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("终于都会写了。")}</div>
          <div>(3) {to_ruby("这本历史书太厚了，")} <span class="blank" style="min-width: 180px;"></span>{to_ruby("才看完。")}</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("文字")} &nbsp;&nbsp; B {to_ruby("留下")} &nbsp;&nbsp; C {to_ruby("内心")} &nbsp;&nbsp; D {to_ruby("艺术")} &nbsp;&nbsp; E {to_ruby("自信")} &nbsp;&nbsp; F {to_ruby("邀请")}
        </div>
        <div class="fill-item">(1) {to_ruby("那部作品写得很棒，给我们")} <span class="blank"></span> {to_ruby("了很深的印象。")}</div>
        <div class="fill-item">(2) {to_ruby("收到演出")} <span class="blank"></span> {to_ruby("后，他们马上就开始排新节目。")}</div>
        <div class="fill-item">(3) {to_ruby("今年的")} <span class="blank"></span> {to_ruby("节，刘小雪参加了话剧表演。")}</div>
        <div class="fill-item">(4) {to_ruby("虽然没说什么，但是我")} <span class="blank"></span> {to_ruby("很感动。")}</div>
        <div class="fill-item">(5) {to_ruby("妈妈总是鼓励我要")} <span class="blank"></span> {to_ruby("，相信自己一定能做好。")}</div>
        <div class="fill-item">(6) {to_ruby("这部小说（xiǎoshuō, novel）的")} <span class="blank"></span> {to_ruby("很美，我都看了好几遍了。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 10px;">
        <div class="word-bank">
          A {to_ruby("作家")} &nbsp;&nbsp; B {to_ruby("文章")} &nbsp;&nbsp; C {to_ruby("点头")} &nbsp;&nbsp; D {to_ruby("庆祝")} &nbsp;&nbsp; E {to_ruby("度假")} &nbsp;&nbsp; F {to_ruby("转发")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("女儿马上放假了，今年咱们全家去哪儿")} <span class="blank"></span>？<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("郊区怎么样？那儿风景好，交通也方便。")}</div>
        <div class="fill-item">(8) A：{to_ruby("我已经把它读了好几遍了，还是记不住。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("你要在理解这篇")} <span class="blank"></span> {to_ruby("的基础上记忆。")}</div>
        <div class="fill-item">(9) A：{to_ruby("报纸上说，在这个国家，“")} <span class="blank"></span> {to_ruby("”是“不”的意思。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是吗？这就是文化上的不同啊！")}</div>
        <div class="fill-item">(10) A：{to_ruby("小赵，这个项目咱们怎么做？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("经理给我发了几条信息，我把他的信息")} <span class="blank"></span> {to_ruby("给你。")}</div>
        <div class="fill-item">(11) A：{to_ruby("下周五是妈妈的生日，咱们给她买个礼物吧。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好啊，我再做几个她爱吃的菜，一起")} <span class="blank"></span> {to_ruby("一下。")}</div>
        <div class="fill-item">(12) A：{to_ruby("我读过这本书，挺有意思的。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，这个作者是现在最受欢迎的青年")} <span class="blank"></span>。</div>
      </div>

      <div class="page-footer">108</div>
    </div>
    """

def page_109_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第19课 他们都很棒")}</div>
        <div class="hb-pinyin">Dì-19 Kè Tāmen Dōu Hěn Bàng</div>
      </div>

      <div class="ex-block">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 6px 14px; font-size: 12px; line-height: 1.6;">
          <div>A {to_ruby("老师的鼓励")}</div>
          <div>B {to_ruby("上学后")}</div>
          <div>C {to_ruby("只是觉得有趣")}</div>
          <div>D {to_ruby("她成为了一名优秀作家")}</div>
        </div>
        <div style="font-size: 12.3px; line-height: 1.9; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px 12px; margin-bottom: 8px;">
          {to_ruby("朱华从小就喜欢读书。")} <span class="blank"></span>{to_ruby("，她写的作文（zuòwén, composition）总会受到老师的表扬，老师经常把她的作文读给同学们听。")} <span class="blank"></span>{to_ruby("，让朱华更加自信，也更加努力。上高中后，她开始写小说。十几年后，")} <span class="blank"></span>{to_ruby("。她常说，那时候写文章、写小说并不是为了当作家，")} <span class="blank"></span>{to_ruby("，就坚持下来了。")}
        </div>
      </div>

      <div class="ex-block">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 4px 0;">
          <img src="{p123_photos_p}" style="width: 95%; max-height: 135px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="font-size: 12.2px; line-height: 1.8; margin-top: 4px;">
          <div>(1) {to_ruby("观众：")} <span class="blank" style="min-width: 380px;"></span></div>
          <div>(2) {to_ruby("度假：")} <span class="blank" style="min-width: 380px;"></span></div>
          <div>(3) {to_ruby("演唱：")} <span class="blank" style="min-width: 380px;"></span></div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 8px;">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 12px; line-height: 1.6; color: #374151;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("表演 Performance")}</div>
        <div style="margin-bottom: 6px;">
          {to_ruby("三至五人一组，选择一个与本课话题有关的主题，排一个五分钟左右的小节目，可以是小话剧、对话表演、朗诵等。每位同学都要参加，并尽量使用本课学过的词语和语言点。排完后在全班进行表演。")}
          <span style="color: #718096; font-size: 10.8px;">Work in groups of three to five. Choose a theme related to the topic of this lesson and prepare a 5-minute performance. Everyone must participate and try to use vocabulary and language points learned in this lesson.</span>
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("写作 Writing")}</div>
        <div>
          {to_ruby("请介绍一部你喜欢的小说，描述一下主要故事情节，不少于140字。")}
          <span style="color: #718096; font-size: 10.8px;">Introduce a novel you like and describe the main plot in at least 140 characters.</span>
        </div>
      </div>

      <div class="page-footer">109</div>
    </div>
    """

def page_110_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第19课</span> • <span>他们都很棒</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.3px; line-height: 1.7; color: #2d3748; margin-bottom: 10px;">
        <p style="margin: 0 0 6px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于文学、艺术方面的话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11px; line-height: 1.4;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of literature and art? Please reflect on these questions and complete the table below:
        </p>
      </div>

      <table class="sum-table">
        <thead>
          <tr>
            <th class="st-content">
              {to_ruby("内容")}<br>
              <span style="font-size: 10px; font-weight: normal; color: #555;">Content</span>
            </th>
            <th class="st-opt">
              {to_ruby("没问题")}<br>
              <span style="font-size: 10px; font-weight: normal; color: #555;">No Problem</span>
            </th>
            <th class="st-opt">
              {to_ruby("还可以")}<br>
              <span style="font-size: 10px; font-weight: normal; color: #555;">It's OK</span>
            </th>
            <th class="st-opt">
              {to_ruby("需要努力")}<br>
              <span style="font-size: 10px; font-weight: normal; color: #555;">Need to Improve</span>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="st-content">
              {to_ruby("能使用本课“话剧、排、自信、京剧、演员、演唱、获奖、作品、作者”等词语，谈论文学、艺术方面的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “话剧”, “排”, “自信”, “京剧”, “演员”, “演唱”, “获奖”, “作品”, and “作者”, to discuss topics related to literature and art.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“不是……，就是……”“动词+一X是一X”“主语+把+宾语+动词+动量补语”“主语+把+宾语+动词+时量补语”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “不是……，就是……”, “Verb+一X是一X”, “Subject+把+Object+Verb+Complement of Frequency”, and “Subject+把+Object+Verb+Complement of Duration”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能介绍一些文学、艺术作品。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to introduce some literary and artistic works.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能表达自己未来想从事什么职业。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to express what career you want to pursue in the future.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top: 16px; padding: 12px; background: #fdfbf7; border: 1px dashed #cbd5e0; border-radius: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 4px;">
          🎭 {to_ruby("文化小拓展：国家大剧院")} National Center for the Performing Arts
        </div>
        <div style="font-size: 11.5px; line-height: 1.6; color: #4a5568;">
          {to_ruby("国家大剧院位于北京天安门广场西侧，是中国国家级最高表演艺术中心，外观呈独特的半椭球形水滴造型，四周被人工湖环抱，常上演歌剧、音乐会、戏剧、舞剧及戏曲等顶尖艺术剧目。")}
        </div>
      </div>

      <div class="page-footer">110</div>
    </div>
    """

def build_lesson_19():
    pages_html = [
        page_099_html(),
        page_100_html(),
        page_101_html(),
        page_102_html(),
        page_103_html(),
        page_104_html(),
        page_105_html(),
        page_106_html(),
        page_107_html(),
        page_108_html(),
        page_109_html(),
        page_110_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 19 (Pages 113 to 124)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_19_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_19_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 12 pages (Lesson 19)...")
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={out_pdf}",
        html_file
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(f"Edge return code: {res.returncode}")

    if os.path.exists(out_pdf):
        size_kb = os.path.getsize(out_pdf) / 1024
        print(f"SUCCESS: Generated PDF at {out_pdf} ({size_kb:.1f} KB)")
        doc = pymupdf.open(out_pdf)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        assert doc.page_count == 12, f"Expected 12 pages, got {doc.page_count}"
        
        # Render previews for visual verification
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=150)
            img_p = os.path.join(WORK_DIR, f"lesson19_page_{i+1:02d}.png")
            pix.save(img_p)
        print("All page preview images saved to work directory.")
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_19()
