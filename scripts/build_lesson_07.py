# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 7 (Pages 81 to 92 / Textbook 071 to 082)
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
    "优缺点": [("优", "yōu"), ("缺", "quē"), ("点", "diǎn")],
    "优点": [("优", "yōu"), ("点", "diǎn")],
    "缺点": [("缺", "quē"), ("点", "diǎn")],
    "效果": [("效", "xiào"), ("果", "guǒ")],
    "实际": [("实", "shí"), ("际", "jì")],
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
p81_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p81_photos.png")).replace("\\", "/")
p82_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p82_photo.png")).replace("\\", "/")
p84_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p84_photo.png")).replace("\\", "/")
p86_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p86_photo.png")).replace("\\", "/")
p88_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p88_photo.png")).replace("\\", "/")
p90_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p90_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p82 = [
    ("①", "打扰", "dǎrǎo", "v.", "disturb; trouble"),
    ("②", "市场", "shìchǎng", "n.", "market"),
    ("③", "调查", "diàochá", "v./n.", "survey; investigate"),
    ("④", "计划", "jìhuà", "n./v.", "plan; project"),
    ("⑤", "内容", "nèiróng", "n.", "content"),
    ("⑥", "改", "gǎi", "v.", "change; correct"),
    ("⑦", "细心", "xìxīn", "adj.", "careful; attentive"),
    ("⑧", "客户", "kèhù", "n.", "client; customer"),
    ("⑨", "真正", "zhēnzhèng", "adj./adv.", "real; genuine"),
    ("⑩", "想法", "xiǎngfǎ", "n.", "opinion; idea"),
    ("⑪", "任务", "rènwu", "n.", "task; mission"),
    ("⑫", "及时", "jíshí", "adv./adj.", "in time; prompt"),
]

v_p84 = [
    ("⑬", "出差", "chūchāi", "v.", "go on a business trip"),
    ("⑭", "经验", "jīngyàn", "n.", "experience"),
    ("⑮", "采访", "cǎifǎng", "v.", "interview; gather news"),
    ("⑯", "产品", "chǎnpǐn", "n.", "product; merchandise"),
    ("⑰", "看法", "kànfǎ", "n.", "view; opinion"),
    ("⑱", "提前", "tíqián", "v./adv.", "in advance; ahead of time"),
    ("⑲", "便于", "biànyú", "v.", "be convenient for"),
    ("⑳", "既然", "jìrán", "conj.", "since; now that"),
]

v_p86 = [
    ("㉑", "谈", "tán", "v.", "talk; discuss"),
    ("㉒", "笔", "bǐ", "m.", "for sums of money, deals"),
    ("㉓", "生意", "shēngyi", "n.", "business; trade"),
    ("㉔", "困难", "kùnnan", "n./adj.", "difficulty; hard"),
    ("㉕", "优点", "yōudiǎn", "n.", "merit; advantage"),
    ("㉖", "缺点", "quēdiǎn", "n.", "shortcoming; weakness"),
    ("㉗", "实际", "shíjì", "adj./n.", "actual; reality"),
    ("㉘", "效果", "xiàoguǒ", "n.", "effect; result"),
    ("㉙", "点", "diǎn", "n.", "point; aspect"),
    ("㉚", "一下", "yíxià", "adv.", "all at once; suddenly"),
]

