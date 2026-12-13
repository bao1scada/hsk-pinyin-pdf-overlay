# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4A - Lesson 4 (Pages 45 to 56 / Textbook 035 to 046)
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
    "停机": [("停", "tíng"), ("机", "jī")],
    "路人": [("路", "lù"), ("人", "rén")],
    "联系方式": [("联", "lián"), ("系", "xì"), ("方", "fāng"), ("式", "shì")],
    "北京大学站": [("北", "běi"), ("京", "jīng"), ("大", "dà"), ("学", "xué"), ("站", "zhàn")],
    "得了": [("得", "dé"), ("了", "liǎo")],
    "不了": [("不", "bù"), ("了", "liǎo")],
    "再说": [("再", "zài"), ("说", "shuō")],
    "互相帮助": [("互", "hù"), ("相", "xiāng"), ("帮", "bāng"), ("助", "zhù")],
    "互相": [("互", "hù"), ("相", "xiāng")],
    "电动车": [("电", "diàn"), ("动", "dòng"), ("车", "chē")],
    "自行车": [("自", "zì"), ("行", "xíng"), ("车", "chē")],
    "力气": [("力", "lì"), ("气", "qi")],
    "流行": [("流", "liú"), ("行", "xíng")],
    "充电": [("充", "chōng"), ("电", "diàn")],
    "省力气": [("省", "shěng"), ("力", "lì"), ("气", "qi")],
    "短距离": [("短", "duǎn"), ("距", "jù"), ("离", "lí")],
    "距离": [("距", "jù"), ("离", "lí")],
    "往往": [("往", "wǎng"), ("往", "wang")],
    "来得及": [("来", "lái"), ("得", "de"), ("及", "jí")],
    "来不及": [("来", "lái"), ("不", "bu"), ("及", "jí")],
    "鲜花": [("鲜", "xiān"), ("花", "huā")],
    "顺便": [("顺", "shùn"), ("便", "biàn")],
    "心情": [("心", "xīn"), ("情", "qíng")],
    "更加": [("更", "gèng"), ("加", "jiā")],
    "愉快": [("愉", "yú"), ("快", "kuài")],
    "乘客": [("乘", "chéng"), ("客", "kè")],
    "免费": [("免", "miǎn"), ("费", "fèi")],
    "袋子": [("袋", "dài"), ("子", "zi")],
    "辛苦": [("辛", "xīn"), ("苦", "kǔ")],
    "出行": [("出", "chū"), ("行", "xíng")],
    "速度": [("速", "sù"), ("度", "dù")],
    "早餐": [("早", "zǎo"), ("餐", "cān")],
    "购买": [("购", "gòu"), ("买", "mǎi")],
    "食物": [("食", "shí"), ("物", "wù")],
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
p45_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p45_photos.png")).replace("\\", "/")
p46_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p46_photo.png")).replace("\\", "/")
p48_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p48_photo.png")).replace("\\", "/")
p50_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p50_photo.png")).replace("\\", "/")
p52_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p52_photo.png")).replace("\\", "/")
p54_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p54_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p46 = [
    ("①", "啊", "a", "int.", "ah; oh"),
    ("②", "停", "tíng", "v.", "stop; suspend"),
    ("③", "交", "jiāo", "v.", "hand over; pay"),
    ("④", "费", "fèi", "n./v.", "fee; cost"),
    ("⑤", "信号", "xìnhào", "n.", "signal"),
    ("⑥", "感谢", "gǎnxiè", "v.", "thank; be grateful"),
    ("⑦", "联系", "liánxì", "v.", "contact"),
    ("⑧", "方式", "fāngshì", "n.", "way; manner"),
    ("⑨", "客气", "kèqi", "adj./v.", "polite; courteous"),
]

v_p48 = [
    ("⑩", "剩", "shèng", "v.", "be left over; remain"),
    ("⑪", "提", "tí", "v.", "carry (in hand)"),
    ("⑫", "袋子", "dàizi", "n.", "bag; sack"),
    ("⑬", "重", "zhòng", "adj./n.", "heavy; weight"),
    ("⑭", "算", "suàn", "v.", "regard as; count as"),
    ("⑮", "再说", "zàishuō", "conj.", "what's more; besides"),
    ("⑯", "之间", "zhījiān", "n.", "between; among"),
    ("⑰", "互相", "hùxiāng", "adv.", "mutually; each other"),
    ("⑱", "辛苦", "xīnkǔ", "v./adj.", "go to trouble; hard"),
]

