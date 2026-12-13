# -*- coding: utf-8 -*-
"""
Generate complete 13-page PDF for HSK 4B - Lesson 18 (Pages 100 to 112 / Textbook 086 to 098)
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
    "共享单车": [("共", "gòng"), ("享", "xiǎng"), ("单", "dān"), ("车", "chē")],
    "二维码": [("二", "èr"), ("维", "wéi"), ("码", "mǎ")],
    "各个": [("各", "gè"), ("个", "gè")],
    "差不多": [("差", "chà"), ("不", "bu"), ("多", "duō")],
    "差点儿": [("差", "chà"), ("点", "diǎnr")],
    "互联网": [("互", "hù"), ("联", "lián"), ("网", "wǎng")],
    "点赞": [("点", "diǎn"), ("赞", "zàn")],
    "到底": [("到", "dào"), ("底", "dǐ")],
    "多样": [("多", "duō"), ("样", "yàng")],
    "预约": [("预", "yù"), ("约", "yuē")],
    "然而": [("然", "rán"), ("而", "ér")],
    "不必": [("不", "bú"), ("必", "bì")],
    "亲戚": [("亲", "qīn"), ("戚", "qi")],
    "现有": [("现", "xiàn"), ("有", "yǒu")],
    "科技改变生活": [("科", "kē"), ("技", "jì"), ("改", "gǎi"), ("变", "biàn"), ("生", "shēng"), ("活", "huó")],
    "上门经济": [("上", "shàng"), ("门", "mén"), ("经", "jīng"), ("济", "jì")],
    "绿色经济": [("绿", "lǜ"), ("色", "sè"), ("经", "jīng"), ("济", "jì")],
    "小吃": [("小", "xiǎo"), ("吃", "chī")],
    "厨师": [("厨", "chú"), ("师", "shī")],
    "办事": [("办", "bàn"), ("事", "shì")],
    "推出": [("推", "tuī"), ("出", "chū")],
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

# Asset paths for Lesson 18
p100_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p100_photos.png")).replace("\\", "/")
p101_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p101_photo.png")).replace("\\", "/")
p103_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p103_photo.png")).replace("\\", "/")
p105_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p105_photo.png")).replace("\\", "/")
p107_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p107_photo.png")).replace("\\", "/")
p110_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p110_photos.png")).replace("\\", "/")
p111_bonus_p = os.path.abspath(os.path.join(CROPS_DIR, "p111_bonus.png")).replace("\\", "/")

# Vocab lists
v_p101 = [
    ("①", "猜", "cāi", "v.", "guess"),
    ("②", "共享", "gòngxiǎng", "adj.", "shared"),
    ("", "单车", "dānchē", "n.", "bicycle"),
    ("③", "出口", "chūkǒu", "n.", "exit"),
    ("④", "推", "tuī", "v.", "push"),
    ("⑤", "对", "duì", "prep./v.", "direct at"),
    ("⑥", "二维码", "èrwéimǎ", "n.", "QR code"),
    ("⑦", "注册", "zhùcè", "v.", "register"),
    ("⑧", "费用", "fèiyòng", "n.", "cost"),
    ("⑨", "说明", "shuōmíng", "n./v.", "instruction; explain"),
    ("⑩", "办事", "bànshì", "v.", "deal with affairs"),
]

v_p104 = [
    ("⑪", "差点儿", "chàdiǎnr", "adv.", "almost"),
    ("⑫", "拍", "pāi", "v.", "shoot"),
    ("⑬", "各个", "gègè", "pron./adv.", "each; one by one"),
    ("⑭", "小组", "xiǎozǔ", "n.", "(small) group"),
    ("⑮", "讨论", "tǎolùn", "v.", "discuss"),
    ("⑯", "演", "yǎn", "v.", "play"),
    ("⑰", "厨师", "chúshī", "n.", "cook"),
    ("⑱", "各地", "gèdì", "n.", "every locality"),
    ("⑲", "著名", "zhùmíng", "adj.", "famous"),
    ("⑳", "小吃", "xiǎochī", "n.", "snack"),
    ("㉑", "互联网", "hùliánwǎng", "n.", "internet"),
    ("㉒", "点赞", "diǎnzàn", "v.", "click Like button"),
]

v_p106 = [
    ("㉓", "AI眼镜", "AI yǎnjìng", "n.", "AI glasses"),
    ("㉔", "3D打印机", "3D dǎyìnjī", "n.", "three-dimensional printer"),
    ("㉕", "上门", "shàngmén", "v.", "call (at sb); visit"),
    ("㉖", "到底", "dàodǐ", "adv.", "used in questions for emphasis"),
    ("㉗", "仅", "jǐn", "adv.", "only"),
    ("㉘", "多样", "duōyàng", "adj.", "various"),
    ("㉙", "推出", "tuīchū", "v.", "release; introduce"),
]

v_p108 = [
    ("㉚", "预约", "yùyuē", "v.", "make an appointment"),
    ("㉛", "取", "qǔ", "v.", "take; fetch"),
    ("㉜", "原因", "yuányīn", "n.", "reason"),
    ("㉝", "然而", "rán'ér", "conj.", "however"),
    ("㉞", "不必", "búbì", "adv.", "not necessarily"),
    ("㉟", "亲戚", "qīnqi", "n.", "relative"),
    ("㊱", "按", "àn", "prep./v.", "according to; press"),
    ("㊲", "提出", "tíchū", "v.", "propose"),
    ("㊳", "大大", "dàdà", "adv.", "greatly"),
    ("㊴", "现有", "xiànyǒu", "adj.", "readily available"),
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

def page_086_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 18</div>
        <div class="lb-title-zh">{to_ruby("科技改变生活")}</div>
        <div class="lb-title-en">Technology changes life</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流新技术应用、科技进步改变生活等方面的话题。")}
          <span class="en">Be able to understand and discuss topics such as the application of new technologies and how technological progress changes our lives.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达怎样拍摄短视频、对短视频的看法等。")}
          <span class="en">Be able to explain how to shoot short videos and share your views on them orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解中国的共享单车、短视频、上门经济等新经济形态。")}
          <span class="en">Understand China's emerging economic trends, such as bike-sharing, short videos, and the on-demand home service economy.</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">热身</span>
        <span>{to_ruby("热身 Warm-Up")}</span>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          1. {to_ruby("给下面的词语选择对应的图片。")}
          <span class="warmup-sub-en">Match the words/phrases with the pictures.</span>
        </div>
        <div style="text-align: center; margin: 6px 0;">
          <img src="{p100_photos_p}" style="width: 96%; max-height: 180px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.5px; margin-top: 6px;">
          <span>A {to_ruby("厨师")} (chúshī)</span>
          <span>B {to_ruby("推")} (tuī)</span>
          <span>C {to_ruby("拍")} (pāi)</span>
          <span>D {to_ruby("取")} (qǔ)</span>
          <span>E 3D{to_ruby("打印机")}</span>
          <span>F {to_ruby("共享单车")}</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.5px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你喜欢看什么样的短视频？")}</div>
          <div>(2) {to_ruby("你拍过短视频吗？如果拍过，请介绍一下你拍的短视频；如果没拍过，你想不想试试拍短视频？")}</div>
        </div>
      </div>

      <div class="page-footer">086</div>
    </div>
    """

