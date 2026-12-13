# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 6 (Pages 69 to 80 / Textbook 059 to 070)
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
    "看病": [("看", "kàn"), ("病", "bìng")],
    "咳嗽": [("咳", "ké"), ("嗽", "sou")],
    "赶快": [("赶", "gǎn"), ("快", "kuài")],
    "翻译": [("翻", "fān"), ("译", "yì")],
    "厉害": [("厉", "lì"), ("害", "hai")],
    "严重": [("严", "yán"), ("重", "zhòng")],
    "护士": [("护", "hù"), ("士", "shi")],
    "挂号": [("挂", "guà"), ("号", "hào")],
    "排队": [("排", "pái"), ("队", "duì")],
    "性别": [("性", "xìng"), ("别", "bié")],
    "国籍": [("国", "guó"), ("籍", "jí")],
    "大厅": [("大", "dà"), ("厅", "tīng")],
    "家庭": [("家", "jiā"), ("庭", "tíng")],
    "地址": [("地", "dì"), ("址", "zhǐ")],
    "偶尔": [("偶", "ǒu"), ("尔", "ěr")],
    "流行性感冒": [("流", "liú"), ("行", "xíng"), ("性", "xìng"), ("感", "gǎn"), ("冒", "mào")],
    "感冒": [("感", "gǎn"), ("冒", "mào")],
    "体温": [("体", "tǐ"), ("温", "wēn")],
    "打针": [("打", "dǎ"), ("针", "zhēn")],
    "按时": [("按", "àn"), ("时", "shí")],
    "出汗": [("出", "chū"), ("汗", "hàn")],
    "一身汗": [("一", "yì"), ("身", "shēn"), ("汗", "hàn")],
    "感觉": [("感", "gǎn"), ("觉", "jué")],
    "难受": [("难", "nán"), ("受", "shòu")],
    "国际部": [("国", "guó"), ("际", "jì"), ("部", "bù")],
    "普通部": [("普", "pǔ"), ("通", "tōng"), ("部", "bù")],
    "治疗": [("治", "zhì"), ("疗", "liáo")],
    "结果": [("结", "jié"), ("果", "guǒ")],
    "收费": [("收", "shōu"), ("费", "fèi")],
    "情况": [("情", "qíng"), ("况", "kuàng")],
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
p69_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p69_photos.png")).replace("\\", "/")
p70_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p70_photo.png")).replace("\\", "/")
p72_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p72_photo.png")).replace("\\", "/")
p74_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p74_photo.png")).replace("\\", "/")
p76_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p76_photo.png")).replace("\\", "/")
p78_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p78_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p70 = [
    ("①", "咳嗽", "késou", "v.", "cough"),
    ("②", "咳", "ké", "v.", "cough"),
    ("③", "厉害", "lìhai", "adj.", "severe; fierce"),
    ("④", "严重", "yánzhòng", "adj.", "serious; critical"),
    ("⑤", "赶快", "gǎnkuài", "adv.", "without delay; hurry"),
    ("⑥", "陪", "péi", "v.", "accompany"),
    ("⑦", "翻译", "fānyì", "v./n.", "translate; translator"),
]

v_p72 = [
    ("⑧", "护士", "hùshi", "n.", "nurse"),
    ("⑨", "表", "biǎo", "n.", "form; table"),
    ("⑩", "性别", "xìngbié", "n.", "gender; sex"),
    ("⑪", "国籍", "guójí", "n.", "nationality"),
    ("⑫", "家庭", "jiātíng", "n.", "family; household"),
    ("⑬", "地址", "dìzhǐ", "n.", "address"),
    ("⑭", "挂号", "guàhào", "v.", "register (at hospital)"),
    ("⑮", "排队", "páiduì", "v.", "line up; queue"),
    ("⑯", "大厅", "dàtīng", "n.", "lobby; hall"),
]