v_p50 = [
    ("⑲", "出行", "chūxíng", "v.", "commute; travel"),
    ("⑳", "距离", "jùlí", "n./v.", "distance; be apart from"),
    ("㉑", "往往", "wǎngwǎng", "adv.", "often; frequently"),
    ("㉒", "既", "jì", "adv.", "as well as; both"),
    ("㉓", "电动车", "diàndòngchē", "n.", "e-bike; electric vehicle"),
    ("㉔", "速度", "sùdù", "n.", "speed"),
    ("㉕", "充电", "chōngdiàn", "v.", "charge (battery)"),
    ("㉖", "流行", "liúxíng", "v./adj.", "popular; be in vogue"),
    ("㉗", "省", "shěng", "v.", "save; economize"),
    ("㉘", "力气", "lìqi", "n.", "physical strength; effort"),
]

v_p52 = [
    ("㉙", "乘客", "chéngkè", "n.", "passenger"),
    ("㉚", "购买", "gòumǎi", "v.", "purchase; buy"),
    ("㉛", "食物", "shíwù", "n.", "food"),
    ("㉜", "免费", "miǎnfèi", "v./adj.", "free of charge"),
    ("㉝", "早餐", "zǎocān", "n.", "breakfast"),
    ("㉞", "来得及", "láidejí", "v.", "there's still time"),
    ("㉟", "鲜花", "xiānhuā", "n.", "fresh flowers"),
    ("㊱", "顺便", "shùnbiàn", "adv.", "in passing; conveniently"),
    ("㊲", "心情", "xīnqíng", "n.", "mood; frame of mind"),
    ("㊳", "更加", "gèngjiā", "adv.", "even more"),
    ("㊴", "愉快", "yúkuài", "adj.", "joyful; happy"),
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

def build_page_45():
    # Textbook 035
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">Lesson 4</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 035</div>
        </div>

        <div class="lesson-banner">
            <div class="lb-num">LESSON 4</div>
            <div class="lb-title-zh">{to_ruby("第四课 很高兴能帮到你")}</div>
            <div class="lb-title-en">Lesson 4 I'm glad I could help you</div>
        </div>

        <div class="obj-card">
            <div class="obj-title">🎯 学习目标 OBJECTIVES</div>
            <div class="obj-item">• 能够听懂并交流日常生活中寻求或提供帮助的话题。(Be able to understand and discuss topics related to seeking or offering help in daily life.)</div>
            <div class="obj-item">• 能够口头或书面表达不同出行方式及其优缺点。(Be able to describe different ways of commuting and their advantages and disadvantages orally or in writing.)</div>
            <div class="obj-item">• 了解中国城市中的便民服务。(Understand convenience services in Chinese cities.)</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">热身</span>
            <span class="en">Warm-up</span>
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 8px;">
            给下面的词语选择对应的图片。Match the words with the pictures.
        </div>

        <div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-bottom: 10px; font-size: 13px; text-align: center;">
            <div><span class="opt-letter">A</span> {to_ruby("袋子")}</div>
            <div><span class="opt-letter">B</span> {to_ruby("感谢")}</div>
            <div><span class="opt-letter">C</span> {to_ruby("早餐")}</div>
            <div><span class="opt-letter">D</span> {to_ruby("乘客")}</div>
            <div><span class="opt-letter">E</span> {to_ruby("鲜花")}</div>
            <div><span class="opt-letter">F</span> {to_ruby("电动车")}</div>
        </div>

        <div style="text-align: center; margin: 8px 0 14px 0;">
            <img src="{p45_photos_p}" style="max-width: 98%; max-height: 175px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
        </div>

        <div style="font-size: 12.2px; color: #4a5568; margin-bottom: 6px;">
            两人一组，根据实际情况互相问答。Work in pairs and ask each other questions based on real-life situations.
        </div>

        <div class="qa-item">
            （1）{to_ruby("你帮助过别人吗？你是怎么提供帮助的？")}
        </div>
        <div class="qa-item">
            （2）{to_ruby("你最常用的出行方式是什么？为什么？")}
        </div>

        <div class="page-footer">035</div>
    </div>
    """

def build_page_46():
    # Textbook 036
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
                <span class="audio-icon">🔊 4-1 · 4-2</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在地铁站，陈天中准备买票进站。")}</div>
            <div class="en">At the subway station, Chen Tianzhong was about to buy a ticket and enter the station.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 4-1</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("陈天中的手机怎么了？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "丢了"), ("B", "坏了"), ("C", "停机了"), ("D", "忘带了")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("陈天中要去哪儿？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "饭馆"), ("B", "机场"), ("C", "手机店"), ("D", "北京大学站")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p46_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("啊，我的手机停机了！怎么办啊？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("路人")}：</span>
                <span class="dia-txt">{to_ruby("你好，你看上去很着急，需要帮忙吗？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("我忘了交电话费，手机停机了。我没带现金，手机没有信号，上不了网，买不了地铁票了。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("路人")}：</span>
                <span class="dia-txt">{to_ruby("你要去哪儿？我帮你买张票。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("陈天中")}：</span>
                <span class="dia-txt">{to_ruby("太感谢你了，我要去北京大学站。对了，能不能告诉我你的联系方式？我想把钱还给你。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("路人")}：</span>
                <span class="dia-txt">{to_ruby("别客气，很高兴能帮到你。")}</span>
            </div>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 8px; font-size: 11px; color: #166534; margin-bottom: 6px;">
            💡 <b>小语助力:</b> “停机”指电信运营商暂停用户通信服务；“路人”指走在路上的陌生人。
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 4px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 4-2</span>
            </div>
            {fmt_vocab_table(v_p46, cols=2)}
        </div>

        <div class="page-footer">036</div>
    </div>
    """

def build_page_47():
    # Textbook 037
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("很高兴能帮到你")}</span>
                <span class="hb-pinyin">· Lesson 4</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 037</div>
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
            (1) {to_ruby("陈天中为什么很着急？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("陈天中为什么想要那个人的联系方式？")}
        </div>

        <div class="section-h2" style="margin-top: 6px;">
            <span>根据给出的提示复述课文。</span>
            <span class="sec-en">Retell the text using the provided prompts.</span>
        </div>
        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.3px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("陈天中发现他的手机……。因为没有信号，自己也没带……，所以……地铁票了。这时，一个人看他很着急，就帮他……。陈天中很……，想要……，想把钱……。那个人说，很高兴能帮到陈天中。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 1</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 可能补语“动词 + 得/不 + 了”</div>
            <div class="g-explain">
                “得了”或“不了”放在动词后面或插入离合词中间，构成可能补语，表示动作或结果是否可能完成或实现。<br>
                <span style="font-size: 11px; color: #718096;">
                    "得了" or "不了" is placed after a verb to form a complement of potentiality, expressing whether an action can or cannot be realized.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("手机没有信号，上不了网，买不了地铁票了。")}</div>
                <div class="g-ex-item">（2）{to_ruby("她刚才给我发信息，说她今天来不了了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("明天的足球比赛，你们班男生参加得了吗？")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("咱们点的菜多不多？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("老师，我病了，")}<span class="p-blank" style="min-width: 120px;"></span>。<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，那你在家好好休息。")}
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("我突然有点儿事，")}<span class="p-blank" style="min-width: 120px;"></span>。<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好，你需要什么就告诉我，我帮你买。")}
                </div>
            </div>
        </div>

        <div class="page-footer">037</div>
    </div>
    """

def build_page_48():
    # Textbook 038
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
                <span class="audio-icon">🔊 4-3 · 4-4</span>
            </div>
        </div>

        <div class="setting-box">
            <div>{to_ruby("在楼下，白家月遇到了住在同一层的邻居。")}</div>
            <div class="en">Downstairs, Bai Jiayue met a neighbor who lived on the same floor.</div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 10px;">
            <div style="flex: 1;">
                <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px; font-weight: 500;">
                    听对话，选择正确答案。Listen to the dialogue and choose the correct answer. <span class="audio-icon">🔊 4-3</span>
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (1) {to_ruby("白家月现在要做什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid">
                    {fmt_options([("A", "上楼"), ("B", "去超市"), ("C", "去邻居家"), ("D", "去锻炼身体")])}
                </div>
                <div style="font-size: 12.2px; margin-bottom: 2px;">
                    (2) {to_ruby("白家月要帮邻居做什么？")} ( &nbsp; )
                </div>
                <div class="opt-grid" style="grid-template-columns: repeat(2, 1fr);">
                    {fmt_options([("A", "开车"), ("B", "买东西"), ("C", "去车里拿东西"), ("D", "把东西提上楼")])}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p48_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div class="dialogue-box">
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("阿姨，您怎么站在这儿不上楼？")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("邻居")}：</span>
                <span class="dia-txt">{to_ruby("我开车去超市买了不少东西，刚拿过来了一些。我先休息一会儿，再去车里拿剩下的。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("我正好要上楼，我帮您提上去吧。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("邻居")}：</span>
                <span class="dia-txt">{to_ruby("不用不用，这几个袋子太重了，我自己拿吧。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("白家月")}：</span>
                <span class="dia-txt">{to_ruby("没事，我提着这些东西就算锻炼身体了，再说邻居之间就是要互相帮助啊。")}</span>
            </div>
            <div class="dia-row">
                <span class="dia-spk">{to_ruby("邻居")}：</span>
                <span class="dia-txt">{to_ruby("谢谢家月！那就辛苦你了。")}</span>
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 6px; margin-top: 8px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 4px;">
                生词 New Words <span class="audio-icon">🔊 4-4</span>
            </div>
            {fmt_vocab_table(v_p48, cols=2)}
        </div>

        <div class="page-footer">038</div>
    </div>
    """

def build_page_49():
    # Textbook 039
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("很高兴能帮到你")}</span>
                <span class="hb-pinyin">· Lesson 4</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 039</div>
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
            (1) {to_ruby("邻居为什么不上楼？")}
        </div>
        <div class="qa-item">
            (2) {to_ruby("白家月为什么帮邻居提东西？")}
        </div>

        <div class="lesson-ribbon" style="margin-top: 8px;">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 2</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 连词“再说”</div>
            <div class="g-explain">
                连词“再说”用于说明一个理由或情况后，再补充一个理由或情况。<br>
                <span style="font-size: 11px; color: #718096;">
                    The conjunction "再说" is used to add another reason or situation after one has already been mentioned.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("我提着这些东西就算锻炼身体了，再说邻居之间就是要互相帮助啊。")}</div>
                <div class="g-ex-item">（2）{to_ruby("今天太晚了，别去超市了，再说外面还在下雨呢。")}</div>
                <div class="g-ex-item">（3）{to_ruby("你就跟我们一起参加活动吧。你今天正好有时间，再说人多也更热闹。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成对话。Complete the dialogues.</div>
                <div class="p-item">
                    （1）A：{to_ruby("你今天还出门吗？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）A：{to_ruby("咱们要在这个小区租房子吗？")}<br>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （3）A：{to_ruby("你觉得这条裤子怎么样？买不买？")}<br>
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
                    <span class="audio-icon">🔊 4-5</span>
                </div>
            </div>
            <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin: 4px 0;">
                {to_ruby("短距离出行的新选择")} <span style="font-size: 10.8px; color: #718096; font-weight: normal;">A New Option for Short Commutes</span>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px;">
                听课文，选择正确答案。Listen to the text and choose the correct answer. <span class="audio-icon">🔊 4-5</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("白家月怎么去学校？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "走路"), ("B", "坐地铁"), ("C", "骑自行车"), ("D", "骑电动车")])}
            </div>
        </div>

        <div class="page-footer">039</div>
    </div>
    """

def build_page_50():
    # Textbook 040
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="margin-bottom: 8px;">
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("最近陈天中打算买什么？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "手机"), ("B", "自行车"), ("C", "电动车"), ("D", "运动鞋")])}
            </div>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("在城市里，人们出行的方式越来越多。短距离出行时，骑自行车往往是人们常见的选择。白家月就很喜欢骑车去学校，她觉得这样既方便，又能锻炼身体，还能保护环境。")}
                </div>
                <div class="article-p">
                    {to_ruby("除了骑自行车，人们还会选择骑电动车。电动车速度快，价格不高，充电也很方便，所以越来越流行。陈天中平时也骑自行车，不过为了省力气，他最近打算买一辆电动车。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p50_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 4-6</span>
            </div>
            {fmt_vocab_table(v_p50, cols=2)}
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 6px; margin-top: 6px;">
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin-bottom: 2px;">
                根据课文内容回答问题。Answer the questions according to the text.
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                (1) {to_ruby("白家月为什么喜欢骑车？")}
            </div>
            <div class="qa-item" style="margin-bottom: 2px;">
                (2) {to_ruby("电动车为什么越来越流行？")}
            </div>
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin: 4px 0 2px 0;">
                根据给出的提示复述课文。Retell the text using the provided prompts.
            </div>
            <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 5px 10px; font-size: 12.2px; line-height: 2.1;">
                {to_ruby("在城市里，人们出行的方式……。出行时，骑自行车往往是……。白家月就……，她觉得这样既……，又……，还……。除……")}
            </div>
        </div>

        <div class="page-footer">040</div>
    </div>
    """

def build_page_51():
    # Textbook 041
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("很高兴能帮到你")}</span>
                <span class="hb-pinyin">· Lesson 4</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 041</div>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.2px; line-height: 2.1; margin-bottom: 10px;">
            {to_ruby("……了，人们还会选择……。电动车……，价格……，……也很方便，所以……。陈天中平时……，不过为了……，他最近……。")}
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 3</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 并列复句“既……，又/也……”</div>
            <div class="g-explain">
                “既……，又/也……”用于连接形容词、动词或短语，表示同时具有几种性质或存在几种情况。<br>
                <span style="font-size: 11px; color: #718096;">
                    "既……，又/也……" connects adjectives, verbs, or phrases to indicate that several qualities or situations coexist.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("她觉得这样既方便，又能锻炼身体，还能保护环境。")}</div>
                <div class="g-ex-item">（2）{to_ruby("这家饭馆的菜既好吃，又便宜。")}</div>
                <div class="g-ex-item">（3）{to_ruby("我很喜欢这门课程，既能提高中文水平，也能学到历史知识。")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("我想买一辆电动车，因为")}<span class="p-blank" style="min-width: 140px;"></span>。（力气、速度）
                </div>
                <div class="p-item">
                    （2）{to_ruby("我常来这个公园跑步，这里")}<span class="p-blank" style="min-width: 140px;"></span>。（安静、漂亮）
                </div>
                <div class="p-item">
                    （3）{to_ruby("我喜欢住在学校里面，")}<span class="p-blank" style="min-width: 140px;"></span>。（方便、安全）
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
                    <span class="audio-icon">🔊 4-7</span>
                </div>
            </div>
            <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin: 4px 0;">
                {to_ruby("地铁站里的贴心服务")} <span style="font-size: 10.8px; color: #718096; font-weight: normal;">Thoughtful Services at Subway Stations</span>
            </div>
            <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 4px;">
                快速阅读短文，选择正确答案。Read the passage quickly and choose the correct answer. <span class="audio-icon">🔊 4-7</span>
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (1) {to_ruby("根据课文，什么样的地铁站里最可能有早餐车？")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "很大的"), ("B", "附近公司多的"), ("C", "在学校旁边的"), ("D", "坐车乘客多的")])}
            </div>
            <div style="font-size: 12.2px; margin-bottom: 2px;">
                (2) {to_ruby("根据课文，人们在地铁站里最可能买到：")} ( &nbsp; )
            </div>
            <div class="opt-grid">
                {fmt_options([("A", "包子"), ("B", "雨衣"), ("C", "雨伞"), ("D", "地图")])}
            </div>
        </div>

        <div class="page-footer">041</div>
    </div>
    """

def build_page_52():
    # Textbook 042
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; gap: 14px; margin-bottom: 8px;">
            <div style="flex: 1;">
                <div class="article-p">
                    {to_ruby("在中国，乘客可以在不少地铁站里直接扫码购买食物和饮料，有的地铁站还提供免费借雨伞、发雨衣等服务。")}
                </div>
                <div class="article-p">
                    {to_ruby("有些地铁站附近公司比较多，工作日站里还有早餐车，没来得及吃早饭的人在这里就能买到热包子和牛奶等，省了不少时间。有的地铁站里甚至还有鲜花店，乘客下班时可以顺便买花送给家人。")}
                </div>
                <div class="article-p">
                    {to_ruby("这些小小的服务，不仅方便了人们的出行，也让大家的心情变得更加愉快。")}
                </div>
            </div>
            <div style="width: 145px; text-align: center; flex-shrink: 0;">
                <img src="{p52_photo_p}" style="width: 100%; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); margin-top: 6px;">
            </div>
        </div>

        <div style="border-top: 1px dashed #cbd5e0; padding-top: 4px; margin-top: 2px;">
            <div style="font-size: 11.8px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                生词 New Words <span class="audio-icon">🔊 4-8</span>
            </div>
            {fmt_vocab_table(v_p52, cols=2)}
        </div>

        <div style="border-top: 1px solid #edf2f7; padding-top: 6px; margin-top: 6px;">
            <div style="font-size: 12px; font-weight: bold; color: #2d3748; margin-bottom: 3px;">
                根据课文内容回答问题。Answer the questions according to the text.
            </div>
            <div class="qa-item">
                （1）{to_ruby("在中国，不少地铁站都提供什么服务？")}
            </div>
            <div class="qa-item">
                （2）{to_ruby("地铁站里的服务有什么作用？")}
            </div>
        </div>

        <div class="page-footer">042</div>
    </div>
    """

