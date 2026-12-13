# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 9 (Pages 105 to 116 / Textbook 095 to 106)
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
    "聊天儿": [("聊", "liáo"), ("天", "tiānr")],
    "女孩儿": [("女", "nǚ"), ("孩", "háir")],
    "晚点儿": [("晚", "wǎn"), ("点", "diǎnr")],
    "有点儿": [("有", "yǒu"), ("点", "diǎnr")],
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
    "遇见": [("遇", "yù"), ("见", "jiàn")],
    "刚刚好": [("刚", "gāng"), ("刚", "gāng"), ("好", "hǎo")],
    "爱情": [("爱", "ài"), ("情", "qíng")],
    "友情": [("友", "yǒu"), ("情", "qíng")],
    "浪漫": [("浪", "làng"), ("漫", "màn")],
    "支持": [("支", "zhī"), ("持", "chí")],
    "耐心": [("耐", "nài"), ("心", "xīn")],
    "巧克力": [("巧", "qiǎo"), ("克", "kè"), ("力", "lì")],
    "人生": [("人", "rén"), ("生", "shēng")],
    "祝": [("祝", "zhù")],
    "感动": [("感", "gǎn"), ("动", "dòng")],
    "幽默": [("幽", "yōu"), ("默", "mò")],
    "吸引": [("吸", "xī"), ("引", "yǐn")],
    "当时": [("当", "dāng"), ("时", "shí")],
    "错过": [("错", "cuò"), ("过", "guò")],
    "幸运": [("幸", "xìng"), ("运", "yùn")],
    "幸福": [("幸", "xìng"), ("福", "fú")],
    "尽管": [("尽", "jǐn"), ("管", "guǎn")],
    "性格": [("性", "xìng"), ("格", "gé")],
    "共同": [("共", "gòng"), ("同", "tóng")],
    "责任": [("责", "zé"), ("任", "rèn")],
    "相互": [("相", "xiāng"), ("互", "hù")],
    "理解": [("理", "lǐ"), ("解", "jiě")],
    "印象": [("印", "yìn"), ("象", "xiàng")],
    "实在": [("实", "shí"), ("在", "zài")],
    "阳光": [("阳", "yáng"), ("光", "guāng")],
    "负责": [("负", "fù"), ("责", "zé")],
    "积极": [("积", "jī"), ("极", "jí")],
    "此": [("此", "cǐ")],
    "从此": [("从", "cóng"), ("此", "cǐ")],
    "产生": [("产", "chǎn"), ("生", "shēng")],
    "美好": [("美", "měi"), ("好", "hǎo")],
    "精彩": [("精", "jīng"), ("彩", "cǎi")],
    "感情": [("感", "gǎn"), ("情", "qíng")],
    "深": [("深", "shēn")],
    "经营": [("经", "jīng"), ("营", "yíng")],
    "对方": [("对", "duì"), ("方", "fāng")],
    "感受": [("感", "gǎn"), ("受", "shòu")],
    "尤其": [("尤", "yóu"), ("其", "qí")],
    "日子": [("日", "rì"), ("子", "zi")],
    "从来": [("从", "cóng"), ("来", "lái")],
    "哪能": [("哪", "nǎ"), ("能", "néng")],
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
p105_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p105_photos.png")).replace("\\", "/")
p106_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p106_photo.png")).replace("\\", "/")
p108_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p108_photo.png")).replace("\\", "/")
p110_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p110_photo.png")).replace("\\", "/")
p112_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p112_photo.png")).replace("\\", "/")
p114_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p114_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p106 = [
    ("①", "祝", "zhù", "v.", "wish"),
    ("②", "巧克力", "qiǎokèlì", "n.", "chocolate"),
    ("③", "感动", "gǎndòng", "adj./v.", "moved; move"),
    ("④", "浪漫", "làngmàn", "adj.", "romantic"),
    ("⑤", "幽默", "yōumò", "adj.", "humorous"),
    ("⑥", "耐心", "nàixīn", "adj./n.", "patient; patience"),
    ("⑦", "吸引", "xīyǐn", "v.", "attract"),
    ("⑧", "当时", "dāngshí", "n.", "that time"),
    ("⑨", "错过", "cuòguò", "v.", "miss"),
    ("⑩", "幸运", "xìngyùn", "adj./n.", "fortunate; fortune"),
]