v_p74 = [
    ("⑰", "偶尔", "ǒu'ěr", "adv./adj.", "occasionally; once in a while"),
    ("⑱", "结果", "jiéguǒ", "n./conj.", "result; outcome"),
    ("⑲", "性", "xìng", "suf.", "-ness; property"),
    ("⑳", "体温", "tǐwēn", "n.", "(body) temperature"),
    ("㉑", "降", "jiàng", "v.", "drop; descend"),
    ("㉒", "光", "guāng", "adv.", "only; merely"),
    ("㉓", "打针", "dǎzhēn", "v.", "give / get injection"),
    ("㉔", "有效", "yǒuxiào", "adj.", "effective; valid"),
    ("㉕", "按时", "ànshí", "adv.", "on time; on schedule"),
    ("㉖", "汗", "hàn", "n.", "sweat"),
    ("㉗", "醒", "xǐng", "v.", "wake up"),
    ("㉘", "感觉", "gǎnjué", "v./n.", "feel; sensation"),
    ("㉙", "低", "dī", "adj.", "low; beneath"),
    ("㉚", "难受", "nánshòu", "adj.", "uncomfortable; sick"),
]

v_p76 = [
    ("㉛", "通", "tōng", "v.", "understand; flow"),
    ("㉜", "过程", "guòchéng", "n.", "process; course"),
    ("㉝", "部", "bù", "n.", "department; division"),
    ("㉞", "收费", "shōufèi", "v./n.", "charge; fee"),
    ("㉟", "情况", "qíngkuàng", "n.", "situation; condition"),
    ("㊱", "好", "hǎo", "conj.", "so as to; in order to"),
    ("㊲", "治疗", "zhìliáo", "v./n.", "treat; therapy"),
    ("㊳", "步", "bù", "n.", "step; pace"),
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

def build_page_69():
    # Textbook 059
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">Lesson 6</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 059</div>
        </div>

        <div class="lesson-banner">
            <div class="lb-num">LESSON 6</div>
            <div class="lb-title-zh">{to_ruby("第六课 我陪你去看病")}</div>
            <div class="lb-title-en">Lesson 6 I will go with you to see the doctor</div>
        </div>

        <div class="obj-card">
            <div class="obj-title">🎯 学习目标 OBJECTIVES</div>
            <div class="obj-item">• 能够听懂并交流身体状况和治疗方案等信息。(Be able to understand and exchange information regarding health conditions and treatment plans.)</div>
            <div class="obj-item">• 能够口头或书面表达就医过程。(Be able to describe the process of seeing a doctor orally or in writing.)</div>
            <div class="obj-item">• 了解在中国看病的基本流程。(Understand the basic procedures for seeing a doctor in China.)</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">热身</span>
            <span class="en">Warm-up</span>
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px;">
            给下面的词语选择对应的图片。Match the words with the pictures.
        </div>

        <div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-bottom: 10px; font-size: 13px; text-align: center;">
            <div><span class="opt-letter">A</span> {to_ruby("汗")}</div>
            <div><span class="opt-letter">B</span> {to_ruby("醒")}</div>
            <div><span class="opt-letter">C</span> {to_ruby("护士")}</div>
            <div><span class="opt-letter">D</span> {to_ruby("打针")}</div>
            <div><span class="opt-letter">E</span> {to_ruby("咳嗽")}</div>
            <div><span class="opt-letter">F</span> {to_ruby("大厅")}</div>
        </div>

        <div style="text-align: center; margin: 8px 0 14px 0;">
            <img src="{p69_photos_p}" style="max-width: 98%; max-height: 175px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 6px;">
            两人一组，根据实际情况互相问答。Work in pairs and ask each other questions based on real-life situations.
        </div>

        <div class="qa-item">
            （1）{to_ruby("你在中国生过病吗？生病后，你是怎么做的？")}
        </div>
        <div class="qa-item">
            （2）{to_ruby("你在中国的医院看过病吗？看病的过程中有没有遇到什么问题？")}
        </div>

        <div class="page-footer">059</div>
    </div>
    """

def build_page_70():
    # Textbook 060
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
                <span class="audio-icon">🔊 6-1 · 6-2</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在家里，白家月躺在床上给李文打电话。")}</div>
            <div class="en">At home, Bai Jiayue was lying in bed, on the phone with Li Wen.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 6-1</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("李文让白家月做什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "在家休息"), ("B", "陪他去医院"), ("C", "去医院检查"), ("D", "给他当翻译")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("白家月担心什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                    {fmt_options([("A", "不知道吃什么药"), ("B", "不知道怎么看病"), ("C", "不知道哪家医院好"), ("D", "身体越来越不舒服")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p70_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("喂，李文，我身体不舒服。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("你怎么了？听你的声音，好像感冒了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("对，我还发烧，一直咳嗽，咳得很厉害。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("那挺严重的，最好赶快去医院检查一下。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("我也这么想，不过我来中国后还没去过医院，不知道怎么在中国的医院看病。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("没关系，我陪你一起去，还能帮你翻译。你在家等一下，我现在就去接你。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("太好了！有你陪着，我就放心多了。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 6-2</span>
            </div>
            {fmt_vocab_table(v_p70, cols=2)}
        </div>

        <div class="page-footer">060</div>
    </div>
    """

def build_page_71():
    # Textbook 061
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("我陪你去看病")}</span>
                <span class="hb-pinyin">· Lesson 6</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 061</div>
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
            (1) {to_ruby("白家月怎么了？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("李文为什么要陪白家月去医院？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("白家月给李文打电话，告诉他自己……，发烧，一直……，还……。李文觉得她病得……，建议她……。不过，白家月来中国后，不知道……。李文让她在家……，说马上去……，去医院，还能帮她……。白家月觉得，有……，她就……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 1</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 形容词“厉害”</div>
            <div class="g-explain">
                形容词“厉害”可以放在动词或形容词的后面，表示程度很高，结构是“动词 + 得 + （副词）+ 厉害”或“形容词 + 得 + 厉害”。<br>
                <span style="font-size: 11px; color: #718096;">
                    The adjective "厉害" placed after a verb or adjective indicates a severe or very high degree: "V + 得 + 厉害" or "Adj + 得 + 厉害".
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("我还发烧，一直咳嗽，咳得很厉害。")}</div>
                <div class="g-ex-item">（2）{to_ruby("我昨天跑步跑多了，今天腿疼得厉害。")}</div>
                <div class="g-ex-item">（3）{to_ruby("这道菜辣得厉害，我吃了一口就不敢再吃了。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("外面刮风了，咱们是现在走还是过一会儿再走？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我看")}<span class="p-blank" style="min-width: 120px;"></span>{to_ruby("，咱们等会儿再走吧。")}
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("我已经咳嗽好几天了，今天还有点儿发烧。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我看你")}<span class="p-blank" style="min-width: 120px;"></span>{to_ruby("，快去医院看看吧。")}
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("你怎么了？哪儿不舒服吗？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我刚吃完冰激凌，现在")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
            </div>
        </div>

        <div class="page-footer">061</div>
    </div>
    """

def build_page_72():
    # Textbook 062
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
                <span class="audio-icon">🔊 6-3 · 6-4</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在医院大厅，李文帮白家月办理看病手续。")}</div>
            <div class="en">In the hospital lobby, Li Wen was helping Bai Jiayue register to see a doctor.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 6-3</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("护士让李文做什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                    {fmt_options([("A", "排队等医生"), ("B", "在大厅休息"), ("C", "把护照交给她"), ("D", "在表上写病人的信息")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("李文要去做什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "挂号"), ("B", "买药"), ("C", "办护照"), ("D", "找医生")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p72_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("护士，您好，我的这位外国朋友生病了，第一次来这里看病，需要怎么做？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("护士")}：</span>
                <span class="dia-txt">{to_ruby("请在这张表上写上病人的姓名、性别、国籍、年龄、电话号码和家庭地址。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("我写好了，您看看，这样可以吗？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("护士")}：</span>
                <span class="dia-txt">{to_ruby("没问题，您拿着病人的护照去挂号吧。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("家月，我去排队挂号，你先在大厅休息，别着急。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("好的，真是太谢谢你了！")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("李文")}：</span>
                <span class="dia-txt">{to_ruby("你跟我有什么好客气的。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 6-4</span>
            </div>
            {fmt_vocab_table(v_p72, cols=2)}
        </div>

        <div class="page-footer">062</div>
    </div>
    """

def build_page_73():
    # Textbook 063
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("我陪你去看病")}</span>
                <span class="hb-pinyin">· Lesson 6</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 063</div>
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
            (1) {to_ruby("李文要在表上写什么？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("李文让白家月做什么？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 2</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 固定格式“（没）有什么（好）X的”</div>
            <div class="g-explain">
                固定格式“（没）有什么（好）X的”表示没有必要做某件事或者有某种感受或状态。<br>
                <span style="font-size: 11px; color: #718096;">
                    The pattern "(没)有什么(好)X的" means there is no need to do something or no reason to have a certain feeling.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("你跟我有什么好客气的。")}</div>
                <div class="g-ex-item">（2）{to_ruby("这种事在网上有很多，没有什么奇怪的。")}</div>
                <div class="g-ex-item">（3）{to_ruby("我觉得这家商场里的东西都很一般，没有什么好买的。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("你怎么这么快就打扫完房间了？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("前天刚打扫过，还很干净，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("你的病严重吗？我特别担心。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("放心吧，我得的只是小感冒，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("你敢一个人看这个电影吗？我陪你一起看吧。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("谢谢你，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
            </div>
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 8px; margin-top: 8px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <div class="lesson-ribbon" style="margin: 0;">
                    <span class="zh">课文三</span>
                    <span class="en">Text 3</span>
                </div>
                <div style="font-size: 11.5px; color: #718096;">
                    <span class="audio-icon">🔊 6-5</span>
                </div>
            </div>
            <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin: 4px 0;">
                {to_ruby("一次看病的经历")} <span style="font-size: 10.8px; color: #718096; font-weight: normal;">A Visit to the Doctor</span>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px;">
                听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 6-5</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("白家月告诉医生什么了？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "她总出汗"), ("B", "她吃过药了"), ("C", "她体温很低"), ("D", "她一直头疼")])}
            </div>
        </div>

        <div class="page-footer">063</div>
    </div>
    """

def build_page_74():
    # Textbook 064
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="margin-bottom: 8px;">
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("第二天，白家月怎么样了？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "头更疼了"), ("B", "更不舒服了"), ("C", "体温变高了"), ("D", "不那么难受了")])}
            </div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("下午白家月去看病了，她告诉医生，自己平时身体不错，偶尔才会生一次病。这次她病得很厉害，头也一直疼，身上一点儿力气都没有。医生给她做了检查，检查结果出来后，发现她得了比较严重的流行性感冒。")}
                </div>
                <div class="article-p">
                    {to_ruby("医生告诉她，现在需要把体温降下来，光吃药恐怕不够，打针会更有效。医生还让她回家以后按时吃药，多喝水，多休息。")}
                </div>
                <div class="article-p">
                    {to_ruby("晚上，白家月睡觉时出了一身汗。第二天醒来时，她感觉头不那么疼了，体温也低了一些，身体不那么难受了。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p74_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 6-6</span>
            </div>
            {fmt_vocab_table(v_p74, cols=2)}
        </div>

        <div class="page-footer">064</div>
    </div>
    """

def build_page_75():
    # Textbook 065
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("我陪你去看病")}</span>
                <span class="hb-pinyin">· Lesson 6</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 065</div>
        </div>

        <div class="section-h2">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("白家月得了什么病？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("医生让白家月做什么？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("下午白家月去看病了，她告诉医生，自己……，偶尔……。这次她……，头也……，身上……。医生给她……，检查结果……，发现她得了……。医生建议她……，因为那样……。医生还让她回家以后……，多……，多……。晚上，白家月睡觉时……。第二天醒来时，她感觉头……，体温……，身体……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 3</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 频率副词“偶尔”</div>
            <div class="g-explain">
                频率副词“偶尔”表示动作或情况发生的次数很少。<br>
                <span style="font-size: 11px; color: #718096;">
                    The adverb of frequency "偶尔" indicates that an action or situation occurs only occasionally or infrequently.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("她告诉医生，自己平时身体不错，偶尔才会生一次病。")}</div>
                <div class="g-ex-item">（2）{to_ruby("他经常在家看电影，偶尔才去电影院看。")}</div>
                <div class="g-ex-item">（3）{to_ruby("我一般都在学校食堂吃饭，偶尔会跟朋友一起出去吃。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("我一般坐公交车，")}<span class="p-blank" style="min-width: 120px;"></span>{to_ruby("来学校。（自行车）")}
                </div>
                <div class="p-item">
                    （2）{to_ruby("我喜欢吃辣的菜，不过")}<span class="p-blank" style="min-width: 140px;"></span>。（甜）
                </div>
                <div class="p-item">
                    （3）{to_ruby("我一般在网上买东西，")}<span class="p-blank" style="min-width: 140px;"></span>。（商场）
                </div>
            </div>
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 8px; margin-top: 8px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <div class="lesson-ribbon" style="margin: 0;">
                    <span class="zh">课文四</span>
                    <span class="en">Text 4</span>
                </div>
                <div style="font-size: 11.5px; color: #718096;">
                    <span class="audio-icon">🔊 6-7</span>
                </div>
            </div>
            <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin: 4px 0;">
                {to_ruby("怎么在中国看病")} <span style="font-size: 10.8px; color: #718096; font-weight: normal;">How to See a Doctor in China</span>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px;">
                快速阅读短文，选择正确答案。Read the passage quickly and choose the correct answer. <span class="audio-icon">🔊 6-7</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("关于国际部里的医生，下列哪项正确？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "更专业"), ("B", "是外国医生"), ("C", "年龄比较大"), ("D", "一般会说英文")])}
            </div>
        </div>

        <div class="page-footer">065</div>
    </div>
    """

def build_page_76():
    # Textbook 066
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="margin-bottom: 8px;">
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("根据课文，在中国看病，怎么做能顺利得到治疗？")} ( &nbsp; )
            </div>
            <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                {fmt_options([("A", "找一个翻译"), ("B", "去国际部看病"), ("C", "按照医生说的做"), ("D", "跟中国朋友一起去")])}
            </div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("外国人第一次在中国看病，可能会担心语言不通，或者觉得看病的过程和自己的国家不同。其实，这些问题都有办法解决。")}
                </div>
                <div class="article-p">
                    {to_ruby("有的医院有国际部，那里的医生一般会说英文，交流比较方便，但是国际部的收费比较高。如果没有特别需要，可以选择普通部，用简单的中文和医生交流。")}
                </div>
                <div class="article-p">
                    {to_ruby("在中国看病要先挂号，然后再去找医生。医生会问病人的情况，有时还会做一些检查，好给出合适的治疗方法。只要按照医生说的一步一步来，一般都可以顺利得到治疗。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p76_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); margin-top: 6px;">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 6-8</span>
            </div>
            {fmt_vocab_table(v_p76, cols=2)}
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 6px; margin-top: 6px;">
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin-bottom: 2px;">
                根据课文内容回答问题。Answer the questions according to the text.
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                （1）{to_ruby("外国人第一次在中国看病，可能会担心什么问题？")}
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                （2）{to_ruby("在中国的医院，看病的过程是怎样的？")}
            </div>
        </div>

        <div class="page-footer">066</div>
    </div>
    """

def build_page_77():
    # Textbook 067
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("我陪你去看病")}</span>
                <span class="hb-pinyin">· Lesson 6</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 067</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 4</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 目的复句“……，好……”</div>
            <div class="g-explain">
                前一分句说明某个动作或情况，后一分句说明其目的（以便利于……）。<br>
                <span style="font-size: 11px; color: #718096;">
                    The first clause describes an action or situation, while the second clause introduced by "好" states its purpose.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("医生有时还会做一些检查，好给出合适的治疗方法。")}</div>
                <div class="g-ex-item">（2）{to_ruby("你们先了解一下情况，好做出决定。")}</div>
                <div class="g-ex-item">（3）{to_ruby("我把电话号码告诉你，以后有什么事好联系我。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("我每天都给家人打电话，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）{to_ruby("你要早点儿准备好材料，")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）{to_ruby("我今天就把工作做完，明天")}<span class="p-blank" style="min-width: 140px;"></span>。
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
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("地址")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("咳嗽")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("赶快")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("护士")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("严重")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            （1）{to_ruby("咱们过去问问")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("，看牙应该去几楼。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （2）{to_ruby("我这两天有点儿")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("，不知道是不是感冒了。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （3）{to_ruby("把你的")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("给我吧，我给你寄点儿东西。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （4）{to_ruby("这个问题很")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("，我们必须马上想办法解决。")}
        </div>
        <div class="qa-item" style="margin-bottom: 5px;">
            （5）{to_ruby("你都发烧好几天了，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("去医院检查一下吧。")}
        </div>

        <div class="page-footer">067</div>
    </div>
    """

def build_page_78():
    # Textbook 068
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; gap: 14px; margin-top: 4px; margin-bottom: 4px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("光")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("醒")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("有效")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("过程")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("情况")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （6）A：{to_ruby("这道菜是怎么做的？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("下次我把做菜的")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("拍下来发给你。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （7）A：{to_ruby("你今天怎么这么饿？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("白天太忙了，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("喝了点儿水，一口饭都没吃。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （8）A：{to_ruby("经理叫你过去，要了解一下最近的工作")}<span class="p-blank" style="min-width: 60px;"></span>。<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，我现在就去他的办公室。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （9）A：{to_ruby("我早上给你打电话，你怎么没接啊？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("昨天睡得太晚了，今天10点才")}<span class="p-blank" style="min-width: 60px;"></span>。
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            （10）A：{to_ruby("你觉得看电影学中文怎么样？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我觉得这种方法很")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("，不但能学语言，还能了解中国文化。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            选择合适的内容完成短文。Choose the appropriate options to complete the passage.
        </div>

        <div style="display: flex; gap: 8px; margin-bottom: 6px; background: #f7fafc; padding: 4px 8px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 11px; justify-content: space-around;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("按时吃药")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("帮你翻译")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("如果感觉身体不舒服")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("检查结果出来以后")}</span>
        </div>

        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.2; margin-bottom: 8px;">
            <span class="p-blank" style="min-width: 80px;"></span>{to_ruby("，最好赶快去医院看看。第一次在中国的医院看病，可以先问护士应该怎么做。一般来说，顺序是先挂号，然后去找医生看病。要是怕听不懂医生说的话，可以找个中国朋友陪你一起去医院，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("看病时，医生会先问你哪儿不舒服，然后给你做一些检查。")}<span class="p-blank" style="min-width: 80px;"></span>{to_ruby("，医生会给出治疗的方法。按照医生说的做，")}<span class="p-blank" style="min-width: 80px;"></span>{to_ruby("，多休息，病就会好得更快。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            看图，用词语造句。Look at the pictures and write sentences using the given words.
        </div>

        <div style="display: flex; justify-content: space-around; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #2e7d32;">
            <div>（1）{to_ruby("排队")}</div>
            <div>（2）{to_ruby("体温")}</div>
            <div>（3）{to_ruby("难受")}</div>
        </div>

        <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p78_photos_p}" style="max-width: 95%; max-height: 85px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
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

        <div class="page-footer">068</div>
    </div>
    """

def build_page_79():
    # Textbook 069
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("我陪你去看病")}</span>
                <span class="hb-pinyin">· Lesson 6</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 069</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">任务活动</span>
            <span class="en">Task-Based Activities</span>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #166534; font-size: 12.5px; margin-bottom: 4px;">
                小组讨论 Group Discussion
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #1e293b; margin-bottom: 4px;">
                {to_ruby("四人一组，讨论各自国家的医疗情况，比如医疗体系、看病流程以及常见病的处理方式等，并向全班简单介绍讨论结果。")}
            </div>
            <div style="font-size: 10.8px; color: #64748b; line-height: 1.4;">
                Work in groups of four. Discuss the medical care in your respective countries, such as the healthcare system, procedures for seeing a doctor, and treatments for common illnesses, and briefly present the results of your discussion to the class.
            </div>
        </div>

        <div style="background: #fffaf0; border: 1px solid #feebc8; border-radius: 6px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #c05621; font-size: 12.5px; margin-bottom: 4px;">
                写作 Writing
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #2d3748; margin-bottom: 4px;">
                {to_ruby("你的一个中国朋友正在你的国家旅行。他/她最近生病了，给你发微信，询问如何在医院看病。请你根据上面讨论的内容，给他/她写回复，不少于120字。")}
            </div>
            <div style="height: 75px; border: 1px dashed #cbd5e0; background: white; border-radius: 4px; padding: 6px; font-size: 11px; color: #a0aec0;">
                （请在此处写下你的短文…… Write your reply here...）
            </div>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px 12px; margin-bottom: 10px;">
            <div style="font-weight: bold; color: #2b6cb0; font-size: 12px; margin-bottom: 3px;">
                🎁 小语的彩蛋 Xiaoyu's Bonus Content <span style="font-size: 11px; color: #718096; font-weight: normal;">🔊 6-1</span>
            </div>
            <div style="font-weight: bold; color: #2d3748; font-size: 12.5px; margin-bottom: 2px;">
                {to_ruby("中医与中国人的日常健康观念")}
            </div>
            <div style="font-size: 11px; color: #718096;">Traditional Chinese Medicine and Chinese People's Everyday Health Beliefs in China</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">学习小结</span>
            <span class="en">Learning Summary</span>
        </div>

        <div style="font-size: 12px; color: #4a5568; line-height: 1.5;">
            {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于医疗的话题，你能表达了吗？请想一想，填写下页表格：")}<br>
            <span style="font-size: 10.8px; color: #718096;">
                How much did you learn in this lesson? How many words do you remember? Can you apply the language points from "Xiaoyu's Classroom"? Can you communicate effectively on the topic of healthcare? Please reflect on these questions and complete the table on the next page:
            </span>
        </div>

        <div class="page-footer">069</div>
    </div>
    """

def build_page_80():
    # Textbook 070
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
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能使用本课“严重、结果、体温、打针、感觉、情况”等词语，谈论医疗话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to use key vocabulary from this lesson, such as “严重”, “结果”, “体温”, “打针”, “感觉”, and “情况”, to discuss the topic of healthcare.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能理解并运用“厉害”“（没）有什么（好）X的”“偶尔”“……，好……”等语言点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to understand and apply language points such as “厉害”, “（没）有什么（好）X的”, “偶尔”, and “……，好……”.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能交流身体状况和看病治疗的话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to discuss topics related to health conditions and medical treatment.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能表达个人的就医过程。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to describe your process of seeing a doctor.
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

        <div class="page-footer">070</div>
    </div>
    """

def main():
    pages = [
        build_page_69(),
        build_page_70(),
        build_page_71(),
        build_page_72(),
        build_page_73(),
        build_page_74(),
        build_page_75(),
        build_page_76(),
        build_page_77(),
        build_page_78(),
        build_page_79(),
        build_page_80(),
    ]

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 6 (Pages 059-070) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_06_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_06_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 6)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson6_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