def build_page_53():
    # Textbook 043
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("很高兴能帮到你")}</span>
                <span class="hb-pinyin">· Lesson 4</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 043</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">小语讲堂</span>
            <span class="en">Xiaoyu's Classroom 4</span>
        </div>

        <div class="grammar-card">
            <div class="g-title"><span class="g-badge">Grammar</span> 固定短语“来得及/来不及”</div>
            <div class="g-explain">
                “来得及”表示还有时间，能够顾上或赶上；“来不及”表示因时间仓促，无法顾上或赶上。<br>
                <span style="font-size: 11px; color: #718096;">
                    "来得及" means there is still enough time to do something; "来不及" means time is insufficient or too rushed.
                </span>
            </div>
            <div class="g-ex-list">
                <div class="g-ex-item">（1）{to_ruby("没来得及吃早饭的人在这里就能买到热包子和牛奶等。")}</div>
                <div class="g-ex-item">（2）{to_ruby("你现在才告诉我，我来不及通知大家了。")}</div>
                <div class="g-ex-item">（3）{to_ruby("中午12点的飞机，咱们9点出发来得及吗？")}</div>
            </div>

            <div class="practice-box">
                <div class="p-title">完成句子。Complete the sentences.</div>
                <div class="p-item">
                    （1）{to_ruby("别着急，还有15分钟，咱们")}<span class="p-blank" style="min-width: 140px;"></span>。
                </div>
                <div class="p-item">
                    （2）{to_ruby("时间太晚了，你")}<span class="p-blank" style="min-width: 120px;"></span>{to_ruby("，就住在我们这儿吧。")}
                </div>
                <div class="p-item">
                    （3）{to_ruby("你自己去吃午饭吧，我还要准备下午的会议材料，")}<span class="p-blank" style="min-width: 140px;"></span>。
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
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("停")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("算")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("剩")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("联系")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("之间")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 3px;">
            （1）{to_ruby("还")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("不少菜，我们带回家吃吧。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （2）{to_ruby("外面的雨")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("了，咱们出去走走吧。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （3）{to_ruby("同学")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("应该互相帮助、互相学习。")}
        </div>
        <div class="qa-item" style="margin-bottom: 3px;">
            （4）{to_ruby("今天我再准备一下材料，明天跟您")}<span class="p-blank" style="min-width: 60px;"></span>。
        </div>
        <div class="qa-item" style="margin-bottom: 5px;">
            （5）{to_ruby("奶奶说她每天打扫房间，就")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("做运动了。")}
        </div>

        <div class="page-footer">043</div>
    </div>
    """

def build_page_54():
    # Textbook 044
    return f"""
    <div class="page-sheet">
        <div class="header-bar-alt">
            <span>新HSK教程4上 · New HSK Course 4A</span>
        </div>

        <div style="display: flex; gap: 14px; margin-top: 4px; margin-bottom: 4px; background: #f7fafc; padding: 4px 10px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 12px; justify-content: center;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("更加")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("距离")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("顺便")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("流行")}</span>
            <span><b style="color: #2b6cb0;">E</b> {to_ruby("力气")}</span>
        </div>

        <div class="qa-item" style="margin-bottom: 2px;">
            （6）A：{to_ruby("你要去超市吗？能不能")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("帮我买个面包？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没问题。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （7）A：{to_ruby("听说你最近一直坚持锻炼。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，我希望自己的身体")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("健康。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （8）A：{to_ruby("我发现街上很多人都穿绿色的衣服。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，看来今年比较")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("绿色。")}
        </div>
        <div class="qa-item" style="margin-bottom: 2px;">
            （9）A：{to_ruby("咱们先休息休息吧，我一点儿")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("也没有了。")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好，你先坐一会儿，我去给你买瓶饮料。")}
        </div>
        <div class="qa-item" style="margin-bottom: 6px;">
            （10）A：{to_ruby("你每天走路上下班吗？")}<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("对，我家到公司的")}<span class="p-blank" style="min-width: 60px;"></span>{to_ruby("不算远，走路大概半个小时。")}
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            选择合适的内容完成短文。Choose the appropriate options to complete the passage.
        </div>

        <div style="display: flex; gap: 8px; margin-bottom: 6px; background: #f7fafc; padding: 4px 8px; border-radius: 4px; border: 1px solid #edf2f7; font-size: 11.2px; justify-content: space-around;">
            <span><b style="color: #2b6cb0;">A</b> {to_ruby("扫不了码")}</span>
            <span><b style="color: #2b6cb0;">B</b> {to_ruby("一天的心情都非常愉快")}</span>
            <span><b style="color: #2b6cb0;">C</b> {to_ruby("小王非常感谢她")}</span>
            <span><b style="color: #2b6cb0;">D</b> {to_ruby("没来得及吃早饭就去上班了")}</span>
        </div>

        <div style="background: white; border: 1px solid #e2e8f0; border-radius: 4px; padding: 6px 12px; font-size: 12.4px; line-height: 2.2; margin-bottom: 8px;">
            {to_ruby("小王今天早上起晚了，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("她坐地铁到了公司附近，想在地铁站买点儿吃的。小王选好早餐后，突然发现手机没电了，")}<span class="p-blank" style="min-width: 80px;"></span>。{to_ruby("她正要把吃的放回去，一位乘客看到了，问她需不需要帮忙。小王把事情告诉了她，她就给小王买了一份早餐。")}<span class="p-blank" style="min-width: 80px;"></span>，{to_ruby("一直向她说“谢谢”。小王因为这件事，")}<span class="p-blank" style="min-width: 80px;"></span>。
        </div>

        <div style="font-size: 12.2px; font-weight: bold; color: #2d3748; margin-top: 6px; margin-bottom: 4px;">
            看图，用词语造句。Look at the pictures and write sentences using the given words.
        </div>

        <div style="display: flex; justify-content: space-around; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #2e7d32;">
            <div>（1）{to_ruby("重")}</div>
            <div>（2）{to_ruby("心情")}</div>
            <div>（3）{to_ruby("提")}</div>
        </div>

        <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p54_photos_p}" style="max-width: 95%; max-height: 85px; border-radius: 4px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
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

        <div class="page-footer">044</div>
    </div>
    """

def build_page_55():
    # Textbook 045
    return f"""
    <div class="page-sheet">
        <div class="header-bar">
            <div>
                <span class="hb-title">{to_ruby("很高兴能帮到你")}</span>
                <span class="hb-pinyin">· Lesson 4</span>
            </div>
            <div class="hb-pinyin">HSK 4A · Textbook 045</div>
        </div>

        <div class="lesson-ribbon">
            <span class="zh">任务活动</span>
            <span class="en">Task-Based Activities</span>
        </div>

        <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 8px 12px; margin-bottom: 12px;">
            <div style="font-weight: bold; color: #166534; font-size: 12.5px; margin-bottom: 4px;">
                调查 Survey
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #1e293b; margin-bottom: 4px;">
                {to_ruby("请在班级中做一个调查，了解同学们的居住情况和日常出行方式，包括住在校内还是校外，怎么来学校，以及选择出行方式的原因，等等。")}
            </div>
            <div style="font-size: 10.8px; color: #64748b; line-height: 1.4; margin-bottom: 6px;">
                Please conduct a survey in your class to learn about your classmates' living situations and daily commuting methods, including whether they live on or off campus, how they get to school, the reasons for their choices, and so on.
            </div>
            <table style="width: 100%; border-collapse: collapse; font-size: 11px; margin-top: 4px; background: white;">
                <thead>
                    <tr style="background: #dcfce7; color: #166534;">
                        <th style="border: 1px solid #bbf7d0; padding: 4px;">姓名 Name</th>
                        <th style="border: 1px solid #bbf7d0; padding: 4px;">居住情况 Living</th>
                        <th style="border: 1px solid #bbf7d0; padding: 4px;">日常出行方式 Commute</th>
                        <th style="border: 1px solid #bbf7d0; padding: 4px;">原因 Reason</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><td style="border: 1px solid #bbf7d0; height: 22px;"></td><td style="border: 1px solid #bbf7d0;"></td><td style="border: 1px solid #bbf7d0;"></td><td style="border: 1px solid #bbf7d0;"></td></tr>
                    <tr><td style="border: 1px solid #bbf7d0; height: 22px;"></td><td style="border: 1px solid #bbf7d0;"></td><td style="border: 1px solid #bbf7d0;"></td><td style="border: 1px solid #bbf7d0;"></td></tr>
                </tbody>
            </table>
        </div>

        <div style="background: #fffaf0; border: 1px solid #feebc8; border-radius: 6px; padding: 8px 12px; margin-bottom: 10px;">
            <div style="font-weight: bold; color: #c05621; font-size: 12.5px; margin-bottom: 4px;">
                写作 Writing
            </div>
            <div style="font-size: 12.2px; line-height: 2.1; color: #2d3748; margin-bottom: 4px;">
                {to_ruby("学校微信公众号正以“绿色出行”为主题征稿。请你根据上面调查的内容，写一篇短文给公众号投稿，建议大家尽量“绿色出行”，不少于120字。")}
            </div>
            <div style="height: 70px; border: 1px dashed #cbd5e0; background: white; border-radius: 4px; padding: 6px; font-size: 11px; color: #a0aec0;">
                （请在此处写下你的短文…… Write your short passage here...）
            </div>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px 12px;">
            <div style="font-weight: bold; color: #2b6cb0; font-size: 12px; margin-bottom: 3px;">
                🎁 小语的彩蛋 Xiaoyu's Bonus Content <span style="font-size: 11px; color: #718096; font-weight: normal;">🔊 4-1</span>
            </div>
            <div style="font-weight: bold; color: #2d3748; font-size: 12.5px; margin-bottom: 2px;">
                {to_ruby("中国城市中的便民服务")}
            </div>
            <div style="font-size: 11px; color: #718096;">Convenience Services in Chinese Cities</div>
        </div>

        <div class="page-footer">045</div>
    </div>
    """

def build_page_56():
    # Textbook 046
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
            {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于出行的话题，你能表达了吗？请想一想，填写下边的表格：")}<br>
            <span style="font-size: 10.8px; color: #718096;">
                How much did you learn in this lesson? How many words do you remember? Can you apply the language points from "Xiaoyu's Classroom"? Can you communicate effectively on the topic of commuting? Please reflect on these questions and complete the table below:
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
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能使用本课“方式、算、距离、流行、力气、乘客”等词语，谈论出行话题。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to use key vocabulary from this lesson, such as “方式”, “算”, “距离”, “流行”, “力气”, and “乘客”, to discuss the topic of commuting.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能理解并运用“动词+得/不+了”“再说”“既……，又/也……”“来得及/来不及”等语言点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to understand and apply language points such as “Verb+得/不+了”, “再说”, “既……，又/也……”, and “来得及/来不及”.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能讲述日常生活中寻求或提供帮助的经历。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to describe experiences of seeking or offering help in daily life.
                        </div>
                    </td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                    <td class="sum-col-check"><span class="sum-cell-box"></span></td>
                </tr>
                <tr>
                    <td>
                        <div style="font-weight: 500; line-height: 2.1;">{to_ruby("能表达不同出行方式及其优缺点。")}</div>
                        <div style="font-size: 10px; color: #718096; line-height: 1.3;">
                            Be able to describe different ways of commuting and their advantages and disadvantages.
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

        <div class="page-footer">046</div>
    </div>
    """

def main():
    pages = [
        build_page_45(),
        build_page_46(),
        build_page_47(),
        build_page_48(),
        build_page_49(),
        build_page_50(),
        build_page_51(),
        build_page_52(),
        build_page_53(),
        build_page_54(),
        build_page_55(),
        build_page_56(),
    ]

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 4 (Pages 035-046) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_04_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_04_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 4)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson4_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