def page_087_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第18课</span> • <span>科技改变生活</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px; font-style: italic;">
        {to_ruby("周末下午，安妮骑共享单车到白家月、陈天中所在的学校，三人在学校咖啡馆聊天儿。")}<br>
        <span style="font-size: 11px; color: #718096;">One weekend afternoon, Annie rode a shared bike to Bai Jiayue and Chen Tianzhong's university, where the three of them chatted in the campus café.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 18-1</div>
        <div class="listen-q">
          (1) {to_ruby("安妮是怎么到白家月的学校的？")}
          <div class="listen-opts">
            <div>A {to_ruby("先骑车后坐地铁")}</div>
            <div>B {to_ruby("先坐地铁后骑车")}</div>
            <div>C {to_ruby("先骑车后坐公交车")}</div>
            <div>D {to_ruby("先坐公交车后骑车")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("第一次骑共享单车，需要扫码后再在App上：")}
          <div class="listen-opts">
            <div>A {to_ruby("进行支付")}</div>
            <div>B {to_ruby("完成注册")}</div>
            <div>C {to_ruby("查看信息")}</div>
            <div>D {to_ruby("找回密码")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body">
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("安妮，我们在这儿呢。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("天中、家月，你们猜我是怎么过来的？")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("坐公交车吗？")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("我先坐的公交车，然后骑共享单车，快到那边那个出口时又推了一小段。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("我看很多人都骑共享单车，我还没骑过呢。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("我骑过，很方便的。第一次骑的时候，你打开微信，对着共享单车上的二维码扫一下，在App上完成注册就可以了，怎么使用、费用标准什么的App上都有说明。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("好啊！哪天我出去办事时也试试。")}
          </div>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p101_photo_p}" style="width: 100%; max-height: 125px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 4px;">{to_ruby("生词 New Words 18-2")}</div>
          {fmt_vocab_table(v_p101)}
        </div>
      </div>

      <div class="page-footer">087</div>
    </div>
    """

def page_088_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div style="font-size: 12.5px; line-height: 1.8; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 6px;">
          (1) {to_ruby("白家月骑过共享单车吗？如果没骑过，她想什么时候骑？")}<br>
          (2) {to_ruby("第一次骑共享单车时应该做些什么？了解些什么？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="padding-left: 12px; color: #4a5568; line-height: 2.1; font-size: 12.8px; background: #f8fafc; border-radius: 6px; padding: 8px 12px;">
          {to_ruby("安妮到白家月和陈天中的学校玩，她先坐……，然后……，快到一个出口时又……。白家月说她看很多人……，但她……呢。陈天中介绍说，他骑过共享单车，……。第一次……，打开微信，对着……扫一下，在App上……就可以了，而且，怎么使用、……什么的App上……。白家月听完表示，她哪天出去……。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 14px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("“数词+形容词+量词”结构")} "Numeral+Adjective+Measure Word" Structure</div>
        <div class="cr-desc">
          {to_ruby("“数词+形容词+量词”结构带有夸张语气，主观上强调量的大小，数词常为“一”，形容词常为“大、小”等单音节词，量词常为临时名量词。口语中常用。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The "Numeral+Adjective+Measure Word" structure carries an exaggerated tone and subjectively emphasizes the size or amount. The numeral is often "一", and the adjective is often a monosyllabic word such as "大" or "小". The measure words are typically temporary noun measure words. It is commonly used in spoken Chinese. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("快到那边那个出口时又推了一小段。")}<br>
          (2) {to_ruby("今天早上我没吃饭就去上班了，中午饿极了，吃了一大碗面条儿。")}<br>
          (3) {to_ruby("我今天又收到了妈妈寄来的快递，打开一看，除了衣服外，里边还有一大包巧克力。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 6px;">
          ■ {to_ruby("完成对话。")} Complete the dialogues.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.1;">
          <div>(1) A：{to_ruby("这")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("够热闹的。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("今天是我生日，请朋友们来家里一起聚聚，热闹热闹。")}</div>
          <div>(2) A：{to_ruby("最近天气有些热，我天天喝绿茶。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("我也是，昨天又买了")} <span class="blank" style="min-width: 140px;"></span>。</div>
          <div>(3) A：{to_ruby("您太客气了，怎么做了")} <span class="blank" style="min-width: 140px;"></span>？</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("不客气，你们好不容易来一次，我特别开心。")}</div>
        </div>
      </div>

      <div class="page-footer">088</div>
    </div>
    """

def page_089_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第18课</span> • <span>科技改变生活</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px; font-style: italic;">
        {to_ruby("安妮和白家月、陈天中在学校咖啡馆继续聊天儿。")}<br>
        <span style="font-size: 11px; color: #718096;">Annie, Bai Jiayue, and Chen Tianzhong continued their conversation in the campus café.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 18-3</div>
        <div class="listen-q">
          (1) {to_ruby("老师留的短视频作业是关于什么的？")}
          <div class="listen-opts">
            <div>A {to_ruby("中国美食")}</div>
            <div>B {to_ruby("饮料广告")}</div>
            <div>C {to_ruby("校园生活")}</div>
            <div>D {to_ruby("著名景点")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("大家觉得安妮他们小组拍的短视频怎么样？")}
          <div class="listen-opts">
            <div>A {to_ruby("有些无聊")}</div>
            <div>B {to_ruby("效果一般")}</div>
            <div>C {to_ruby("非常精彩")}</div>
            <div>D {to_ruby("让人感动")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("差点儿忘了，我给你们看个短视频。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("啊？你们拍的？真不错！")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("对！前段时间老师留了个作业，叫各个小组拍个短视频，介绍中国美食。我们小组讨论后决定，由AI小语演厨师，做出中国各地的著名小吃。拍完后，老师说很不错。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("嗯，语言也很幽默！")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("后来这个视频让我同学放到了互联网上，很多人都来点赞。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("看来大家都喜欢这个视频。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("后边我们打算拍第二个、第三个，让小语带大家到中国各地走一走、看一看。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("这样大家就能通过你们的视频了解中国了，我支持你们！")}
          </div>
        </div>

        <div style="flex: 0.9; text-align: center; display: flex; flex-direction: column; justify-content: center;">
          <img src="{p103_photo_p}" style="width: 100%; max-height: 280px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">089</div>
    </div>
    """

def page_090_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div style="background: #fdfbf7; border: 1px solid #f0e6d2; border-radius: 6px; padding: 8px 12px; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 4px;">{to_ruby("生词 New Words 18-4")}</div>
        {fmt_vocab_table(v_p104, cols=2)}
      </div>

      <div style="font-size: 12.5px; line-height: 1.8; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("老师留作业后，安妮和同学们拍了什么样的短视频？")}<br>
          (2) {to_ruby("安妮后边还想拍什么短视频？")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 14px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("被动句“主语+让/叫+宾语+动词+其他成分”")} Passive Sentence "Subject+让/叫+Object+Verb+Other Elements"</div>
        <div class="cr-desc">
          {to_ruby("被动句“主语+让/叫+宾语+动词+其他成分”表示被动。主语为受事者（动作承受者），由“让”或“叫”引出施事者（动作发出者）。多用于口语中。基本结构：受事主语+让/叫+施事宾语+动词（常带“给”或补语、动态助词）。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The structure "Subject+让/叫+Object+Verb+Other Elements" is used to indicate the passive voice, where the subject represents the patient (the recipient of the action) and "让" or "叫" introduces the agent (the performer of the action). It is commonly used in spoken Chinese. Basic structure: Patient Subject+让/叫+Agent Object+Verb (frequently accompanied by “给”, a complement, or an aspect particle). For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("后来这个视频让我同学放到了互联网上。")}<br>
          (2) {to_ruby("门叫小明给关上了。")}
        </div>
      </div>

      <div class="page-footer">090</div>
    </div>
    """

def page_091_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第18课</span> • <span>科技改变生活</span>
      </div>

      <div style="font-size: 12.5px; line-height: 2.0; margin-bottom: 8px;">
        <div class="cr-example" style="margin-bottom: 8px;">
          (3) {to_ruby("不好意思，月饼都让我吃了。")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 4px;">
          ■ {to_ruby("完成对话。")} Complete the dialogues.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.0;">
          <div>(1) A：{to_ruby("那双鞋你没买到吗？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("对，")} <span class="blank" style="min-width: 140px;"></span> {to_ruby("买去了。")}</div>
          <div>(2) A：{to_ruby("杯子在哪儿呢？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("杯子")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(3) A：{to_ruby("你的手机呢？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B： <span class="blank" style="min-width: 200px;"></span>。</div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("科技正在改变我们的生活 Technology Is Changing Our Lives")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 18-5</div>
        <div class="listen-q">
          (1) {to_ruby("安妮和朋友们怎么看科技的发展？")}
          <div class="listen-opts">
            <div>A {to_ruby("科技发展很快")}</div>
            <div>B {to_ruby("科技不影响世界")}</div>
            <div>C {to_ruby("科技改变了人们的生活")}</div>
            <div>D {to_ruby("科技能帮人减轻工作压力")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("安妮他们的短视频是用什么拍的？")}
          <div class="listen-opts">
            <div>A {to_ruby("相机")}</div>
            <div>B {to_ruby("手机")}</div>
            <div>C {to_ruby("电脑")}</div>
            <div>D {to_ruby("电视")}</div>
          </div>
        </div>
      </div>

      <div style="background: #e8f5e9; border: 1px solid #c8e6c9; border-radius: 6px; padding: 6px 10px; margin-bottom: 8px; font-size: 11.5px; color: #2e7d32;">
        💡 <strong>{to_ruby("小语助力 Xiaoyu's Tip：")}</strong>{to_ruby("绿色经济是兼顾经济发展、节约资源和保护环境的经济模式。")}<br>
        <span style="color: #4b5563; font-size: 10.5px;">A green economy is an economic model that balances economic development, resource conservation, and environmental protection.</span>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.35;">
          <p class="prose-text">
            {to_ruby("安妮骑共享单车到了白家月、陈天中的学校，三人从共享单车聊到AI眼镜和3D打印机，从绿色经济聊到上门经济。科技到底对世界产生了怎样的影响？他们都认为，科技确实改变了人们的生活。")}
          </p>
          <p class="prose-text">
            {to_ruby("接着，安妮给大家看了她和同学们拍的短视频。安妮说，短视频是用手机拍的，他们装了一些免费的App，仅用几天就拍完了。视频里，小语做的小吃丰富多样，看起来好吃极了。短视频推出后，大家认为非常精彩，白家月和陈天中看后也特别喜欢，并且表示支持他们拍更多的视频。")}
          </p>
        </div>
        <div style="flex: 0.95; text-align: center;">
          <img src="{p105_photo_p}" style="width: 100%; max-height: 180px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">091</div>
    </div>
    """

def page_092_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div style="background: #fdfbf7; border: 1px solid #f0e6d2; border-radius: 6px; padding: 6px 12px; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 18-6")}</div>
        {fmt_vocab_table(v_p106, cols=2)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.7; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 4px;">
          (1) {to_ruby("安妮和同学们的短视频是怎么拍的？")}<br>
          (2) {to_ruby("对于安妮他们拍的短视频，白家月和陈天中有什么想法？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="padding-left: 10px; color: #4a5568; line-height: 1.9; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("安妮骑……到了白家月、陈天中的学校，三人从……聊到AI眼镜和3D打印机，从……聊到上门经济。科技到底对世界产生了怎样的影响？他们都认为，……。")}<br>
          {to_ruby("接着，安妮给大家看了……。安妮说，短视频是……，他们装了一些……，仅用几天就……。视频里，……做的小吃……，看起来……。短视频推出后，大家认为……，白家月和陈天中看后也……，并且表示……。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("语气副词“到底”")} Adverb of Mood "到底"</div>
        <div class="cr-desc">
          {to_ruby("语气副词“到底”用于问句中，表示追问、深究。常用在口语中。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">In questions, the adverb of mood "到底" indicates persistent inquiry or a demand for a definitive answer. It is commonly used in spoken Chinese. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("科技到底对世界产生了怎样的影响？")}<br>
          (2) {to_ruby("你们到底还来不来？")}<br>
          (3) {to_ruby("你到底是怎么想的？为什么不同意？")}
        </div>
      </div>

      <div class="page-footer">092</div>
    </div>
    """

def page_093_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第18课</span> • <span>科技改变生活</span>
      </div>

      <div style="font-size: 12.5px; line-height: 2.0; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 4px;">
          ■ {to_ruby("完成句子。")} Complete the sentences.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.0;">
          <div>(1) {to_ruby("你们")} <span class="blank" style="min-width: 140px;"></span> {to_ruby("呢？（点赞）")}</div>
          <div>(2) {to_ruby("这个AI眼镜")} <span class="blank" style="min-width: 140px;"></span>？{to_ruby("还是请他")} <span class="blank" style="min-width: 120px;"></span>。（{to_ruby("说明")}）</div>
          <div>(3) {to_ruby("这次旅行")} <span class="blank" style="min-width: 140px;"></span>？{to_ruby("咱们还是一起算一下吧。（费用）")}</div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("当代新经济——上门经济 The Emerging Economy: On-Demand Home Services")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 18-7</div>
        <div class="listen-q">
          (1) {to_ruby("根据课文，上门服务怎么预约？")}
          <div class="listen-opts">
            <div>A {to_ruby("直接打电话")}</div>
            <div>B {to_ruby("在网上预约")}</div>
            <div>C {to_ruby("在线下预约")}</div>
            <div>D {to_ruby("让服务员预约")}</div>
          </div>
        </div>
        <div class="listen-q" style="margin-top: 4px;">
          (2) {to_ruby("赵女士觉得上门服务怎么样？")}
          <div class="listen-opts">
            <div>A {to_ruby("很方便")}</div>
            <div>B {to_ruby("难预约")}</div>
            <div>C {to_ruby("价格低")}</div>
            <div>D {to_ruby("不安全")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("随着互联网技术的发展，现在又出现了一种新的服务方式——上门经济，就是预约者通过网上预约，让服务人员在合适的时间到家里或者约好的地点服务，服务内容有上门做饭、照顾小动物、取东西等。赵女士养了一只猫，由于工作等原因，她需要经常出差，然而又很担心猫的安全。有了上门服务后，她觉得方便多了，不必再找亲戚帮忙。每次出差，在网上预约并支付费用后，服务人员就会按她提出的要求上门照顾小猫，大大减轻了她的压力，赵女士也特别满意。")}
          </p>
          <p class="prose-text">
            {to_ruby("当然，上门经济也有一些问题，特别是现有服务人员有些还不够专业，需要重新学习，提高服务质量。")}
          </p>
        </div>
        <div style="flex: 0.9; text-align: center;">
          <img src="{p107_photo_p}" style="width: 100%; max-height: 190px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">093</div>
    </div>
    """

def page_094_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div style="background: #fdfbf7; border: 1px solid #f0e6d2; border-radius: 6px; padding: 6px 12px; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 18-8")}</div>
        {fmt_vocab_table(v_p108, cols=2)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.8; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("什么是上门经济？")}<br>
          (2) {to_ruby("上门经济还有什么问题？")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">💡 {to_ruby("转折复句“……，然而……”")} Adversative Complex Sentence "……, 然而……"</div>
        <div class="cr-desc">
          {to_ruby("转折复句“……，然而……”中，“然而”用在后一分句的开头，表示转折。“然而”后边的情况或与前边的情况形成对比，或与前边的预期不一致。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">In the adversative complex sentence "……，然而……", "然而" is placed at the beginning of the second clause to indicate a contrast. What follows "然而" either contrasts with the first clause or goes against expectations. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("由于工作等原因，她需要经常出差，然而又很担心猫的安全。")}<br>
          (2) {to_ruby("毕业旅行现在越来越流行，然而由于学生没什么社会和生活经验，可能会遇到各种问题。")}<br>
          (3) {to_ruby("春天应该是花开的季节，然而由于前一段时间下大雪，现在花都没开。")}
        </div>
      </div>

      <div class="page-footer">094</div>
    </div>
    """

def page_095_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第18课</span> • <span>科技改变生活</span>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 4px;">
          ■ {to_ruby("完成句子。")} Complete the sentences.
        </div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.0;">
          <div>(1) {to_ruby("我们计划了一周，")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("天却下起了大雨。")}</div>
          <div>(2) {to_ruby("他想站起来，")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("怎么也站不起来。")}</div>
          <div>(3) {to_ruby("他很想出去旅行，")} <span class="blank" style="min-width: 220px;"></span>。</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("互联网")} &nbsp;&nbsp; B {to_ruby("猜")} &nbsp;&nbsp; C {to_ruby("提出")} &nbsp;&nbsp; D {to_ruby("按")} &nbsp;&nbsp; E {to_ruby("差点儿")} &nbsp;&nbsp; F {to_ruby("各地")}
        </div>
        <div class="fill-item">(1) {to_ruby("请大家")} <span class="blank"></span> {to_ruby("一下，我手里拿的是什么东西？")}</div>
        <div class="fill-item">(2) {to_ruby("你从手机上打开使用说明，")} <span class="blank"></span> {to_ruby("说明一步一步做就行了。")}</div>
        <div class="fill-item">(3) {to_ruby("春节前，")} <span class="blank"></span> {to_ruby("火车站都增加了服务人员，保证大家出行安全。")}</div>
        <div class="fill-item">(4) {to_ruby("他们")} <span class="blank"></span> {to_ruby("了一个能够更好地保护环境的建议。")}</div>
        <div class="fill-item">(5) {to_ruby("由于早上起晚了，他们")} <span class="blank"></span> {to_ruby("没赶上飞机。")}</div>
        <div class="fill-item">(6) <span class="blank"></span> {to_ruby("让我们的生活越来越方便，我们可以在网上购物，也可以和在外地的父母视频聊天儿。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 10px;">
        <div class="word-bank">
          A {to_ruby("推出")} &nbsp;&nbsp; B {to_ruby("不必")} &nbsp;&nbsp; C {to_ruby("到底")} &nbsp;&nbsp; D {to_ruby("讨论")} &nbsp;&nbsp; E {to_ruby("仅")} &nbsp;&nbsp; F {to_ruby("取")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("经理，这次调查发现，还是有一些客人对我们酒店的服务不太满意。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我们周五开个会，")} <span class="blank"></span> {to_ruby("下怎么解决这个问题。")}</div>
        <div class="fill-item">(8) A：{to_ruby("这是什么菜？味道真好，我以前都没吃过。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("您好，这是我们新")} <span class="blank"></span> {to_ruby("的一道菜，叫香辣鱼块。")}</div>
        <div class="fill-item">(9) A：{to_ruby("你们的这个小船")} <span class="blank"></span> {to_ruby("是不是用纸做的？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是用纸做的，但不是普通的纸。")}</div>
        <div class="fill-item">(10) A：{to_ruby("我去")} <span class="blank"></span> {to_ruby("个快递，顺便买个早餐，你想吃什么？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("给我带两个包子吧。")}</div>
        <div class="fill-item">(11) A：{to_ruby("这把伞我明天就还给你。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("你用吧，")} <span class="blank"></span> {to_ruby("还给我了，我还有一把。")}</div>
        <div class="fill-item">(12) A：{to_ruby("这道题我们都做不出来，他")} <span class="blank"></span> {to_ruby("用不到五分钟就做出来了。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我知道他特别聪明。")}</div>
      </div>

      <div class="page-footer">095</div>
    </div>
    """

def page_096_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div class="ex-block">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the short passage.</div>
        <div class="word-bank" style="text-align: left; padding: 6px 14px; font-size: 12px; line-height: 1.6;">
          <div>A {to_ruby("线上看病一般分为以下几步")}</div>
          <div>B {to_ruby("病人只要有手机和网络")}</div>
          <div>C {to_ruby("给人们看病提供了方便")}</div>
          <div>D {to_ruby("最后才能和医生线上交流")}</div>
        </div>
        <div style="font-size: 12.3px; line-height: 1.9; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px 12px; margin-bottom: 8px;">
          {to_ruby("随着科技的发展，社会上有了一种新的看病方式——线上看病，互联网医院就这样出现了。")} <span class="blank"></span>{to_ruby("，就可以在互联网医院线上看病。")} <span class="blank"></span>{to_ruby("：首先病人根据病情（bìngqíng, patient's condition）选择好医院和科室（kēshì, department），然后在网上填写姓名、身体情况和看病经历等，")} <span class="blank"></span>{to_ruby("。互联网医院的出现，")} <span class="blank"></span>{to_ruby("，这种方式也越来越受到欢迎。")}
        </div>
      </div>

      <div class="ex-block">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 4px 0;">
          <img src="{p110_photos_p}" style="width: 95%; max-height: 135px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="font-size: 12.2px; line-height: 1.8; margin-top: 4px;">
          <div>(1) {to_ruby("小组：")} <span class="blank" style="min-width: 380px;"></span></div>
          <div>(2) {to_ruby("亲戚：")} <span class="blank" style="min-width: 380px;"></span></div>
          <div>(3) {to_ruby("办事：")} <span class="blank" style="min-width: 380px;"></span></div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 8px;">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 12px; line-height: 1.6; color: #374151;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("小组讨论 Group Discussion")}</div>
        <div style="margin-bottom: 6px;">
          {to_ruby("三至四人一组，根据亲身经历，谈谈科技的发展给人们生活带来的便利，讨论后由一人报告小组讨论结果。")}
          <span style="color: #718096; font-size: 10.8px;">Work in groups of three or four. Share your personal experiences about how technology has made life more convenient. After the discussion, one representative from each group will present the results.</span>
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("写作 Writing")}</div>
        <div>
          {to_ruby("安妮和同学们拍的短视频很有意思，很多人点赞。请以“我也想拍个短视频”为题目，写一篇短文，谈谈你想拍什么样的短视频，想怎么拍，不少于140字。")}
          <span style="color: #718096; font-size: 10.8px;">The short video made by Annie and her classmates is very interesting and has received many likes. Please write a short passage titled “I Want to Make a Short Video, Too”. Discuss what kind of short video you would like to make and how you plan to shoot it. It should be at least 140 characters.</span>
        </div>
      </div>

      <div class="page-footer">096</div>
    </div>
    """

def page_097_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第18课</span> • <span>科技改变生活</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语的彩蛋</span>
        <span>{to_ruby("小语的彩蛋 Xiaoyu's Bonus Content 🎧 18-1")}</span>
      </div>

      <div style="text-align: center; margin-bottom: 12px;">
        <div style="font-weight: bold; color: #1b5e20; font-size: 14.5px; margin-bottom: 4px;">
          {to_ruby("中国的共享经济新形态——“租享万物”")}
        </div>
        <div style="font-size: 12px; color: #718096; margin-bottom: 8px;">
          China's New Sharing Economy: Everything for Rent
        </div>
        <img src="{p111_bonus_p}" style="width: 95%; max-height: 290px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
      </div>

      <div class="sec-heading" style="margin-top: 14px;">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px 14px; font-size: 12.5px; line-height: 1.8; color: #2d3748;">
        <p style="margin: 0 0 8px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于科技改变生活的话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11.5px; line-height: 1.5;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on how technology is changing our lives? Please reflect on these questions and complete the table on the next page:
        </p>
      </div>

      <div class="page-footer">097</div>
    </div>
    """

def page_098_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第18课 科技改变生活")}</div>
        <div class="hb-pinyin">Dì-18 Kè Kējì Gǎibiàn Shēnghuó</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结评价表 Evaluation Table")}</span>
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
              {to_ruby("能使用本课“共享单车、拍、互联网、上门、推出、预约、不必、现有”等词语，谈论科技改变生活方面的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “共享单车”, “拍”, “互联网”, “上门”, “推出”, “预约”, “不必”, and “现有”, to discuss how technology is changing our lives.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“数词+形容词+量词”“主语+让/叫+宾语+动词+其他成分”“到底”“……，然而……”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “Numeral+Adjective+Measure Word”, “Subject+让/叫+Object+Verb+Other Elements”, “到底”, and “……，然而……”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能介绍如何骑共享单车、拍短视频等信息。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to explain how to use shared bikes and make short videos.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top: 25px; padding: 14px; background: #fdfbf7; border: 1px dashed #cbd5e0; border-radius: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 13px; margin-bottom: 6px;">
          📝 {to_ruby("自我评价与反思")} Self-Reflection & Notes
        </div>
        <div style="line-height: 2.2; color: #718096; font-size: 12px;">
          <div>• {to_ruby("我最喜欢的本课词语是：")} <span class="blank" style="min-width: 260px;"></span></div>
          <div>• {to_ruby("我还想了解的新技术应用是：")} <span class="blank" style="min-width: 240px;"></span></div>
          <div>• {to_ruby("老师/同学给我的学习建议：")} <span class="blank" style="min-width: 250px;"></span></div>
        </div>
      </div>

      <div class="page-footer">098</div>
    </div>
    """

def build_lesson_18():
    pages_html = [
        page_086_html(),
        page_087_html(),
        page_088_html(),
        page_089_html(),
        page_090_html(),
        page_091_html(),
        page_092_html(),
        page_093_html(),
        page_094_html(),
        page_095_html(),
        page_096_html(),
        page_097_html(),
        page_098_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 18 (Pages 100 to 112)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_18_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_18_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 13 pages (Lesson 18)...")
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
        print(f"PDF Page Count: {doc.page_count} (Expected: 13)")
        assert doc.page_count == 13, f"Expected 13 pages, got {doc.page_count}"
        
        # Render previews for visual verification
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=150)
            img_p = os.path.join(WORK_DIR, f"lesson18_page_{i+1:02d}.png")
            pix.save(img_p)
        print("All page preview images saved to work directory.")
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_18()