v_p108 = [
    ("⑪", "幸福", "xìngfú", "adj./n.", "happy; happiness"),
    ("⑫", "尽管", "jǐnguǎn", "conj.", "though"),
    ("⑬", "性格", "xìnggé", "n.", "character"),
    ("⑭", "共同", "gòngtóng", "adj.", "common"),
    ("⑮", "责任", "zérèn", "n.", "responsibility"),
    ("⑯", "相互", "xiānghù", "adv.", "mutually; each other"),
    ("⑰", "理解", "lǐjiě", "v.", "understand"),
    ("⑱", "支持", "zhīchí", "v.", "support"),
]

v_p110 = [
    ("⑲", "印象", "yìnxiàng", "n.", "impression"),
    ("⑳", "实在", "shízài", "adj./adv.", "honest, dependable; really"),
    ("㉑", "阳光", "yángguāng", "adj./n.", "sunny; sunshine"),
    ("㉒", "负责", "fùzé", "adj./v.", "responsible; be responsible for"),
    ("㉓", "积极", "jījí", "adj.", "active"),
    ("㉔", "此", "cǐ", "pron.", "this"),
    ("㉕", "从此", "cóngcǐ", "adv.", "from then/now on"),
    ("㉖", "产生", "chǎnshēng", "v.", "arise; produce"),
    ("㉗", "爱情", "àiqíng", "n.", "love"),
    ("㉘", "间", "jiān", "n.", "space between"),
    ("㉙", "友情", "yǒuqíng", "n.", "friendship"),
    ("㉚", "美好", "měihǎo", "adj.", "good; fine"),
]