v_p88 = [
    ("㉛", "份", "fèn", "m.", "for jobs, copies, portions"),
    ("㉜", "积累", "jīlěi", "v.", "accumulate"),
    ("㉝", "使", "shǐ", "v.", "make; cause"),
    ("㉞", "进入", "jìnrù", "v.", "enter; get into"),
    ("㉟", "社会", "shèhuì", "n.", "society"),
    ("㊱", "管理", "guǎnlǐ", "v./n.", "manage; management"),
    ("㊲", "基础", "jīchǔ", "n.", "foundation; base"),
    ("㊳", "能力", "nénglì", "n.", "ability; capability"),
    ("㊴", "今后", "jīnhòu", "n.", "from now on; future"),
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

def build_page_81():
    # Textbook 071
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">Lesson 7</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 071</div>
        </div>

        <div class="lesson-banner">
            <div class="lb-num">LESSON 7</div>
            <div class="lb-title-zh">{to_ruby("第七课 在工作中学习")}</div>
            <div class="lb-title-en">Lesson 7 Learning on the job</div>
        </div>

        <div class="obj-card">
            <div class="obj-title">🎯 学习目标 OBJECTIVES</div>
            <div class="obj-item">• 能够听懂并交流工作任务和安排等内容。(Be able to understand and discuss work tasks, arrangements, and so on.)</div>
            <div class="obj-item">• 能够口头或书面表达工作经验和职业发展建议。(Be able to share work experience and give career development advice orally or in writing.)</div>
            <div class="obj-item">• 了解职场中重视学习和积累经验的做法。(Understand workplace practices that value learning and accumulating experience.)</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">热身</span>
            <span class="en">Warm-up</span>
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px;">
            给下面的词语选择对应的图片。Match the words with the pictures.
        </div>

        <div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-bottom: 10px; font-size: 13px; text-align: center;">
            <div><span class="opt-letter">A</span> {to_ruby("市场")}</div>
            <div><span class="opt-letter">B</span> {to_ruby("想法")}</div>
            <div><span class="opt-letter">C</span> {to_ruby("打扰")}</div>
            <div><span class="opt-letter">D</span> {to_ruby("谈")}</div>
            <div><span class="opt-letter">E</span> {to_ruby("计划")}</div>
            <div><span class="opt-letter">F</span> {to_ruby("出差")}</div>
        </div>

        <div style="text-align: center; margin: 8px 0 14px 0;">
            <img src="{p81_photos_p}" style="max-width: 98%; max-height: 175px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 6px;">
            两人一组，根据实际情况互相问答。Work in pairs and ask each other questions based on real-life situations.
        </div>

        <div class="qa-item">
            （1）{to_ruby("你最想做什么工作？为什么？")}
        </div>
        <div class="qa-item">
            （2）{to_ruby("你觉得刚开始工作时，要注意什么？")}
        </div>

        <div class="page-footer">071</div>
    </div>
    """

def build_page_82():
    # Textbook 072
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
                <span class="audio-icon">🔊 7-1 · 7-2</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在王一雪办公室，同事向她汇报工作。")}</div>
            <div class="en">In Wang Yixue's office, a colleague was reporting to her.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 7-1</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("同事把什么发到王一雪的邮箱了？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "网店的名字"), ("B", "客户的信息"), ("C", "要买的东西"), ("D", "调查的计划")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("除了超市，同事还打算在哪儿进行调查？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "网店"), ("B", "大学"), ("C", "菜市场"), ("D", "国际公司")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p82_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同事")}：</span>
                <span class="dia-txt">{to_ruby("经理，打扰您一下。市场调查的计划书我昨天发到您邮箱了。在内容方面，您觉得有需要改的吗？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("我看过了，写得不错，就是调查的地点只有超市，不太够。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同事")}：</span>
                <span class="dia-txt">{to_ruby("好的，那我再加一些网店。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("行。做调查的时候要细心，注意了解客户真正的想法。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同事")}：</span>
                <span class="dia-txt">{to_ruby("明白了，我会认真准备，按时完成任务。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("王一雪")}：</span>
                <span class="dia-txt">{to_ruby("嗯，如果遇到什么问题，及时跟我联系。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 7-2</span>
            </div>
            {fmt_vocab_table(v_p82, cols=2)}
        </div>

        <div class="page-footer">072</div>
    </div>
    """

def build_page_83():
    # Textbook 073
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("在工作中学习")}</span>
                <span class="hb-pinyin">· Lesson 7</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 073</div>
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
            (1) {to_ruby("同事交的计划书有什么问题？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("王一雪建议调查的时候要怎么做？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("昨天同事把……发到……，并请她看看。王一雪觉得……，就是……。同事说她会再加……，并认真准备，按时……。王一雪建议她做调查的时候要……，注意了解……，如果遇到什么问题，……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 1</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 固定格式“在……方面”</div>
            <div class="g-explain">
                固定格式“在……方面”用于限定讨论的范围或领域。<br>
                <span style="font-size: 11px; color: #718096;">
                    The pattern "在……方面" is used to define the scope, field, or aspect of discussion.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("在内容方面，您觉得有需要改的吗？")}</div>
                <div class="g-ex-item">（2）{to_ruby("在时间安排方面，你可以再想一想。")}</div>
                <div class="g-ex-item">（3）{to_ruby("他才来中国两个月，在生活方面，还不太习惯。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("你建议我去医院的国际部看病吗？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("为什么现在很多人都喜欢骑电动车？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("老师，我儿子最近在学校的表现怎么样？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
            </div>
        </div>

        <div class="page-footer">073</div>
    </div>
    """

def build_page_84():
    # Textbook 074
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
                <span class="audio-icon">🔊 7-3 · 7-4</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在公司，同事向杨同乐征求建议。")}</div>
            <div class="en">At the company, the colleague was asking Yang Tongle for advice.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 7-3</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("同事要去上海做什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "出差"), ("B", "旅游"), ("C", "购物"), ("D", "看朋友")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("同事已经准备好什么了？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "行李"), ("B", "新产品"), ("C", "要问的问题"), ("D", "给客户的礼物")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p84_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同事")}：</span>
                <span class="dia-txt">{to_ruby("杨哥，经理让我下周去上海出差，做市场调查，你有这方面的经验吗？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("杨同乐")}：</span>
                <span class="dia-txt">{to_ruby("你要去几天？主要调查什么内容？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同事")}：</span>
                <span class="dia-txt">{to_ruby("去四天，打算采访一些客户，了解他们对新产品的看法。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("杨同乐")}：</span>
                <span class="dia-txt">{to_ruby("那你要提前准备好问题，便于和客户交流。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("同事")}：</span>
                <span class="dia-txt">{to_ruby("好的，我已经准备了一些问题。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("杨同乐")}：</span>
                <span class="dia-txt">{to_ruby("很好。既然出差时间不长，就要安排好时间，多获得有用的信息。")}</span>
            </div>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 8px; font-size: 10.8px; color: #166534; margin-bottom: 4px;">
            💡 <b>小语助力:</b> 中国职场中常称呼关系较好且年长的同事为“×哥”或“×姐”；但在正式场合仍使用职位名称。
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 7-4</span>
            </div>
            {fmt_vocab_table(v_p84, cols=2)}
        </div>

        <div class="page-footer">074</div>
    </div>
    """

def build_page_85():
    # Textbook 075
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("在工作中学习")}</span>
                <span class="hb-pinyin">· Lesson 7</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 075</div>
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
            (1) {to_ruby("同事要调查什么内容？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("杨同乐提了什么建议？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 2</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 因果复句“既然……，就……”</div>
            <div class="g-explain">
                前一分句说明前提，后一分句说明根据这个前提推出的结论或应对做法。<br>
                <span style="font-size: 11px; color: #718096;">
                    The first clause states a given premise ("since/now that"), while the second clause presents the deduction or suggestion.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("既然出差时间不长，就要安排好时间，多获得有用的信息。")}</div>
                <div class="g-ex-item">（2）{to_ruby("既然大家都同意，我们就这么做吧。")}</div>
                <div class="g-ex-item">（3）{to_ruby("既然你们已经决定了，就不要再改了。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("老师，我有点儿不舒服。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("外面下雨了，咱们还出去吗？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("我觉得这个工作没什么发展机会。")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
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
                    <span class="audio-icon">🔊 7-5</span>
                </div>
            </div>
            <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin: 4px 0;">
                {to_ruby("不同客户，不同方法")} <span style="font-size: 10.8px; color: #718096; font-weight: normal;">Different Clients, Different Approaches</span>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px;">
                听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 7-5</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("前段时间，杨同乐的同事怎么了？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "生病了"), ("B", "休假了"), ("C", "当上了经理"), ("D", "谈成了生意")])}
            </div>
        </div>

        <div class="page-footer">075</div>
    </div>
    """

def build_page_86():
    # Textbook 076
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="margin-bottom: 8px;">
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("同事是通过什么办法解决问题的？")} ( &nbsp; )
            </div>
            <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                {fmt_options([("A", "找经理帮忙"), ("B", "做市场调查"), ("C", "请客户吃饭"), ("D", "提前准备问题")])}
            </div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("前段时间，杨同乐的同事谈成了一笔不错的生意。刚开始，这位同事也遇到了一些困难。拿和客户交流来说，虽然她能把产品的优缺点说得很清楚，但实际效果并不理想。杨同乐告诉她，这是因为她介绍的方式都一样。其实，不同年龄、不同性别的客户对产品的关注点是不一样的。")}
                </div>
                <div class="article-p">
                    {to_ruby("于是，这位同事又认真地进行了几次市场调查，了解不同客户的想法。后来她在面对不同客户时，能根据他们的情况介绍产品，效果一下就好了很多。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p86_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 8px; font-size: 11px; color: #166534; margin: 4px 0;">
            💡 <b>小语助力:</b> “优缺点”是“优点和缺点”的缩略形式。
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 7-6</span>
            </div>
            {fmt_vocab_table(v_p86, cols=2)}
        </div>

        <div class="page-footer">076</div>
    </div>
    """

def build_page_87():
    # Textbook 077
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("在工作中学习")}</span>
                <span class="hb-pinyin">· Lesson 7</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 077</div>
        </div>

        <div class="section-h2">
            <span>根据课文内容回答问题。</span>
            <span class="sec-en">Answer the questions according to the text.</span>
        </div>
        <div class="qa-item">
            (1) {to_ruby("刚开始的时候，同事遇到了什么困难？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("后来同事是怎么做的？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("前段时间，杨同乐的同事……。刚开始，这位同事……。拿……来说，虽然她能……，但实际效果……。杨同乐告诉她，这是因为……。其实，不同年龄、不同性别的客户……。于是，这位同事……，了解……。后来她在面对不同客户时，能……，效果……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 3</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 固定格式“拿……来说”</div>
            <div class="g-explain">
                固定格式“拿……来说”用于引出具体方面或典型例子。<br>
                <span style="font-size: 11px; color: #718096;">
                    The fixed pattern "拿……来说" is used to cite a specific aspect or concrete example.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("拿和客户交流来说，虽然她能把产品的优缺点说得很清楚，但实际效果并不理想。")}</div>
                <div class="g-ex-item">（2）{to_ruby("现在的生活很方便。拿购物来说，人们不出门就能买到想要的东西。")}</div>
                <div class="g-ex-item">（3）{to_ruby("在中国，南北方的生活习惯不同。拿吃饭来说，一般南方人更爱吃米饭。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("我很喜欢这个小区。")}<span class="p-blank" style="min-width: 140px;"></span>。（环境）
                </div>
                <div class="p-item">
                    （2）{to_ruby("现在快递的速度很快。")}<span class="p-blank" style="min-width: 140px;"></span>。（网购）
                </div>
                <div class="p-item">
                    （3）{to_ruby("我们班同学之间经常互相帮助。")}<span class="p-blank" style="min-width: 140px;"></span>。（学习）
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
                    <span class="audio-icon">🔊 7-7</span>
                </div>
            </div>
            <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin: 4px 0;">
                {to_ruby("工作的选择与发展")} <span style="font-size: 10.8px; color: #718096; font-weight: normal;">Career Choice and Development</span>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px;">
                快速阅读短文，选择正确答案。Read the passage quickly and choose the correct answer. <span class="audio-icon">🔊 7-7</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("根据课文，为什么有的年轻人经常换工作？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "工资太低"), ("B", "工作没意思"), ("C", "对自己要求高"), ("D", "觉得下一份工作会更好")])}
            </div>
        </div>

        <div class="page-footer">077</div>
    </div>
    """

def build_page_88():
    # Textbook 078
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="margin-bottom: 8px;">
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("他认为，年轻人刚进入社会时，应该更重视什么？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "工资"), ("B", "学习"), ("C", "休息"), ("D", "心情")])}
            </div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("有的年轻人经常换工作，总觉得下一份工作会更好。但是，适应新工作往往需要比较长的时间。如果总是换工作，不但很难积累经验，还可能会使自己的发展受到影响。")}
                </div>
                <div class="article-p">
                    {to_ruby("我认为，年轻人刚进入社会时，不能只关心工资的高低，更要重视学习。比如，学习课本中没有的专业知识，了解公司的管理方式，学会和同事有效交流，等等。只有把这些基础打好，提高工作能力，今后才会有更好的发展机会。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p88_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); margin-top: 6px;">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 7-8</span>
            </div>
            {fmt_vocab_table(v_p88, cols=2)}
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 6px; margin-top: 6px;">
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin-bottom: 2px;">
                根据课文内容回答问题。Answer the questions according to the text.
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                （1）{to_ruby("为什么不建议年轻人总换工作？")}
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                （2）{to_ruby("年轻人怎样才能获得更好的发展机会？")}
            </div>
        </div>

        <div class="page-footer">078</div>
    </div>
    """

def build_page_89():
    # Textbook 079
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("在工作中学习")}</span>
                <span class="hb-pinyin">· Lesson 7</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 079</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 4</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 兼语句“主语 + 使 + 宾语 + 动词短语”</div>
            <div class="g-explain">
                兼语句“主语 + 使 + 宾语 + 动词短语”表示某种情况或原因致使人或事物发生变化或产生结果。<br>
                <span style="font-size: 11px; color: #718096;">
                    The pivotal structure "Subject + 使 + Object + VP" indicates that a situation or cause makes someone or something produce a certain result.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("如果总是换工作，可能会使自己的发展受到影响。")}</div>
                <div class="g-ex-item">（2）{to_ruby("这个新方法使工作变得更加简单了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("参加这些交流活动使留学生更快适应了大学生活。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("和同事多交流")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）{to_ruby("长时间不休息")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）{to_ruby("这次市场调查")}<span class="p-blank" style="min-width: 140px;"></span>。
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
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("改")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("想法")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("便于")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("打扰")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("及时")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            （1）{to_ruby("发现问题以后，我们要")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("解决。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （2）{to_ruby("不好意思，这么晚还来")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("您休息。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （3）{to_ruby("我刚才把家庭地址写错了，可以")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("一下吗？")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （4）{to_ruby("他和同事交流了一下，了解了大家的")}<span class="p-blank" style="min-width: 60px;"></span>。
        </div>
        <div class="qa-item" style="margin-bottom: 5px;">
            （5）{to_ruby("老师把学习材料放到了网上，")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("学生们复习。")}
        </div>

        <div class="page-footer">079</div>
    </div>
    """

def build_page_90():
    # Textbook 080
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; gap: 14px; margin-top: 4px; margin-bottom: 4px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("一下")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("基础")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("优点")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("效果")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("管理")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （6）A：{to_ruby("听说你最近一直坚持跑步。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，我觉得")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("很好，身体比以前好多了。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （7）A：{to_ruby("经理为什么让小王去做市场调查？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("经理说他的")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("是很会和别人交流。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （8）A：{to_ruby("我想学好中文，有什么建议吗？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("刚开始的时候别太着急，先把")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("打好。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （9）A：{to_ruby("你在大学学的是什么专业？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我学的是酒店")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("专业，现在在一家酒店工作。")}
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            （10）A：{to_ruby("您讲得真好，讲完我")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("就明白了。谢谢您！")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("别客气，还有不懂的就来问我。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            选择合适的内容完成短文。Choose the appropriate options to complete the passage.
        </div>

        <div style="display: flex; gap: 8px; margin-bottom: 6px; background: #f7fafc; padding: 4px 8px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 11px; justify-content: space-around;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("按时完成了任务")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("也积累了不少经验")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("去几家公司做市场调查了")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("了解他们对新产品的看法")}</span>
        </div>

        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.2; margin-bottom: 8px;">
            {to_ruby("上周，小张接到经理的任务，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("她和一些客户交流了一下，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("有的客户觉得价格有点儿高，有的客户更关心产品好用不好用。昨天，小张按照客户的年龄和性别，写好了调查结果，并交给了经理，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("通过这次调查，她对客户的想法有了更多了解，")}<span class="p-blank" style="min-width: 80px;"></span>。
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            看图，用词语造句。Look at the pictures and write sentences using the given words.
        </div>

        <div style="display: flex; justify-content: space-around; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #2e7d32;">
            <div>（1）{to_ruby("调查")}</div>
            <div>（2）{to_ruby("能力")}</div>
            <div>（3）{to_ruby("细心")}</div>
        </div>

        <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p90_photos_p}" style="max-width: 95%; max-height: 85px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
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

        <div class="page-footer">080</div>
    </div>
    """

def build_page_91():
    # Textbook 081
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("在工作中学习")}</span>
                <span class="hb-pinyin">· Lesson 7</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 081</div>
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
                {to_ruby("全班分成两组，以“换工作还是继续做”为题进行辩论。各组先准备自己的观点和理由，然后进行辩论，表达自己的看法。")}
            </div>
            <div style="font-size: 10.8px; color: #64748b; line-height: 1.4; margin-bottom: 6px;">
                Work in two groups to debate the topic of "Whether to Change Jobs or Stay". Each group should first prepare their arguments and reasons, and then debate to express their opinions.
            </div>
            <div style="font-size: 11.5px; line-height: 1.8; color: #334155; background: white; padding: 6px 10px; border-radius: 4px; border: 1px dashed #86efac;">
                <b>正方（Pro side）：</b>{to_ruby("年轻人应该多换几份工作，找到最适合自己的。")}<br>
                <b>反方（Con side）：</b>{to_ruby("年轻人应该坚持一份工作，积累更多工作经验。")}
            </div>
        </div>

        <div style="background: #fffaf0; border: 1px solid #feebc8; border-radius: 6px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #c05621; font-size: 12.5px; margin-bottom: 4px;">
                写作 Writing
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #2d3748; margin-bottom: 4px;">
                {to_ruby("你的一个朋友最近很苦恼，他/她不喜欢现在的工作，觉得没有发展机会。请你根据上面辩论的内容，给他/她写一封邮件，谈谈你的看法，不少于120字。")}
            </div>
            <div style="height: 75px; border: 1px dashed #cbd5e0; background: white; border-radius: 4px; padding: 6px; font-size: 11px; color: #a0aec0;">
                （请在此处写下你的邮件…… Write your email here...）
            </div>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px 12px; margin-bottom: 10px;">
            <div style="font-weight: bold; color: #2b6cb0; font-size: 12px; margin-bottom: 3px;">
                🎁 小语的彩蛋 Xiaoyu's Bonus Content <span style="font-size: 11px; color: #718096; font-weight: normal;">🔊 7-1</span>
            </div>
            <div style="font-weight: bold; color: #2d3748; font-size: 12.5px; margin-bottom: 2px;">
                {to_ruby("从“小白”到“大牛”——中国职场流行语")}
            </div>
            <div style="font-size: 11px; color: #718096;">Chinese Workplace Buzzwords: From "小白" to "大牛"</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">学习小结</span>
            <span class="en">Learning Summary</span>
        </div>

        <div style="font-size: 12px; color: #4a5568; line-height: 1.5;">
            {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于职场的话题，你能表达了吗？请想一想，填写下页表格：")}<br>
            <span style="font-size: 10.8px; color: #718096;">
                How much did you learn in this lesson? How many words do you remember? Can you apply the language points from "Xiaoyu's Classroom"? Can you communicate effectively on the topic of the workplace? Please reflect on these questions and complete the table on the next page:
            </span>
        </div>

        <div class="page-footer">081</div>
    </div>
    """

def build_page_92():
    # Textbook 082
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
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能使用本课“市场、调查、任务、出差、经验、管理”等词语，谈论职场话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to use key vocabulary from this lesson, such as “市场”, “调查”, “任务”, “出差”, “经验”, and “管理”, to discuss the topic of the workplace.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能理解并运用“在……方面”“既然……，就……”“拿……来说”“主语+使+宾语+动词短语”等语言点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to understand and apply language points such as “在……方面”, “既然……，就……”, “拿……来说”, and “Subject+使+Object+Verbal Phrase”.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能交流工作任务和安排。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to discuss work tasks and arrangements.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能表达个人的工作经验。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to describe your work experience.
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

        <div class="page-footer">082</div>
    </div>
    """

def main():
    pages = [
        build_page_81(),
        build_page_82(),
        build_page_83(),
        build_page_84(),
        build_page_85(),
        build_page_86(),
        build_page_87(),
        build_page_88(),
        build_page_89(),
        build_page_90(),
        build_page_91(),
        build_page_92(),
    ]

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 7 (Pages 071-082) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_07_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_07_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 7)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson7_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
