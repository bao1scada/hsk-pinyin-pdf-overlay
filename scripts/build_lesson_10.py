# -*- coding: utf-8 -*-
"""
Generate complete 13-page PDF for HSK 4A - Lesson 10 (Pages 117 to 129 / Textbook 107 to 119)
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
    "有点儿": [("有", "yǒu"), ("点", "diǎnr")],
    "南方": [("南", "nán"), ("方", "fāng")],
    "北方": [("北", "běi"), ("方", "fāng")],
    "不懂": [("不", "bù"), ("懂", "dǒng")],
    "冷": [("冷", "lěng")],
    "小伙子": [("小", "xiǎo"), ("伙", "huǒ"), ("子", "zi")],
    "气温": [("气", "qì"), ("温", "wēn")],
    "零下": [("零", "líng"), ("下", "xià")],
    "度": [("度", "dù")],
    "冻": [("冻", "dòng")],
    "后悔": [("后", "hòu"), ("悔", "huǐ")],
    "就是": [("就", "jiù"), ("是", "shì")],
    "温度": [("温", "wēn"), ("度", "dù")],
    "差别": [("差", "chā"), ("别", "bié")],
    "厚": [("厚", "hòu")],
    "广州": [("广", "guǎng"), ("州", "zhōu")],
    "哈尔滨": [("哈", "hā"), ("尔", "ěr"), ("滨", "bīn")],
    "寒假": [("寒", "hán"), ("假", "jià")],
    "暖和": [("暖", "nuǎn"), ("和", "huo")],
    "低于": [("低", "dī"), ("于", "yú")],
    "摄氏度": [("摄", "shè"), ("氏", "shì"), ("度", "dù")],
    "受不了": [("受", "shòu"), ("不", "bù"), ("了", "liǎo")],
    "受得了": [("受", "shòu"), ("得", "de"), ("了", "liǎo")],
    "举办": [("举", "jǔ"), ("办", "bàn")],
    "各种": [("各", "gè"), ("种", "zhǒng")],
    "植物": [("植", "zhí"), ("物", "wù")],
    "公里": [("公", "gōng"), ("里", "lǐ")],
    "气候": [("气", "qì"), ("候", "hòu")],
    "而": [("而", "ér")],
    "此外": [("此", "cǐ"), ("外", "wài")],
    "方言": [("方", "fāng"), ("言", "yán")],
    "普通话": [("普", "pǔ"), ("通", "tōng"), ("话", "huà")],
    "较": [("较", "jiào")],
    "使用": [("使", "shǐ"), ("用", "yòng")],
    "引起": [("引", "yǐn"), ("起", "qǐ")],
    "误会": [("误", "wù"), ("会", "huì")],
    "亲爱": [("亲", "qīn"), ("爱", "ài")],
    "再次": [("再", "zài"), ("次", "cì")],
    "开展": [("开", "kāi"), ("展", "zhǎn")],
    "绿色": [("绿", "lǜ"), ("色", "sè")],
    "环保": [("环", "huán"), ("保", "bǎo")],
    "拒绝": [("拒", "jù"), ("绝", "jué")],
    "浪费": [("浪", "làng"), ("费", "fèi")],
    "节约": [("节", "jié"), ("约", "yuē")],
    "资源": [("资", "zī"), ("源", "yuán")],
    "光盘": [("光", "guāng"), ("盘", "pán")],
    "垃圾": [("垃", "lā"), ("圾", "jī")],
    "分类": [("分", "fēn"), ("类", "lèi")],
    "日常": [("日", "rì"), ("常", "cháng")],
    "怎么着": [("怎", "zěn"), ("么", "me"), ("着", "zhe")],
    "说什么": [("说", "shuō"), ("什", "shén"), ("么", "me")],
    "有的是": [("有", "yǒu"), ("的", "de"), ("是", "shì")],
    "甚至": [("甚", "shèn"), ("至", "zhì")],
    "兴奋": [("兴", "xīng"), ("奋", "fèn")],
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
p117_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p117_photos.png")).replace("\\", "/")
p118_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p118_photo.png")).replace("\\", "/")
p120_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p120_photo.png")).replace("\\", "/")
p122_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p122_photo.png")).replace("\\", "/")
p124_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p124_photo.png")).replace("\\", "/")
p126_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p126_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p118 = [
    ("①", "小伙子", "xiǎohuǒzi", "n.", "young fellow"),
    ("②", "气温", "qìwēn", "n.", "temperature"),
    ("③", "零下", "língxià", "adj.", "below zero"),
    ("④", "度", "dù", "m.", "degree"),
    ("⑤", "冻", "dòng", "v.", "feel very cold; freeze"),
    ("⑥", "后悔", "hòuhuǐ", "v.", "regret"),
    ("⑦", "就是", "jiùshì", "adv.", "yes; that's right"),
    ("⑧", "温度", "wēndù", "n.", "temperature"),
    ("⑨", "差别", "chābié", "n.", "difference"),
    ("⑩", "厚", "hòu", "adj.", "thick"),
]

v_p121 = [
    ("⑪", "寒假", "hánjià", "n.", "winter vacation"),
    ("⑫", "暖和", "nuǎnhuo", "adj./v.", "nice and warm; warm (up)"),
    ("⑬", "低于", "dīyú", "v.", "below"),
    ("⑭", "摄氏度", "shèshìdù", "m.", "degree Celsius"),
    ("⑮", "受不了", "shòubùliǎo", "v.", "cannot stand"),
    ("⑯", "举办", "jǔbàn", "v.", "hold; host"),
    ("⑰", "各种", "gèzhǒng", "pron.", "various"),
    ("⑱", "植物", "zhíwù", "n.", "plant"),
]

v_p123 = [
    ("⑲", "公里", "gōnglǐ", "m.", "kilometer (km)"),
    ("⑳", "气候", "qìhòu", "n.", "climate"),
    ("㉑", "而", "ér", "conj.", "but; yet; and"),
    ("㉒", "此外", "cǐwài", "conj.", "in addition"),
    ("㉓", "方言", "fāngyán", "n.", "dialect"),
    ("㉔", "普通话", "pǔtōnghuà", "n.", "putonghua (standard Chinese)"),
    ("㉕", "较", "jiào", "adv.", "comparatively; relatively"),
    ("㉖", "使用", "shǐyòng", "v.", "use"),
    ("㉗", "引起", "yǐnqǐ", "v.", "cause"),
    ("㉘", "误会", "wùhuì", "n./v.", "misunderstanding; misunderstand"),
]

v_p125 = [
    ("㉙", "亲爱", "qīn'ài", "adj.", "dear"),
    ("㉚", "再次", "zàicì", "adv.", "once more/again"),
    ("㉛", "开展", "kāizhǎn", "v.", "launch"),
    ("㉜", "绿色", "lǜsè", "adj.", "environment-friendly"),
    ("㉝", "环保", "huánbǎo", "n./adj.", "environmental protection"),
    ("㉞", "拒绝", "jùjué", "v.", "refuse"),
    ("㉟", "浪费", "làngfèi", "v.", "waste"),
    ("㊱", "节约", "jiéyuē", "v.", "save; conserve"),
    ("㊲", "资源", "zīyuán", "n.", "resources"),
    ("㊳", "光", "guāng", "adj.", "finished off"),
    ("㊴", "垃圾", "lājī", "n.", "garbage; trash"),
    ("㊵", "分类", "fēnlèi", "v./n.", "categorize; classification"),
    ("㊶", "日常", "rìcháng", "adj.", "everyday"),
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

def build_lesson_10():
    pages = []

    # =========================================================================
    # PAGE 1 / Textbook 107 (PDF 117)
    # =========================================================================
    p1_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Dì 10 Kè  Nánfāng bù dǒng běifāng de lěng</span>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 10</div>
        <div class="lb-title-zh">{to_ruby("南方不懂北方的冷")}</div>
        <div class="lb-title-en">Southerners just don't get the Northern cold</div>
      </div>

      <div class="sec-title">{to_ruby("目标")} <span class="sec-title-en">Objectives</span></div>
      <div class="obj-box">
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够听懂并交流气候与环境、生活的关系等话题。")}</div>
          <div class="obj-en">Be able to understand and discuss topics related to the relationship of climate to the environment and life.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够口头或书面表达保护环境的重要性和具体做法。")}</div>
          <div class="obj-en">Be able to describe the importance of environmental protection and specific measures orally or in writing.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("了解中国南北方的气候差异及社会生活等方面的不同。")}</div>
          <div class="obj-en">Understand the differences in climate, social life, and other aspects between northern and southern China.</div>
        </div>
      </div>

      <div class="sec-title">{to_ruby("热身")} <span class="sec-title-en">Warm-Up</span></div>
      <div class="instruction-row">
        <span>{to_ruby("给下面的词语选择对应的图片。")}</span>
        <span class="instruction-en">Match the words with the pictures.</span>
      </div>

      <div class="opt-grid">
        {fmt_options([
          ("A", "寒假"),
          ("B", "温度"),
          ("C", "误会"),
          ("D", "植物"),
          ("E", "拒绝"),
          ("F", "垃圾")
        ])}
      </div>

      <div style="text-align: center; margin: 10px 0;">
        <img src="file:///{p117_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);" />
      </div>

      <div class="instruction-row">
        <span>{to_ruby("两人一组，根据实际情况互相问答。")}</span>
        <span class="instruction-en">Work in pairs and ask each other questions based on real-life situations.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("你住的地方气候怎么样？对你们的生活有什么影响？")}</div>
      <div class="qa-item">（2）{to_ruby("你喜欢比较冷还是比较热的天气？为什么？")}</div>

      <div class="page-footer">107</div>
    </div>
    """
    pages.append(p1_html)

    # =========================================================================
    # PAGE 2 / Textbook 108 (PDF 118)
    # =========================================================================
    p2_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文1")} <span class="sec-title-en">Text 1</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("在家里，刘明和王一雪说他在网上看到的一条信息。")} <span style="font-size: 11px; color: #718096;">At home, Liu Ming told Wang Yixue about something he had found online.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 10-1</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("小伙子去哈尔滨出差，那里的气温降到了多少度？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("零下二十几度")}</span>
          <span>B {to_ruby("零下十几度")}</span>
          <span>C {to_ruby("十几度")}</span>
          <span>D {to_ruby("二十度")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("“南方不懂北方的冷”是什么意思？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 14px; margin-left: 20px;">
          <span>A {to_ruby("南方人比北方人更怕冷")}</span>
          <span>B {to_ruby("南方人不知道北方天天下雪")}</span>
          <span>C {to_ruby("南方人不知道北方的冬天有多冷")}</span>
          <span>D {to_ruby("南方人不了解北方的冬天有多长")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("刘明")}：</div>
            <div class="speech-text">{to_ruby("你看，这个小伙子从广州去哈尔滨出差，没想到哈尔滨的气温降到了零下二十几度，把他冻坏了。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一雪")}：</div>
            <div class="speech-text">{to_ruby("他一定后悔自己穿少了吧？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("刘明")}：</div>
            <div class="speech-text">{to_ruby("是啊，这就叫南方不懂北方的冷。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一雪")}：</div>
            <div class="speech-text">{to_ruby("就是呢，冬天北方和南方的温度差别还是很大的。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("刘明")}：</div>
            <div class="speech-text">{to_ruby("所以冬天来北方，尤其是东北，一定要提前查好目的地的天气，看看下不下雪，气温怎么样。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一雪")}：</div>
            <div class="speech-text">{to_ruby("对。更重要的是，说什么也得穿上厚一点儿的衣服。")}</div>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p118_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 10-2
          </div>
          {fmt_vocab_table(v_p118)}
        </div>
      </div>

      <div class="page-footer">108</div>
    </div>
    """
    pages.append(p2_html)

    # =========================================================================
    # PAGE 3 / Textbook 109 (PDF 119)
    # =========================================================================
    p3_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Lesson 10 Southerners just don't get the Northern cold</span>
      </div>

      <div style="background: #f1f8e9; border: 1px solid #c8e6c9; border-radius: 6px; padding: 6px 14px; margin-bottom: 10px;">
        <span style="font-weight: bold; color: #1b5e20; font-size: 12px; margin-right: 12px;">专有名词 Proper Nouns:</span>
        <span style="font-size: 12.5px; margin-right: 16px;">① <b>广州</b> Guǎngzhōu <i>Guangzhou</i></span>
        <span style="font-size: 12.5px;">② <b>哈尔滨</b> Hā'ěrbīn <i>Harbin</i></span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("小伙子为什么后悔自己穿少了？")}</div>
      <div class="qa-item">（2）{to_ruby("南方人冬天来北方，尤其是东北，刘明和王一雪有什么建议？")}</div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="margin-bottom: 12px;">
        {to_ruby("刘明和王一雪说他在网上看到的一条信息：一个小伙子从广州去……，没想到降到了……，把他……。王一雪说，小伙子一定后悔……。刘明说这就叫不懂……。王一雪认为，冬天北方和南方的温度……。所以，刘明建议，冬天来北方，……一定要提前查好……。王一雪也说，更重要的是，说什么也得穿上……。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("固定格式“说什么/怎么（着）也得……”")}</div>
        <div class="gc-title-en">Fixed Pattern “说什么/怎么（着）也得……”</div>
        <div class="gc-desc">
          固定格式“说什么/怎么（着）也得……”表示必须、一定，常用于口语中。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The fixed pattern “说什么/怎么（着）也得……” indicates necessity or determination, and is often used in spoken Chinese. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("更重要的是，说什么也得穿上厚一点儿的衣服。")}</div>
        <div class="gc-example">（2）{to_ruby("假期还有两天就结束了，我明天说什么也得把作业做完了。")}</div>
        <div class="gc-example">（3）{to_ruby("我很后悔上次没参加这个活动，这次怎么着也得去。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("你要出去跑步吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，我已经好几天没运动了，今天")}<span class="blank-line" style="min-width: 220px;"></span>。
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("我这个蛋糕做得不好吃，你别吃了。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那怎么行？这是你专门为我做的，")}<span class="blank-line" style="min-width: 200px;"></span>。
      </div>
      <div class="qa-item">
        （3）A：{to_ruby("火车票和飞机票都卖完了，我们只能坐汽车回家过年了。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那也行。我们平时没时间，过年")}<span class="blank-line" style="min-width: 200px;"></span>。
      </div>

      <div class="page-footer">109</div>
    </div>
    """
    pages.append(p3_html)

    # =========================================================================
    # PAGE 4 / Textbook 110 (PDF 120)
    # =========================================================================
    p4_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文2")} <span class="sec-title-en">Text 2</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("在校园里，王一飞下课后遇到陈天中和白家月。")} <span style="font-size: 11px; color: #718096;">On campus, Wang Yifei ran into Chen Tianzhong and Bai Jiayue after class.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 10-3</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("白家月春节时打算做什么？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("去广州看花")}</span>
          <span>B {to_ruby("去广州看海")}</span>
          <span>C {to_ruby("去哈尔滨过年")}</span>
          <span>D {to_ruby("去哈尔滨看雪")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("陈天中春节时去哈尔滨，王一飞担心他什么？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("受不了那里的雪")}</span>
          <span>B {to_ruby("受不了那里的气温")}</span>
          <span>C {to_ruby("不爱吃那里的食物")}</span>
          <span>D {to_ruby("听不懂那里的人说话")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一飞")}：</div>
            <div class="speech-text">{to_ruby("寒假你们打算做什么呢？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("陈天中")}：</div>
            <div class="speech-text">{to_ruby("我们刚刚还说呢，家月春节时要去广州，我计划去哈尔滨。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一飞")}：</div>
            <div class="speech-text">{to_ruby("那时候广州暖和，但哈尔滨特别冷，气温一般都低于零下十摄氏度甚至零下二十摄氏度，这么低的温度你受不了吧？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("陈天中")}：</div>
            <div class="speech-text">{to_ruby("没问题，受得了，我有的是厚衣服。我去哈尔滨主要是想看雪，听说春节时那里会举办很多活动。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("我想在广州过年，那里冬天比较暖和。而且我喜欢看花，听说广州的鲜花市场很有名，里面有各种植物。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一飞")}：</div>
            <div class="speech-text">{to_ruby("真不错！听你们这么一说，我也想外出旅游了。")}</div>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p120_photo_p}" style="height: 180px; object-fit: cover;" />
        </div>
      </div>

      <div class="page-footer">110</div>
    </div>
    """
    pages.append(p4_html)

    # =========================================================================
    # PAGE 5 / Textbook 111 (PDF 121)
    # =========================================================================
    p5_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Lesson 10 Southerners just don't get the Northern cold</span>
      </div>

      <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px; margin-bottom: 6px;">
        生词 New Words 🎧 10-4
      </div>
      {fmt_vocab_table(v_p121, cols=2)}

      <div class="instruction-row" style="margin-top: 10px;">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("春节时，陈天中为什么要去哈尔滨？")}</div>
      <div class="qa-item">（2）{to_ruby("听完陈天中和白家月的计划，王一飞有什么想法？")}</div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("固定短语“有的是”")}</div>
        <div class="gc-title-en">Set Phrase “有的是”</div>
        <div class="gc-desc">
          固定短语“有的是”常用于口语中，表示多得很，强调很多。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The set phrase “有的是” is commonly used in spoken Chinese, indicating that there is plenty of something, emphasizing abundance. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("没问题，受得了，我有的是厚衣服。")}</div>
        <div class="gc-example">（2）{to_ruby("过年时，家里有的是好吃的、好喝的，孩子们特别开心。")}</div>
        <div class="gc-example">（3）{to_ruby("这个市场特别大，有的是水果和菜，你想买什么菜都能买到。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("今天上午你能陪孩子出去玩吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没问题，我")}<span class="blank-line" style="min-width: 260px;"></span>。
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("我的房子都一个多月了还没租出去呢。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("别急，你的房子位置好，一定")}<span class="blank-line" style="min-width: 200px;"></span>。
      </div>

      <div class="page-footer">111</div>
    </div>
    """
    pages.append(p5_html)

    # =========================================================================
    # PAGE 6 / Textbook 112 (PDF 122)
    # =========================================================================
    p6_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="qa-item" style="margin-bottom: 8px;">
        （3）A：{to_ruby("我这次没有申请到出国交流的机会。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没事，")}<span class="blank-line" style="min-width: 280px;"></span>。
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 10px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文3 广州与哈尔滨的不同")} <span class="sec-title-en">Text 3 Differences Between Guangzhou and Harbin 🎧 10-5</span></div>
      <div class="instruction-row">
        <span>{to_ruby("听课文，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the text and choose the correct answer.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("广州和哈尔滨之间有多远？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("三千公里")}</span>
          <span>B {to_ruby("三千多公里")}</span>
          <span>C {to_ruby("坐飞机要三个小时")}</span>
          <span>D {to_ruby("坐高铁要三个小时")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("关于广州和哈尔滨，可以知道什么？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("广州冬天很长")}</span>
          <span>B {to_ruby("广州人才学普通话")}</span>
          <span>C {to_ruby("人们讲相同的方言")}</span>
          <span>D {to_ruby("哈尔滨冬天经常下雪")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("广州和哈尔滨，一个在南方，一个在北方，两个城市之间的距离有三千多公里，气候也大不相同。广州基本上没有冬天，而哈尔滨的冬天一般会从十月开始，到第二年的三四月才结束。广州四季开满鲜花，所以又叫“花城”；哈尔滨冬天冰雪多，所以也叫“冰城”。")}<br/><br/>
            {to_ruby("此外，两地的方言也不一样。哈尔滨方言和普通话听起来比较像，而广州方言和普通话差别较大。如果广州人和哈尔滨人都只使用自己的方言，那么交流就很困难，甚至还可能引起误会。其实，中国很多地方都有自己的方言，所以，为了顺利交流，中国人从小都要学习普通话。")}
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p122_photo_p}" style="height: 180px; object-fit: cover;" />
        </div>
      </div>

      <div class="page-footer">112</div>
    </div>
    """
    pages.append(p6_html)

    # =========================================================================
    # PAGE 7 / Textbook 113 (PDF 123)
    # =========================================================================
    p7_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Lesson 10 Southerners just don't get the Northern cold</span>
      </div>

      <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px; margin-bottom: 6px;">
        生词 New Words 🎧 10-6
      </div>
      {fmt_vocab_table(v_p123, cols=2)}

      <div class="instruction-row" style="margin-top: 10px;">
        <span>{to_ruby("大声朗读课文。")}</span>
        <span class="instruction-en">Read the text aloud.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("广州和哈尔滨都有哪些不同？")}</div>
      <div class="qa-item">（2）{to_ruby("中国人为什么从小都要学习普通话？")}</div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="font-size: 12.8px; line-height: 2.1; margin-bottom: 10px;">
        {to_ruby("广州和哈尔滨，一个在……，一个在……，两个城市之间的距离有……，气候……。广州基本上……，而哈尔滨的冬天一般会……到……才结束。广州四季……，所以又叫“花城”；哈尔滨冬天……，所以也叫“冰城”。此外，……也不一样。哈尔滨方言和普通话……，而广州方言和普通话……。如果广州人和哈尔滨人都只使用……，那么交流……，甚至还……。其实，中国很多地方……，所以，为了……，中国人从小都要……。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card" style="margin-bottom: 0;">
        <div class="gc-title-zh">{to_ruby("连词“而”")}</div>
        <div class="gc-title-en">Conjunction “而”</div>
        <div class="gc-desc">
          连词“而”连接动词、形容词或短语、分句等，表示的意义有多种，这里介绍三种用法：（1）表示转折，“而”连接语意相反的成分；（2）表示语意相承相接；（3）表示事理上前后相因。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The conjunction “而” connects verbs, adjectives, phrases, clauses, etc. and has various meanings. Three of them are introduced here: (1) indicating contrast, where the elements connected by “而” are opposite in meaning; (2) indicating continuity or connection in meaning; (3) indicating a cause-and-effect relationship between preceding and following elements.</span>
        </div>
      </div>

      <div class="page-footer">113</div>
    </div>
    """
    pages.append(p7_html)

    # =========================================================================
    # PAGE 8 / Textbook 114 (PDF 124)
    # =========================================================================
    p8_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="grammar-card">
        <div class="gc-example">（1）{to_ruby("广州基本上没有冬天，而哈尔滨的冬天一般会从十月开始，到第二年的三四月才结束。")}</div>
        <div class="gc-example">（2）{to_ruby("在这个紧张而兴奋（xīngfèn, exciting）的日子里，我们都走出教室，为运动员们加油。")}</div>
        <div class="gc-example">（3）{to_ruby("冬天，这个城市因为天气暖和而吸引了很多游客。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("今天")}<span class="blank-line" style="min-width: 140px;"></span>{to_ruby("特别高，")}<span class="blank-line" style="min-width: 140px;"></span>{to_ruby("下午三点才结束。")}（{to_ruby("气温")}）
      </div>
      <div class="qa-item">
        （2）{to_ruby("他")}<span class="blank-line" style="min-width: 200px;"></span>，{to_ruby("客户对他非常满意。")}（{to_ruby("表现")}）
      </div>
      <div class="qa-item">
        （3）{to_ruby("热闹的校园因为放寒假")}<span class="blank-line" style="min-width: 220px;"></span>。（{to_ruby("安静")}）
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 12px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文4")} <span class="sec-title-en">Text 4 🎧 10-7</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("“世界环境日”那天，刘小雪学校学生会发布了一份活动倡议书。")} <span style="font-size: 11px; color: #718096;">On World Environment Day, the Student Union of Liu Xiaoxue's school issued an activity initiative.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("快速阅读短文，选择正确答案。")}</span>
        <span class="instruction-en">Read the passage quickly and choose the correct answer.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("“世界环境日”时，校学生会再次开展：")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("“保护环境”活动")}</span>
          <span>B {to_ruby("“垃圾分类”活动")}</span>
          <span>C {to_ruby("“绿色生活”活动")}</span>
          <span>D {to_ruby("“节约水资源”活动")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("下列哪项不是课文中说的节约资源的方法？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("人走灯关")}</span>
          <span>B {to_ruby("少开空调")}</span>
          <span>C {to_ruby("一水多用")}</span>
          <span>D {to_ruby("餐餐“光盘”")}</span>
        </div>
      </div>

      <div style="text-align: center; margin-top: 10px;">
        <img src="file:///{p124_photo_p}" style="max-height: 120px; border-radius: 6px;" />
      </div>

      <div class="page-footer">114</div>
    </div>
    """
    pages.append(p8_html)

    # =========================================================================
    # PAGE 9 / Textbook 115 (PDF 125)
    # =========================================================================
    p9_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Lesson 10 Southerners just don't get the Northern cold</span>
      </div>

      <div class="text-box" style="margin-bottom: 10px; line-height: 2.15;">
        <div style="font-weight: bold; margin-bottom: 4px;">{to_ruby("亲爱的同学们：")}</div>
        <div style="text-indent: 2em;">{to_ruby("今天是6月5日“世界环境日”，校学生会再次开展“绿色生活”活动，希望同学们做到：")}</div>
        <div style="margin-top: 4px;"><b>一、{to_ruby("绿色出行")}</b></div>
        <div style="text-indent: 2em;">{to_ruby("绿色一小步，环保一大步。根据距离选择绿色交通方式。距离短时可以走路或者骑自行车，距离长时多乘坐公交车或者地铁。")}</div>
        <div style="margin-top: 4px;"><b>二、{to_ruby("拒绝浪费")}</b></div>
        <div style="text-indent: 2em;">{to_ruby("节约资源，坚持一水多用、人走灯关、餐餐都“光盘”。")}</div>
        <div style="margin-top: 4px;"><b>三、{to_ruby("垃圾分类")}</b></div>
        <div style="text-indent: 2em;">{to_ruby("积极参加校园、小区环保活动，学习垃圾分类知识，从小事做起，做好垃圾分类。")}</div>
        <div style="text-indent: 2em; margin-top: 4px;">{to_ruby("保护环境是每一个人的责任。同学们，让我们共同努力，让绿色生活成为我们的日常习惯！")}</div>
        <div style="text-align: right; margin-top: 6px;">
          <b>{to_ruby("校学生会")}</b><br/>
          2026年6月5日
        </div>
      </div>

      <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px; margin-bottom: 6px;">
        生词 New Words 🎧 10-8
      </div>
      {fmt_vocab_table(v_p125, cols=2)}

      <div class="instruction-row" style="margin-top: 8px;">
        <span>{to_ruby("大声朗读课文。")}</span>
        <span class="instruction-en">Read the text aloud.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("怎样做到绿色出行？")}</div>
      <div class="qa-item">（2）{to_ruby("关于垃圾分类，应该做些什么？")}</div>

      <div class="page-footer">115</div>
    </div>
    """
    pages.append(p9_html)

    # =========================================================================
    # PAGE 10 / Textbook 116 (PDF 126)
    # =========================================================================
    p10_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("频率副词“再次”")}</div>
        <div class="gc-title-en">Adverb of Frequency “再次”</div>
        <div class="gc-desc">
          频率副词“再次”位于动词前，表示第二次、又一次。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The adverb of frequency “再次” is placed before a verb, meaning “for a second time” or “once more/again”. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("校学生会再次开展“绿色生活”活动。")}</div>
        <div class="gc-example">（2）{to_ruby("我去年冬天去过一次哈尔滨，很喜欢那里的雪；今年冬天，我计划再次去哈尔滨看雪。")}</div>
        <div class="gc-example">（3）{to_ruby("再次感谢您的支持与关心！")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("欢迎您")}<span class="blank-line" style="min-width: 260px;"></span>。
      </div>
      <div class="qa-item">
        （2）<span class="blank-line" style="min-width: 140px;"></span>{to_ruby("老同学，大家都特别高兴。")}
      </div>
      <div class="qa-item">
        （3）{to_ruby("他出门前")}<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("看看东西都带好了没有。")}
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 10px 0 6px 0;"></div>

      <div class="sec-title">{to_ruby("综合练习")} <span class="sec-title-en">Comprehensive Exercises</span></div>
      <div class="instruction-row">
        <span>{to_ruby("选词填空。")}</span>
        <span class="instruction-en">Choose the proper words to fill in the blanks.</span>
      </div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 2px;">第一组 Group 1</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "此外"),
          ("B", "节约"),
          ("C", "引起"),
          ("D", "厚"),
          ("E", "举办")
        ])}
      </div>
      <div class="qa-item">（1）{to_ruby("这个时候你还是不要乱说话，否则可能会")}<span class="blank-line-short"></span>{to_ruby("更大的误会。")}</div>
      <div class="qa-item">（2）{to_ruby("为了保护环境，我们学校每年都")}<span class="blank-line-short"></span>{to_ruby("垃圾分类活动。")}</div>
      <div class="qa-item">（3）{to_ruby("老师说我们一定要学好知识、打好基础，")}<span class="blank-line-short"></span>{to_ruby("还要多出去走走，了解市场情况。")}</div>
      <div class="qa-item">（4）{to_ruby("这本书太")}<span class="blank-line-short"></span>{to_ruby("了，一个星期都看不完。")}</div>
      <div class="qa-item">（5）{to_ruby("每个人平时都应该注意")}<span class="blank-line-short"></span>{to_ruby("用水，不要浪费。")}</div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 4px;">第二组 Group 2</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "受不了"),
          ("B", "环保"),
          ("C", "普通话"),
          ("D", "就是"),
          ("E", "摄氏度")
        ])}
      </div>
      <div class="qa-item">
        （6）A：{to_ruby("老师今天怎么一直咳嗽？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line-short"></span>{to_ruby("啊，是不是感冒了？")}
      </div>
      <div class="qa-item">
        （7）A：{to_ruby("北京那天只有零下五")}<span class="blank-line-short"></span>，{to_ruby("你们还是去了长城？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，我们去爬了长城。虽然温度低，但风不大，不觉得冷。")}
      </div>

      <div class="page-footer">116</div>
    </div>
    """
    pages.append(p10_html)

    # =========================================================================
    # PAGE 11 / Textbook 117 (PDF 127)
    # =========================================================================
    p11_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Lesson 10 Southerners just don't get the Northern cold</span>
      </div>

      <div class="qa-item">
        （8）A：{to_ruby("你怎么回来了？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那里太冷了，我实在")}<span class="blank-line-short"></span>{to_ruby("那儿的气候。")}
      </div>
      <div class="qa-item">
        （9）A：{to_ruby("不好意思，我")}<span class="blank-line-short"></span>{to_ruby("说得不太好。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没有啊，我觉得您说得挺好的。")}
      </div>
      <div class="qa-item">
        （10）A：{to_ruby("这些垃圾不能放在一起，不")}<span class="blank-line-short"></span>。<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，我们马上就把它们分好类。")}
      </div>

      <div class="instruction-row" style="margin-top: 8px;">
        <span>{to_ruby("选择合适的内容完成短文。")}</span>
        <span class="instruction-en">Choose the appropriate options to complete the passage.</span>
      </div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "温度能达到二十几度"),
          ("B", "而南方的气候比较好"),
          ("C", "一到冬天"),
          ("D", "还可以去超市买新鲜的水果和菜等")
        ])}
      </div>
      <div class="text-box" style="margin-bottom: 8px; line-height: 2.15;">
        {to_ruby("现在，")}（ 1 ）<span class="blank-line-short"></span>，{to_ruby("越来越多生活在北方，特别是东北的老年人就会到南方生活一段时间。这是因为冬天的北方比较冷，")}（ 2 ）<span class="blank-line-short"></span>，{to_ruby("很暖和，特别是云南、海南的一些城市，")}（ 3 ）<span class="blank-line-short"></span>，{to_ruby("很适合老年人。除了气候，在南方城市的生活和北方没有很大差别，老人平时可以去家附近的公园活动活动，")}（ 4 ）<span class="blank-line-short"></span>。{to_ruby("冬天结束后，老人们才回到自己北方的家。")}
      </div>

      <div class="instruction-row">
        <span>{to_ruby("看图，用词语造句。")}</span>
        <span class="instruction-en">Look at the pictures and write sentences using the given words.</span>
      </div>
      <div style="text-align: center; margin: 4px 0;">
        <img src="file:///{p126_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px;" />
      </div>
      <div style="display: flex; justify-content: space-around; font-size: 13px; font-weight: bold; color: #1b5e20; margin-bottom: 4px;">
        <span>（1）{to_ruby("暖和")}</span>
        <span>（2）{to_ruby("浪费")}</span>
        <span>（3）{to_ruby("后悔")}</span>
      </div>
      <div class="qa-item">（1）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（2）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（3）<span class="blank-line" style="min-width: 90%;"></span></div>

      <div class="page-footer">117</div>
    </div>
    """
    pages.append(p11_html)

    # =========================================================================
    # PAGE 12 / Textbook 118 (PDF 128)
    # =========================================================================
    p12_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("任务活动")} <span class="sec-title-en">Task-Based Activities</span></div>

      <div class="task-box">
        <div class="task-title">👥 {to_ruby("小组讨论")} Group Discussion</div>
        <div class="task-desc">
          {to_ruby("三人一组，说说各自的寒假/暑假旅行计划，包括：打算去哪儿？那里的气候、气温怎么样？根据气候、气温情况，你需要做哪些准备？小组讨论后，选出一位同学向全班介绍大家的计划。")}<br/>
          <span style="font-size: 11px; color: #718096;">Work in groups of three. Discuss your respective winter or summer vacation plans, including: Where do you plan to go? What are the weather and temperature like there? What preparations do you need to make based on the climate and temperature? After the discussion, choose one group member to present your plans to the class.</span>
        </div>
      </div>

      <div class="task-box">
        <div class="task-title">✍️ {to_ruby("写作")} Writing</div>
        <div class="task-desc">
          {to_ruby("自然环境与人们的生活紧密相关，保护环境意义重大。请围绕环境保护的重要性和具体做法写一篇短文，不少于120字。")}<br/>
          <span style="font-size: 11px; color: #718096;">The natural environment is closely related to people's lives, and protecting it is of great significance. Please write a short passage on the importance of environmental protection and specific measures we can take, with at least 120 characters.</span>
        </div>
        <div style="margin-top: 8px; border-bottom: 1px dashed #cbd5e1; height: 24px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 24px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 24px;"></div>
      </div>

      <div class="sec-title">{to_ruby("小语的彩蛋")} <span class="sec-title-en">Xiaoyu's Bonus Content 🎧 10-1</span></div>
      <div class="task-box" style="background: #fdfbf7; border-color: #fde68a;">
        <div style="font-size: 14px; font-weight: bold; color: #92400e; margin-bottom: 4px;">
          ❄️ {to_ruby("哈尔滨的冰雪艺术")} <span style="font-size: 11.5px; font-weight: normal; color: #b45309;">Harbin's Ice and Snow Art</span>
        </div>
        <div style="font-size: 12.6px; line-height: 2.05; color: #374151;">
          {to_ruby("哈尔滨素有“冰城”之美称，每年冬季举办的哈尔滨国际冰雪节是世界上规模最大的冰雪盛会之一。在哈尔滨冰雪大世界，艺术家们用松花江水冻成的巨冰，雕刻成雄伟的城堡、宝塔和各种梦幻景观，配以璀璨炫目的五彩灯光，宛如童话仙境。来自全球各地的游客在此滑冰梯、赏冰雕，尽情体验北国冰雪文化的独特魅力。")}
        </div>
      </div>

      <div class="page-footer">118</div>
    </div>
    """
    pages.append(p12_html)

    # =========================================================================
    # PAGE 13 / Textbook 119 (PDF 129)
    # =========================================================================
    p13_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第10课 南方不懂北方的冷</span>
        <span class="hb-pinyin">Lesson 10 Southerners just don't get the Northern cold</span>
      </div>

      <div class="sec-title">{to_ruby("学习小结")} <span class="sec-title-en">Learning Summary</span></div>
      <div style="font-size: 12.5px; color: #4a5568; line-height: 1.6; margin-bottom: 10px;">
        {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于气候与环境、生活的关系等话题，你能表达了吗？请想一想，填写下边的表格：")}<br/>
        <span style="font-size: 11px; color: #718096;">How much did you learn in this lesson? How many words do you remember? Can you apply the language points from “Xiaoyu's Classroom”? Can you communicate effectively on the topic of the relationship of climate to the environment and life? Please reflect on these questions and complete the table below:</span>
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
              {to_ruby("能使用本课“气温、温度、暖和、摄氏度、植物、气候、环保、垃圾、分类”等词语，谈论气候与环境、生活的关系等话题。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to use key vocabulary from this lesson, such as “气温”, “温度”, “暖和”, “摄氏度”, “植物”, “气候”, “环保”, “垃圾”, and “分类”, to discuss the topic of the relationship of climate to the environment and life.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能理解并运用“说什么/怎么（着）也得……”、“有的是”、“而”、“再次”等语言点。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to understand and apply language points such as “说什么/怎么（着）也得……”, “有的是”, “而”, and “再次”.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能介绍南方和北方的气候差异，以及气候对环境、生活的影响。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to describe the differences in climate between southern and northern China, as well as the impact of climate on the environment and life.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能表达保护环境的重要性和具体做法。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to describe the importance of environmental protection and specific measures.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
        </tbody>
      </table>

      <div style="text-align: right; margin-top: 30px; padding-right: 30px;">
        <img src="file:///{p21_xiaoyu_p}" style="height: 120px; width: auto;" />
      </div>

      <div class="page-footer">119</div>
    </div>
    """
    pages.append(p13_html)

    # Output full HTML
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 10 (Pages 107-119) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_10_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_10_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 13 pages (Lesson 10)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 13)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson10_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

def main():
    build_lesson_10()

if __name__ == "__main__":
    main()