v_p112 = [
    ("㉛", "人生", "rénshēng", "n.", "life"),
    ("㉜", "精彩", "jīngcǎi", "adj.", "wonderful"),
    ("㉝", "感情", "gǎnqíng", "n.", "affection; love"),
    ("㉞", "深", "shēn", "adj.", "intimate; deep"),
    ("㉟", "经营", "jīngyíng", "v.", "plan and manage"),
    ("㊱", "对方", "duìfāng", "n.", "other party"),
    ("㊲", "感受", "gǎnshòu", "n./v.", "feeling; feel"),
    ("㊳", "尤其", "yóuqí", "adv.", "especially"),
    ("㊴", "日子", "rìzi", "n.", "life; day"),
    ("㊵", "从来", "cónglái", "adv.", "always"),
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

def build_lesson_09():
    pages = []

    # =========================================================================
    # PAGE 1 / Textbook 095 (PDF 105)
    # =========================================================================
    p1_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第9课 遇见你，刚刚好</span>
        <span class="hb-pinyin">Dì 9 Kè  Yùjiàn nǐ, gānggānghǎo</span>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 9</div>
        <div class="lb-title-zh">{to_ruby("遇见你，刚刚好")}</div>
        <div class="lb-title-en">Meeting you, just perfect</div>
      </div>

      <div class="sec-title">{to_ruby("目标")} <span class="sec-title-en">Objectives</span></div>
      <div class="obj-box">
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够听懂并交流关于爱情、友情的话题。")}</div>
          <div class="obj-en">Be able to understand and discuss topics related to love and friendship.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够口头或书面表达爱情、友情的价值或意义。")}</div>
          <div class="obj-en">Be able to explain the value or significance of love and friendship orally or in writing.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("了解中国人的爱情观、友情观。")}</div>
          <div class="obj-en">Understand Chinese views on love and friendship.</div>
        </div>
      </div>

      <div class="sec-title">{to_ruby("热身")} <span class="sec-title-en">Warm-Up</span></div>
      <div class="instruction-row">
        <span>{to_ruby("给下面的词语选择对应的图片。")}</span>
        <span class="instruction-en">Match the words with the pictures.</span>
      </div>

      <div class="opt-grid">
        {fmt_options([
          ("A", "浪漫"),
          ("B", "人生"),
          ("C", "巧克力"),
          ("D", "支持"),
          ("E", "耐心"),
          ("F", "祝")
        ])}
      </div>

      <div style="text-align: center; margin: 10px 0;">
        <img src="file:///{p105_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);" />
      </div>

      <div class="instruction-row">
        <span>{to_ruby("两人一组，根据实际情况互相问答。")}</span>
        <span class="instruction-en">Work in pairs and ask each other questions based on real-life situations.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("生日这天你一般都怎么过？")}</div>
      <div class="qa-item">（2）{to_ruby("你和好朋友是怎么认识的？你们经常见面吗？")}</div>

      <div class="page-footer">095</div>
    </div>
    """
    pages.append(p1_html)

    # =========================================================================
    # PAGE 2 / Textbook 096 (PDF 106)
    # =========================================================================
    p2_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文1")} <span class="sec-title-en">Text 1</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("在餐馆里，李文给白家月过生日。")} <span style="font-size: 11px; color: #718096;">At a restaurant, Li Wen was celebrating Bai Jiayue's birthday.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 9-1</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("白家月过生日时，李文送了什么生日礼物？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("水果")}</span>
          <span>B {to_ruby("生日蛋糕")}</span>
          <span>C {to_ruby("花和巧克力")}</span>
          <span>D {to_ruby("什么都没送")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("白家月认为李文是个什么样的人？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("非常负责")}</span>
          <span>B {to_ruby("没有耐心")}</span>
          <span>C {to_ruby("喜欢运动")}</span>
          <span>D {to_ruby("特别幽默")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("家月，给你的，祝你生日快乐！")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("啊，好漂亮的花！还有巧克力！你怎么知道我喜欢这个巧克力？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("上次咱们去超市，看你拿起来看了看又放下了，我就记住了。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("好感动！我不说你也懂我在想什么，你真是细心又浪漫。其实刚认识不久，你的幽默与耐心就很吸引我，不过我当时也只把你当普通朋友。如果你没有一直找我聊天儿，我们可能就错过了。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("我终于遇见了对的人，哪能错过呢？")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("遇见你，我也觉得很幸运。")}</div>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p106_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 9-2
          </div>
          {fmt_vocab_table(v_p106)}
        </div>
      </div>

      <div class="page-footer">096</div>
    </div>
    """
    pages.append(p2_html)

    # =========================================================================
    # PAGE 3 / Textbook 097 (PDF 107)
    # =========================================================================
    p3_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第9课 遇见你，刚刚好</span>
        <span class="hb-pinyin">Lesson 9 Meeting you, just perfect</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("李文是怎么知道白家月喜欢那个巧克力的？")}</div>
      <div class="qa-item">（2）{to_ruby("白家月是怎么被李文吸引住的？")}</div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="margin-bottom: 12px;">
        {to_ruby("白家月……时，李文给她买了……和……。李文告诉她，上次……时，看到白家月拿起了这个巧克力……，他就记住了。白家月特别……，觉得自己不说李文也……，他真是个……的人。白家月告诉李文，其实刚认识不久，李文的……就很吸引她，不过她当时也只把李文……。如果李文没有……，他们可能……。李文认为自己终于……，遇见李文，白家月也……。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("紧缩复句“不……也……”")}</div>
        <div class="gc-title-en">Contracted Complex Sentence “不……也……”</div>
        <div class="gc-desc">
          紧缩复句“不……也……”表示即使在某种否定条件下，后边的结果仍然是确定的。口语中常用。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The contracted complex sentence “不……也……” indicates that even if under a negative condition, the subsequent result remains certain. It is commonly used in spoken Chinese. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("我不说你也懂我在想什么。")}</div>
        <div class="gc-example">（2）{to_ruby("他不复习也能考出好成绩。")}</div>
        <div class="gc-example">（3）{to_ruby("我很清楚他为什么生气，不问我也知道。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("昨天你怎么没吃晚饭？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我中午吃得太饱了，晚上")}<span class="blank-line" style="min-width: 180px;"></span>{to_ruby("也不饿。")}
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("你不用查一下地址吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("我上个月刚去过，还记得。")}
      </div>
      <div class="qa-item">
        （3）A：{to_ruby("你中午不休息一会儿吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我早上喝了一杯咖啡，")}<span class="blank-line" style="min-width: 200px;"></span>。
      </div>

      <div class="page-footer">097</div>
    </div>
    """
    pages.append(p3_html)

    # =========================================================================
    # PAGE 4 / Textbook 098 (PDF 108)
    # =========================================================================
    p4_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文2")} <span class="sec-title-en">Text 2</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("在家里，王一雪和刘明谈论王一飞和杨同乐的婚姻。")} <span style="font-size: 11px; color: #718096;">At home, Wang Yixue and Liu Ming were talking about Wang Yifei and Yang Tongle's marriage.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 9-3</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("王一飞和杨同乐结婚后怎么样？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("比较高兴")}</span>
          <span>B {to_ruby("不太适应")}</span>
          <span>C {to_ruby("非常幸福")}</span>
          <span>D {to_ruby("不太开心")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("刘明对王一飞和杨同乐有什么希望？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("互相学习")}</span>
          <span>B {to_ruby("相互理解与支持")}</span>
          <span>C {to_ruby("有更多共同爱好")}</span>
          <span>D {to_ruby("把爱情放在第一位")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一雪")}：</div>
            <div class="speech-text">{to_ruby("看到一飞和同乐结婚后这么幸福，我这个介绍人也特别开心。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("刘明")}：</div>
            <div class="speech-text">{to_ruby("是啊，同乐是你的好朋友，一飞是你妹妹，你都很了解。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一雪")}：</div>
            <div class="speech-text">{to_ruby("嗯，他们尽管性格不同，但是有很多共同爱好。特别是同乐人好，性格也好，很有责任感。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("刘明")}：</div>
            <div class="speech-text">{to_ruby("是的，一飞也算在对的时间遇到了对的人。后边的路还很长，希望他们能一直相互理解、相互支持。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("王一雪")}：</div>
            <div class="speech-text">{to_ruby("我了解同乐，更了解一飞，相信他们会一直走下去的。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("刘明")}：</div>
            <div class="speech-text">{to_ruby("祝他们越来越幸福。")}</div>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p108_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 9-4
          </div>
          {fmt_vocab_table(v_p108)}
        </div>
      </div>

      <div class="page-footer">098</div>
    </div>
    """
    pages.append(p4_html)

    # =========================================================================
    # PAGE 5 / Textbook 099 (PDF 109)
    # =========================================================================
    p5_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第9课 遇见你，刚刚好</span>
        <span class="hb-pinyin">Lesson 9 Meeting you, just perfect</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("杨同乐和王一飞为什么能成为夫妻？")}</div>
      <div class="qa-item">（2）{to_ruby("王一雪为什么说她相信杨同乐和王一飞“会一直走下去的”？")}</div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("转折复句“尽管……，但是/可是……”")}</div>
        <div class="gc-title-en">Adversative Complex Sentence “尽管……，但是/可是……”</div>
        <div class="gc-desc">
          复句“尽管……，但是/可是……”表示转折。“尽管”表示“虽然”，用于引出某种情况，“但是、可是”引出相反的情况或结果。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The complex sentence “尽管……，但是/可是……” indicates a turn in meaning. “尽管” means “though” and is used to introduce a certain situation, while “但是” or “可是” introduces an opposite situation or result. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("他们尽管性格不同，但是有很多共同爱好。")}</div>
        <div class="gc-example">（2）{to_ruby("尽管时间紧张、压力很大，但是他们还是完成了任务。")}</div>
        <div class="gc-example">（3）{to_ruby("尽管她已经很累了，可是还是很耐心地给女儿读睡前故事。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("今天和老同学的聚餐怎么样？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("尽管很久没见了，")}<span class="blank-line" style="min-width: 260px;"></span>。
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("你们坐上飞机了吧？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，")}<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("但是我们最后还是坐上了飞机。")}
      </div>
      <div class="qa-item">
        （3）A：{to_ruby("你最后买那台电脑了吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line" style="min-width: 320px;"></span>。
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 12px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文3 杨同乐的双份幸运")} <span class="sec-title-en">Text 3 Yang Tongle's Double Fortune</span></div>
      <div class="instruction-row">
        <span>{to_ruby("听课文，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the text and choose the correct answer. 🎧 9-5</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("杨同乐是什么时候认识王一雪的？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("打篮球时")}</span>
          <span>B {to_ruby("看电影时")}</span>
          <span>C {to_ruby("来公司后")}</span>
          <span>D {to_ruby("来公司前")}</span>
        </div>
      </div>

      <div class="page-footer">099</div>
    </div>
    """
    pages.append(p5_html)

    # =========================================================================
    # PAGE 6 / Textbook 100 (PDF 110)
    # =========================================================================
    p6_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="qa-item" style="margin-bottom: 8px;">
        （2）{to_ruby("王一雪和杨同乐是怎么熟悉起来的？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 24px; margin-left: 20px;">
          <span>A {to_ruby("一起开会")}</span>
          <span>B {to_ruby("一起出差")}</span>
          <span>C {to_ruby("一起做项目")}</span>
          <span>D {to_ruby("一起吃午饭")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("王一雪比杨同乐更早进入公司。杨同乐刚来不久，王一雪对他印象就非常好：人很实在，性格阳光，工作负责，表现积极……后来他们一起出了次差，此次出差，让两人熟悉了起来，从此成了好朋友。一次聊天儿时，王一雪了解到杨同乐还没女朋友，正好自己的妹妹王一飞也没有男朋友，于是王一雪就把王一飞介绍给了他。")}<br/><br/>
            {to_ruby("杨同乐和王一飞认识后，很聊得来，两人之间慢慢产生了爱情，最后成了夫妻。杨同乐说自己很幸运，和王一雪这份同事间的友情，给他带来了美好的爱情。")}
          </div>

          <div class="instruction-row">
            <span>{to_ruby("大声朗读课文。")}</span>
            <span class="instruction-en">Read the text aloud.</span>
          </div>

          <div class="instruction-row">
            <span>{to_ruby("根据课文内容回答问题。")}</span>
            <span class="instruction-en">Answer the questions according to the text.</span>
          </div>
          <div class="qa-item">（1）{to_ruby("杨同乐进入公司后，王一雪对他的印象怎么样？")}</div>
          <div class="qa-item">（2）{to_ruby("杨同乐为什么感觉自己很幸运？")}</div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p110_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 9-6
          </div>
          {fmt_vocab_table(v_p110)}
        </div>
      </div>

      <div class="page-footer">100</div>
    </div>
    """
    pages.append(p6_html)

    # =========================================================================
    # PAGE 7 / Textbook 101 (PDF 111)
    # =========================================================================
    p7_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第9课 遇见你，刚刚好</span>
        <span class="hb-pinyin">Lesson 9 Meeting you, just perfect</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="margin-bottom: 12px; line-height: 2.15;">
        {to_ruby("王一雪比杨同乐……。杨同乐刚来不久，王一雪对他……：人人……，性格……，工作……，表现积极……后来他们一起……，此次出差，让两人……，从此……。一次聊天儿时，王一雪了解到……，正好自己的妹妹王一飞……，于是王一雪就……。杨同乐和王一飞认识后，……，两人之间……，最后……。杨同乐说……，和王一雪这份……，给他带来了……。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("指示代词“此”")}</div>
        <div class="gc-title-en">Demonstrative Pronoun “此”</div>
        <div class="gc-desc">
          指示代词“此”表示“这、这个”，多用于书面语或正式场合。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The demonstrative pronoun “此” means “this” or “this one”, and is primarily used in written Chinese or formal settings. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("此次出差，让两人熟悉了起来，从此成了好朋友。")}</div>
        <div class="gc-example">（2）{to_ruby("此人聪明、有能力，一定能顺利完成任务。")}</div>
        <div class="gc-example">（3）{to_ruby("此材料很重要，必须直接交给他。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("此项（xiàng, item）工作交给你，")}<span class="blank-line" style="min-width: 180px;"></span>。（{to_ruby("负责")}）
      </div>
      <div class="qa-item">
        （2）{to_ruby("很幸运此生")}<span class="blank-line" style="min-width: 220px;"></span>。（{to_ruby("错过")}）
      </div>
      <div class="qa-item">
        （3）<span class="blank-line" style="min-width: 140px;"></span>{to_ruby("地点是校图书馆。")}（{to_ruby("活动")}）
      </div>

      <div class="page-footer">101</div>
    </div>
    """
    pages.append(p7_html)

    # =========================================================================
    # PAGE 8 / Textbook 102 (PDF 112)
    # =========================================================================
    p8_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("课文4 爱更需要经营")} <span class="sec-title-en">Text 4 Love Needs to Be Nurtured Even More 🎧 9-7</span></div>
      <div class="instruction-row">
        <span>{to_ruby("快速阅读短文，选择正确答案。")}</span>
        <span class="instruction-en">Read the passage quickly and choose the correct answer.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("李文是在哪儿遇见白家月的？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("饭馆里")}</span>
          <span>B {to_ruby("超市里")}</span>
          <span>C {to_ruby("校园里")}</span>
          <span>D {to_ruby("书店外")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("“遇见你，刚刚好”是什么意思？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 14px; margin-left: 20px;">
          <span>A {to_ruby("刚刚才认识你")}</span>
          <span>B {to_ruby("遇到你时天气刚刚好")}</span>
          <span>C {to_ruby("在合适的地点遇见你")}</span>
          <span>D {to_ruby("在合适的时间遇到合适的人")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("李文在校园里遇见白家月，从此，他们的人生变得更加精彩；王一飞和杨同乐通过王一雪介绍认识后，感情越来越深，最后两人幸福地走到了一起。")}<br/><br/>
            {to_ruby("在我看来，遇见爱情的方式并不重要，重要的是在合适的时间遇到了合适的人。遇见你，刚刚好。不过美好的遇见只是爱的开始，爱更需要经营。在一段感情中，两个人要多关注对方的感受，尤其是结婚后，更要共同经营好家庭，日子才能越过越好。爱，从来都是相互尊重、理解与支持，不是吗？")}
          </div>

          <div class="instruction-row">
            <span>{to_ruby("大声朗读课文。")}</span>
            <span class="instruction-en">Read the text aloud.</span>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p112_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 9-8
          </div>
          {fmt_vocab_table(v_p112)}
        </div>
      </div>

      <div class="page-footer">102</div>
    </div>
    """
    pages.append(p8_html)

    # =========================================================================
    # PAGE 9 / Textbook 103 (PDF 113)
    # =========================================================================
    p9_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第9课 遇见你，刚刚好</span>
        <span class="hb-pinyin">Lesson 9 Meeting you, just perfect</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("遇见爱情的方式并不重要，重要的是什么？")}</div>
      <div class="qa-item">（2）{to_ruby("爱需要怎样经营？")}</div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("时间副词“从来”")}</div>
        <div class="gc-title-en">Adverb of Time “从来”</div>
        <div class="gc-desc">
          时间副词“从来”指从过去到现在一直如此。常用在否定句中，有时也用于肯定句中。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The adverb of time “从来” indicates that something has always been the case from the past to the present. It is often used in negative sentences and sometimes in affirmative sentences. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("爱，从来都是相互尊重、理解与支持，不是吗？")}</div>
        <div class="gc-example">（2）{to_ruby("我从来没见过这个颜色的花，它叫什么名字啊？")}</div>
        <div class="gc-example">（3）{to_ruby("我从来不喜欢一个人旅游，每次都要和家人或朋友一起去。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("她性格很好，")}<span class="blank-line" style="min-width: 280px;"></span>。
      </div>
      <div class="qa-item">
        （2）{to_ruby("我住的地方离公司很近，")}<span class="blank-line" style="min-width: 240px;"></span>。
      </div>
      <div class="qa-item">
        （3）{to_ruby("这个习惯他一直坚持到现在，")}<span class="blank-line" style="min-width: 220px;"></span>。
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
          ("A", "祝"),
          ("B", "尤其"),
          ("C", "性格"),
          ("D", "吸引"),
          ("E", "负责")
        ])}
      </div>
      <div class="qa-item">（1）{to_ruby("这次比赛")}<span class="blank-line-short"></span>{to_ruby("了很多同学参加，大家都表现得非常积极。")}</div>
      <div class="qa-item">（2）{to_ruby("我特别喜欢吃水果，")}<span class="blank-line-short"></span>{to_ruby("喜欢吃香蕉。")}</div>
      <div class="qa-item">（3）{to_ruby("今天是妈妈的生日，我和爸爸给她买了生日蛋糕，一起给她唱生日歌，")}<span class="blank-line-short"></span>{to_ruby("她永远年轻、美丽。")}</div>
      <div class="qa-item">（4）{to_ruby("人要对自己说过的话")}<span class="blank-line-short"></span>，{to_ruby("说到就一定要做到。")}</div>
      <div class="qa-item">（5）{to_ruby("这位新同事做事积极，")}<span class="blank-line-short"></span>{to_ruby("也很好，大家都很喜欢她。")}</div>

      <div class="page-footer">103</div>
    </div>
    """
    pages.append(p9_html)

    # =========================================================================
    # PAGE 10 / Textbook 104 (PDF 114)
    # =========================================================================
    p10_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 2px;">第二组 Group 2</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "日子"),
          ("B", "感受"),
          ("C", "感情"),
          ("D", "深"),
          ("E", "爱情")
        ])}
      </div>
      <div class="qa-item">
        （6）A：{to_ruby("他们夫妻两人的")}<span class="blank-line-short"></span>{to_ruby("一直特别好。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，他们家真是一个幸福的家庭。")}
      </div>
      <div class="qa-item">
        （7）A：{to_ruby("你结婚的")}<span class="blank-line-short"></span>{to_ruby("定了（dìng, set）吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("嗯，定在了下周六，到时候你一定要来啊！")}
      </div>
      <div class="qa-item">
        （8）A：{to_ruby("我希望自己遇见的")}<span class="blank-line-short"></span>{to_ruby("简单、美好，你呢？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我的想法和你一样，我也希望遇到简单的人，结婚后过简单的日子。")}
      </div>
      <div class="qa-item">
        （9）A：{to_ruby("我记得第一次看这个电影时，我都感动得哭了。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("嗯，我对它的印象也很")}<span class="blank-line-short"></span>。
      </div>
      <div class="qa-item">
        （10）A：{to_ruby("看完刚才的足球比赛，你有什么")}<span class="blank-line-short"></span>？<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我觉得球员们踢得很精彩，尤其是8号，表现特别好。")}
      </div>

      <div class="instruction-row" style="margin-top: 8px;">
        <span>{to_ruby("选择合适的内容完成短文。")}</span>
        <span class="instruction-en">Choose the appropriate options to complete the passage.</span>
      </div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "于是她们相互加了微信"),
          ("B", "后来去了不同城市上大学"),
          ("C", "尽管这么多年过去了"),
          ("D", "她看了好一会儿")
        ])}
      </div>
      <div class="text-box" style="margin-bottom: 8px; line-height: 2.15;">
        {to_ruby("去年，我刷短视频（shìpín, video clip）时看到有个人发了很多老照片，照片里有个女孩儿特别像我妈妈。我给妈妈看了这个视频，")}（ 1 ）<span class="blank-line-short"></span>，{to_ruby("说那就是她。原来那些照片是她和她以前的好朋友小江一起拍的。她们从小一起长大，")}（ 2 ）<span class="blank-line-short"></span>，{to_ruby("从此就慢慢失去了联系。我跟发视频的人联系了一下，对方马上向我要了妈妈的微信号，")}（ 3 ）<span class="blank-line-short"></span>。{to_ruby("从此，她们常在网上聊天儿，好像回到了年轻时。妈妈说，")}（ 4 ）<span class="blank-line-short"></span>，{to_ruby("但是她们还能联系上，而且美好的友情还在，她觉得很幸运。")}
      </div>

      <div class="instruction-row">
        <span>{to_ruby("看图，用词语造句。")}</span>
        <span class="instruction-en">Look at the pictures and write sentences using the given words.</span>
      </div>
      <div style="text-align: center; margin: 4px 0;">
        <img src="file:///{p114_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px;" />
      </div>
      <div style="display: flex; justify-content: space-around; font-size: 13px; font-weight: bold; color: #1b5e20; margin-bottom: 4px;">
        <span>（1）{to_ruby("精彩")}</span>
        <span>（2）{to_ruby("友情")}</span>
        <span>（3）{to_ruby("错过")}</span>
      </div>
      <div class="qa-item">（1）<span class="blank-line" style="min-width: 90%;"></span></div>

      <div class="page-footer">104</div>
    </div>
    """
    pages.append(p10_html)

    # =========================================================================
    # PAGE 11 / Textbook 105 (PDF 115)
    # =========================================================================
    p11_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第9课 遇见你，刚刚好</span>
        <span class="hb-pinyin">Lesson 9 Meeting you, just perfect</span>
      </div>

      <div class="qa-item">（2）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（3）<span class="blank-line" style="min-width: 90%;"></span></div>

      <div class="sec-title" style="margin-top: 10px;">{to_ruby("任务活动")} <span class="sec-title-en">Task-Based Activities</span></div>

      <div class="task-box">
        <div class="task-title">👥 {to_ruby("小组讨论")} Group Discussion</div>
        <div class="task-desc">
          {to_ruby("两人一组，对比你们国家的人和中国人的爱情观或友情观有哪些相同的地方，有哪些不同的地方，填写在下面的表格中。填好后，选出一位同学向全班介绍你们讨论的内容。")}<br/>
          <span style="font-size: 11px; color: #718096;">Work in pairs. Compare the similarities and differences in views on love or friendship between people in your country and Chinese people, and fill in the table below. Then, choose one of you to share your discussion with the class.</span>
        </div>
        <table style="width: 100%; border-collapse: collapse; margin-top: 8px; border: 1px solid #cbd5e1; font-size: 12.5px;">
          <thead>
            <tr style="background: #f1f8e9; color: #1b5e20;">
              <th style="border: 1px solid #cbd5e1; padding: 6px;"></th>
              <th style="border: 1px solid #cbd5e1; padding: 6px; width: 45%;">{to_ruby("中国人")}</th>
              <th style="border: 1px solid #cbd5e1; padding: 6px; width: 45%;">{to_ruby("我们国家的人")}</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td style="border: 1px solid #cbd5e1; padding: 12px 6px; font-weight: bold; text-align: center; background: #fafafa;">{to_ruby("相同点")}</td>
              <td style="border: 1px solid #cbd5e1; padding: 12px 6px;"></td>
              <td style="border: 1px solid #cbd5e1; padding: 12px 6px;"></td>
            </tr>
            <tr>
              <td style="border: 1px solid #cbd5e1; padding: 12px 6px; font-weight: bold; text-align: center; background: #fafafa;">{to_ruby("不同点")}</td>
              <td style="border: 1px solid #cbd5e1; padding: 12px 6px;"></td>
              <td style="border: 1px solid #cbd5e1; padding: 12px 6px;"></td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="task-box">
        <div class="task-title">✍️ {to_ruby("写作")} Writing</div>
        <div class="task-desc">
          {to_ruby("请根据课文内容写一篇短文，说说你对爱情或友情的看法，不少于120字。")}<br/>
          <span style="font-size: 11px; color: #718096;">Write a short passage based on the texts in this lesson to express your views on love or friendship, with at least 120 characters.</span>
        </div>
        <div style="margin-top: 8px; border-bottom: 1px dashed #cbd5e1; height: 24px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 24px;"></div>
        <div style="border-bottom: 1px dashed #cbd5e1; height: 24px;"></div>
      </div>

      <div class="sec-title">{to_ruby("小语的彩蛋")} <span class="sec-title-en">Xiaoyu's Bonus Content 🎧 9-1</span></div>
      <div class="task-box" style="background: #fdfbf7; border-color: #fde68a;">
        <div style="font-size: 14px; font-weight: bold; color: #92400e; margin-bottom: 4px;">
          💒 {to_ruby("中国人的婚礼仪式")} <span style="font-size: 11.5px; font-weight: normal; color: #b45309;">Wedding Ceremonies in China</span>
        </div>
        <div style="font-size: 12.6px; line-height: 2.05; color: #374151;">
          {to_ruby("在中国传统文化中，红色代表吉祥、喜庆，因此传统的中国婚礼通常以红色为主色调，新娘穿秀禾服或大红旗袍。如今，许多年轻人选择中西结合的方式，既有浪漫的白色婚纱仪式，也有向父母敬茶、表达感恩与孝顺的传统环节。亲朋好友齐聚一堂，送上红包和美好祝愿，共同分享新人的幸福喜悦。")}
        </div>
      </div>

      <div class="page-footer">105</div>
    </div>
    """
    pages.append(p11_html)

    # =========================================================================
    # PAGE 12 / Textbook 106 (PDF 116)
    # =========================================================================
    p12_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4上 &nbsp; New HSK Course 4A</span>
      </div>

      <div class="sec-title">{to_ruby("学习小结")} <span class="sec-title-en">Learning Summary</span></div>
      <div style="font-size: 12.5px; color: #4a5568; line-height: 1.6; margin-bottom: 10px;">
        {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于爱情和友情的话题，你能表达了吗？请想一想，填写下边的表格：")}<br/>
        <span style="font-size: 11px; color: #718096;">How much did you learn in this lesson? How many words do you remember? Can you apply the language points from “Xiaoyu's Classroom”? Can you communicate effectively on the topic of love and friendship? Please reflect on these questions and complete the table below:</span>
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
              {to_ruby("能使用本课“幸运、幸福、责任、爱情、友情、美好、感情、日子”等词语，谈论爱情和友情的话题。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to use key vocabulary from this lesson, such as “幸运”, “幸福”, “责任”, “爱情”, “友情”, “美好”, “感情”, and “日子”, to discuss the topic of love and friendship.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能理解并运用“不……也……”、“尽管……，但是/可是……”、“此”、“从来”等语言点。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to understand and apply language points such as “不……也……”, “尽管……，但是/可是……”, “此”, and “从来”.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能表达关于爱情和友情的想法。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to express your views on love and friendship.</span>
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

      <div class="page-footer">106</div>
    </div>
    """
    pages.append(p12_html)

    # Output full HTML
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 9 (Pages 095-106) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_09_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_09_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 9)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson9_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

def main():
    build_lesson_09()

if __name__ == "__main__":
    main()
