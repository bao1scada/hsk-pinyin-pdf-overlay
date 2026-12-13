# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 12 (Pages 27 to 38 / Textbook 013 to 024)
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
    "毛衣": [("毛", "máo"), ("衣", "yī")],
    "样子": [("样", "yàng"), ("子", "zi")],
    "适合": [("适", "shì"), ("合", "hé")],
    "售货员": [("售", "shòu"), ("货", "huò"), ("员", "yuán")],
    "质量": [("质", "zhì"), ("量", "liàng")],
    "年底": [("年", "nián"), ("底", "dǐ")],
    "打折": [("打", "dǎ"), ("折", "zhé")],
    "估计": [("估", "gū"), ("计", "jì")],
    "听力": [("听", "tīng"), ("力", "lì")],
    "挂": [("挂", "guà")],
    "脾气": [("脾", "pí"), ("气", "qi")],
    "伤心": [("伤", "shāng"), ("心", "xīn")],
    "批评": [("批", "pī"), ("评", "píng")],
    "道歉": [("道", "dào"), ("歉", "qiàn")],
    "老家": [("老", "lǎo"), ("家", "jiā")],
    "父母": [("父", "fù"), ("母", "mǔ")],
    "父子": [("父", "fù"), ("子", "zǐ")],
    "母子": [("母", "mǔ"), ("子", "zǐ")],
    "无论": [("无", "wú"), ("论", "lùn")],
    "条件": [("条", "tiáo"), ("件", "jiàn")],
    "允许": [("允", "yǔn"), ("许", "xǔ")],
    "另外": [("另", "lìng"), ("外", "wài")],
    "卫生": [("卫", "wèi"), ("生", "shēng")],
    "母亲": [("母", "mǔ"), ("亲", "qīn")],
    "父亲": [("父", "fù"), ("亲", "qīn")],
    "待在": [("待", "dāi"), ("在", "zài")],
    "待着": [("待", "dāi"), ("着", "zhe")],
    "味道": [("味", "wèi"), ("道", "dào")],
    "冷静": [("冷", "lěng"), ("静", "jìng")],
    "鼻子": [("鼻", "bí"), ("子", "zi")],
    "勇敢": [("勇", "yǒng"), ("敢", "gǎn")],
    "商量": [("商", "shāng"), ("量", "liang")],
    "老妈": [("老", "lǎo"), ("妈", "mā")],
    "儿行千里母担忧": [("儿", "ér"), ("行", "xíng"), ("千", "qiān"), ("里", "lǐ"), ("母", "mǔ"), ("担", "dān"), ("忧", "yōu")],
    "银行卡": [("银", "yín"), ("行", "háng"), ("卡", "kǎ")],
    "得等": [("得", "děi"), ("等", "děng")],
    "长大": [("长", "zhǎng"), ("大", "dà")],
    "很长": [("很", "hěn"), ("长", "cháng")],
    "便宜": [("便", "pián"), ("宜", "yi")],
    "试着": [("试", "shì"), ("着", "zhe")],
    "写着": [("写", "xiě"), ("着", "zhe")],
    "忙着": [("忙", "máng"), ("着", "zhe")],
    "笑着": [("笑", "xiào"), ("着", "zhe")],
    "放心地": [("放", "fàng"), ("心", "xīn"), ("地", "de")],
    "辈分": [("辈", "bèi"), ("分", "fèn")],
    "亲昵": [("亲", "qīn"), ("昵", "nì")],
    "牵挂": [("牵", "qiān"), ("挂", "guà")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "认为": [("认", "rèn"), ("为", "wéi")],
    "因为": [("因", "yīn"), ("为", "wèi")],
    "为了": [("为", "wèi"), ("了", "le")],
    "这种": [("这", "zhè"), ("种", "zhǒng")],
    "各种": [("各", "gè"), ("种", "zhǒng")],
    "只有": [("只", "zhǐ"), ("有", "yǒu")],
    "只要": [("只", "zhǐ"), ("要", "yào")],
    "家庭观念": [("家", "jiā"), ("庭", "tíng"), ("观", "guān"), ("念", "niàn")],
    "乐": [("乐", "lè")],
    "还": [("还", "hái")],
    "没": [("没", "méi")],
    "都": [("都", "dōu")],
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

# Asset paths for Lesson 12
p27_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p27_photos.png")).replace("\\", "/")
p28_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p28_photo.png")).replace("\\", "/")
p30_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p30_photo.png")).replace("\\", "/")
p32_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p32_photo.png")).replace("\\", "/")
p37_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p37_photos.png")).replace("\\", "/")
p37_bonus_p = os.path.abspath(os.path.join(CROPS_DIR, "p37_bonus.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p28 = [
    ("①", "毛衣", "máoyī", "n.", "sweater"),
    ("②", "样子", "yàngzi", "n.", "pattern; style"),
    ("③", "适合", "shìhé", "v.", "suit; fit"),
    ("④", "售货员", "shòuhuòyuán", "n.", "shop assistant"),
    ("⑤", "质量", "zhìliàng", "n.", "quality"),
    ("⑥", "强", "qiáng", "adj.", "superior (to); strong"),
    ("⑦", "年底", "niándǐ", "n.", "end of the year"),
    ("⑧", "全", "quán", "adj./adv.", "complete; completely"),
    ("⑨", "打折", "dǎzhé", "v.", "give a discount"),
    ("⑩", "值", "zhí", "adj./v.", "worth; be worth"),
]

v_p30 = [
    ("⑪", "估计", "gūjì", "v.", "estimate; guess"),
    ("⑫", "期", "qī", "m.", "session; stage"),
    ("⑬", "听力", "tīnglì", "n.", "hearing (ability)"),
    ("⑭", "烦", "fán", "adj./v.", "fed up (with); annoy"),
    ("⑮", "脱", "tuō", "v.", "take off"),
    ("⑯", "挂", "guà", "v.", "hang (up)"),
    ("⑰", "脾气", "píqi", "n.", "(bad) temper"),
    ("⑱", "伤心", "shāngxīn", "adj.", "sad"),
    ("⑲", "批评", "pīpíng", "v.", "criticize"),
    ("⑳", "道歉", "dàoqiàn", "v.", "apologize"),
]

v_p32 = [
    ("㉑", "老家", "lǎojiā", "n.", "native place"),
    ("㉒", "自", "zì", "prep.", "since"),
    ("㉓", "父母", "fùmǔ", "n.", "parents"),
    ("㉔", "父子", "fùzǐ", "n.", "father and son"),
    ("㉕", "母子", "mǔzǐ", "n.", "mother and son"),
    ("㉖", "无论", "wúlùn", "conj.", "whatever; no matter how"),
    ("㉗", "条件", "tiáojiàn", "n.", "condition"),
    ("㉘", "允许", "yǔnxǔ", "v.", "allow"),
    ("㉙", "另外", "lìngwài", "adv./pron./conj.", "separately; another; besides"),
    ("㉚", "卫生", "wèishēng", "n./adj.", "sanitation; sanitary"),
    ("㉛", "母亲", "mǔqīn", "n.", "mother"),
    ("㉜", "待", "dāi", "v.", "stay"),
]

v_p34 = [
    ("㉝", "将", "jiāng", "prep.", "used like '把'"),
    ("㉞", "闻", "wén", "v.", "smell"),
    ("㉟", "味道", "wèidào", "n.", "smell; flavor"),
    ("㊱", "冷静", "lěngjìng", "adj.", "calm"),
    ("㊲", "鼻子", "bízi", "n.", "nose"),
    ("㊳", "父亲", "fùqīn", "n.", "father"),
    ("㊴", "城", "chéng", "n.", "city"),
    ("㊵", "鲜", "xiān", "adj.", "fresh; tasty"),
    ("㊶", "暖", "nuǎn", "adj.", "warm"),
    ("㊷", "勇敢", "yǒnggǎn", "adj.", "brave"),
    ("㊸", "商量", "shāngliang", "v.", "discuss"),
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
    font-size: 14px;
    letter-spacing: 1px;
    opacity: 0.9;
    text-transform: uppercase;
  }
  .lb-title {
    font-size: 26px;
    font-weight: bold;
    margin: 4px 0 2px 0;
  }
  .lb-en {
    font-size: 14px;
    opacity: 0.95;
    font-weight: 400;
  }

  .obj-box {
    background: #f1f8e9;
    border-left: 4px solid #558b2f;
    padding: 10px 14px;
    border-radius: 0 6px 6px 0;
    margin-bottom: 16px;
  }
  .obj-title {
    font-weight: bold;
    color: #33691e;
    font-size: 13.5px;
    margin-bottom: 4px;
  }
  .obj-list {
    margin: 0; padding-left: 18px;
    font-size: 12.2px; color: #2e7d32;
    line-height: 1.5;
  }
  .obj-list li { margin-bottom: 3px; }

  .sec-heading {
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 12px 0 8px 0;
    font-size: 15px;
    font-weight: bold;
    color: #1b5e20;
    border-bottom: 1.5px solid #c8e6c9;
    padding-bottom: 4px;
  }
  .sec-badge {
    background: #2e7d32;
    color: white;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 12px;
  }

  .intro-block {
    background: #fafafa;
    border: 1px solid #eeeeee;
    padding: 8px 12px;
    border-radius: 6px;
    margin-bottom: 10px;
    font-size: 12.8px;
  }
  .intro-en {
    color: #616161;
    font-size: 11.5px;
    margin-top: 2px;
  }

  .audio-task {
    background: #fcfcfc;
    border: 1px solid #e0e0e0;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 12px;
    font-size: 12.5px;
  }
  .audio-title {
    font-weight: bold;
    color: #2e7d32;
    margin-bottom: 6px;
  }
  .audio-item {
    margin-bottom: 6px;
  }
  .audio-opts {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
    margin-top: 4px;
    padding-left: 12px;
  }
  .audio-opts-2col {
    grid-template-columns: repeat(2, 1fr);
  }

  .dialogue-wrap {
    display: flex;
    gap: 12px;
    margin-bottom: 10px;
  }
  .dialogue-main {
    flex: 1;
    background: #ffffff;
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    padding: 10px 14px;
  }
  .dialogue-line {
    margin-bottom: 8px;
    line-height: 1.6;
  }
  .speaker {
    font-weight: bold;
    color: #1b5e20;
    margin-right: 4px;
  }
  .side-col {
    width: 210px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .side-photo {
    width: 100%;
    border-radius: 6px;
    border: 1px solid #e0e0e0;
    object-fit: cover;
  }
  .side-tip {
    background: #fff8e1;
    border-left: 3.5px solid #ffb300;
    padding: 6px 10px;
    border-radius: 0 6px 6px 0;
    font-size: 11px;
    line-height: 1.4;
  }
  .tip-title {
    font-weight: bold;
    color: #b78103;
    margin-bottom: 3px;
  }

  .vocab-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
    margin-top: 6px;
  }
  .vocab-table td {
    padding: 4px 6px;
    border-bottom: 1px solid #f0f0f0;
  }
  .v-num { width: 22px; color: #9e9e9e; font-weight: bold; }
  .v-han { font-weight: bold; font-size: 13.5px; color: #1a202c; }
  .v-py { color: #2e7d32; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
  .v-pos { color: #757575; font-style: italic; font-size: 11px; }
  .v-eng { color: #616161; font-size: 11.5px; }
  .v-divider { width: 14px; border: none; }

  .notes-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 12px 14px;
    margin-bottom: 14px;
  }
  .notes-title {
    font-size: 14px;
    font-weight: bold;
    color: #1b5e20;
    margin-bottom: 6px;
  }
  .notes-desc {
    font-size: 12.2px;
    color: #4a5568;
    margin-bottom: 8px;
    line-height: 1.45;
  }
  .eg-item {
    margin-bottom: 5px;
    padding-left: 12px;
    border-left: 2px solid #a5d6a7;
    line-height: 1.5;
  }
  .ex-complete {
    background: #ffffff;
    border: 1px dashed #c8e6c9;
    border-radius: 6px;
    padding: 8px 12px;
    margin-top: 8px;
  }
  .ex-line {
    margin-bottom: 6px;
    line-height: 1.5;
  }
  .blank {
    display: inline-block;
    min-width: 110px;
    border-bottom: 1.5px solid #718096;
    margin: 0 4px;
  }

  .options-bar {
    background: #f1f8e9;
    padding: 8px 12px;
    border-radius: 6px;
    margin-bottom: 10px;
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    font-size: 13px;
  }
  .opt-item { font-weight: bold; }
  .opt-letter { color: #2e7d32; }

  .summary-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.8px;
    margin-top: 10px;
  }
  .summary-table th, .summary-table td {
    border: 1px solid #e0e0e0;
    padding: 7px 10px;
  }
  .summary-table th {
    background: #e8f5e9;
    color: #1b5e20;
    text-align: center;
  }
"""

def page_013_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第12课 幸福的家庭")}</div>
        <div class="hb-pinyin">Dì-12 Kè Xìngfú de Jiātíng</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 12</div>
        <div class="lb-title">{to_ruby("幸福的家庭")}</div>
        <div class="lb-en">Happy families</div>
      </div>

      <div class="obj-box">
        <div class="obj-title">🎯 {to_ruby("学习目标")} Objectives</div>
        <ul class="obj-list">
          <li>{to_ruby("能够听懂并交流关于幸福家庭的话题。")} (Be able to understand and discuss the topic of happy families.)</li>
          <li>{to_ruby("能够口头或书面讲述幸福家庭的生活故事。")} (Be able to recount stories of happy family life orally or in writing.)</li>
          <li>{to_ruby("了解中国人的亲情文化特点。")} (Understand key features of Chinese family and kinship culture.)</li>
        </ul>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">1</span>
        <span>{to_ruby("热身")} Warm-Up</span>
      </div>

      <div style="font-size: 12.8px; margin-bottom: 8px;">
        <strong>1.</strong> {to_ruby("给下面的词语选择对应的图片。")} Match the words with the pictures.
      </div>

      <div class="options-bar">
        <span class="opt-item"><span class="opt-letter">A</span> {to_ruby("打折")}</span>
        <span class="opt-item"><span class="opt-letter">B</span> {to_ruby("毛衣")}</span>
        <span class="opt-item"><span class="opt-letter">C</span> {to_ruby("鼻子")}</span>
        <span class="opt-item"><span class="opt-letter">D</span> {to_ruby("勇敢")}</span>
        <span class="opt-item"><span class="opt-letter">E</span> {to_ruby("脱")}</span>
        <span class="opt-item"><span class="opt-letter">F</span> {to_ruby("伤心")}</span>
      </div>

      <div style="text-align: center; margin: 12px 0;">
        <img src="{p27_photos_p}" style="width: 95%; max-height: 175px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
      </div>

      <div style="font-size: 12.8px; margin-top: 14px;">
        <strong>2.</strong> {to_ruby("两人一组，根据实际情况互相问答。")} Work in pairs and ask each other questions based on real-life situations.
        <div style="margin-top: 8px; padding-left: 14px; line-height: 1.8;">
          <div>(1) {to_ruby("过节时，你会给家人买什么礼物？")}</div>
          <div>(2) {to_ruby("你的家人因为一些事情伤心时，你会怎么办？")}</div>
        </div>
      </div>

      <div class="page-footer">013</div>
    </div>
    """

def page_014_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第12课</span> • <span>幸福的家庭</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("在商场，杨同乐和王一飞在给父母买衣服。")}</span>
      </div>
      <div class="intro-en" style="margin-top: -4px; margin-bottom: 8px;">
        At the mall, Yang Tongle and Wang Yifei were buying clothes for their parents.
      </div>

      <div class="audio-task">
        <div class="audio-title">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 12-1</div>
        <div class="audio-item">
          (1) {to_ruby("杨同乐认为毛衣的颜色怎么样？")} ( )
          <div class="audio-opts">
            <span>A {to_ruby("很合适")}</span>
            <span>B {to_ruby("不合适")}</span>
            <span>C {to_ruby("正流行")}</span>
            <span>D {to_ruby("太深了")}</span>
          </div>
        </div>
        <div class="audio-item">
          (2) {to_ruby("商场年底有什么活动？")} ( )
          <div class="audio-opts">
            <span>A {to_ruby("买一送一")}</span>
            <span>B {to_ruby("买二送一")}</span>
            <span>C {to_ruby("全场七折")}</span>
            <span>D {to_ruby("免费送货")}</span>
          </div>
        </div>
      </div>

      <div class="dialogue-wrap">
        <div class="dialogue-main">
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("王一飞：")}</span>{to_ruby("你觉得老妈穿这件毛衣怎么样？")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("杨同乐：")}</span>{to_ruby("样子不错，就是颜色好像不怎么适合她。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("售货员：")}</span>{to_ruby("老年人穿这种颜色的衣服正合适，颜色不深，质量还特别好。您看那位阿姨正试着呢，是不是很好看？")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("王一飞：")}</span>{to_ruby("嗯，是挺不错的。同乐，我印象中，老妈也常穿这种颜色的衣服，她应该会喜欢的，买一件吧。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("杨同乐：")}</span>{to_ruby("好的，老妈高兴比什么都强。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("售货员：")}</span>{to_ruby("就是，老人开心最重要。我们店正好年底有活动，全场打七折呢，挺值的。")}
          </div>
        </div>
        <div class="side-col">
          <img src="{p28_photo_p}" class="side-photo" style="height: 120px;" />
          <div class="side-tip">
            <div class="tip-title">💡 {to_ruby("小语助力")} Xiaoyu's Tip</div>
            {to_ruby("“老妈”是口语中对母亲的一种亲切、亲昵的称呼。")}<br>
            <span style="font-size: 10px; color: #666;">In spoken Chinese, “老妈” is an affectionate, endearing way to address your mom.</span>
          </div>
        </div>
      </div>

      <div style="margin-top: 10px;">
        <div style="font-weight: bold; color: #1b5e20; font-size: 13px; margin-bottom: 4px;">
          📖 {to_ruby("生词")} New Words <span style="font-size: 11px; color: #666; font-weight: normal;">12-2</span>
        </div>
        {fmt_vocab_table(v_p28, cols=2)}
      </div>

      <div class="page-footer">014</div>
    </div>
    """

def page_015_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第12课 幸福的家庭")}</div>
        <div class="hb-pinyin">Dì-12 Kè Xìngfú de Jiātíng</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("语言点 1")} Xiaoyu's Classroom</span>
      </div>

      <div class="notes-box">
        <div class="notes-title">📌 {to_ruby("固定短语“不怎么”")} Set Phrase "不怎么"</div>
        <div class="notes-desc">
          {to_ruby("固定短语“不怎么”表示程度低，意思为“不太、不很、不常”。例如：")}<br>
          <span style="font-size: 11.5px; color: #718096;">
            The set phrase "不怎么" indicates a low degree or infrequent occurrence, meaning "not very" or "not often". For example:
          </span>
        </div>
        <div class="eg-item">(1) {to_ruby("样子不错，就是颜色好像不怎么适合她。")}</div>
        <div class="eg-item">(2) {to_ruby("他总是在图书馆看书，不怎么出去玩。")}</div>
        <div class="eg-item">(3) {to_ruby("我爱吃饺子、包子，不怎么喜欢吃米饭。")}</div>
      </div>

      <div class="ex-complete">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 8px;">
          ✏️ {to_ruby("完成对话")} Complete the dialogues.
        </div>
        <div class="ex-line">
          (1) A：{to_ruby("今天天气怎么样了？")}<br>
          &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("挺不错的，")} <span class="blank"></span> {to_ruby("。")}
        </div>
        <div class="ex-line">
          (2) A：{to_ruby("你看起来好像")} <span class="blank"></span> {to_ruby("？")}<br>
          &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，我昨天的考试没考好。")}
        </div>
        <div class="ex-line">
          (3) A：{to_ruby("你常去体育馆打球吗？")}<br>
          &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank"></span>{to_ruby("，我平时太忙了。")}
        </div>
      </div>

      <div style="margin-top: 18px; padding: 12px; background: #fafafa; border-radius: 6px; border: 1px solid #eeeeee;">
        <div style="font-weight: bold; color: #1b5e20; margin-bottom: 6px;">
          💬 {to_ruby("根据课文内容回答问题")} Answer the questions according to the text.
        </div>
        <div style="padding-left: 10px; line-height: 1.8;">
          <div>(1) {to_ruby("售货员认为老人穿那件毛衣怎么样？")}</div>
          <div>(2) {to_ruby("杨同乐最后为什么愿意买那件毛衣了？")}</div>
        </div>
      </div>

      <div style="margin-top: 14px; padding: 12px; background: #f1f8e9; border-radius: 6px; border: 1px solid #c8e6c9;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 6px;">
          🔄 {to_ruby("根据给出的提示复述课文")} Retell the text using the prompts.
        </div>
        <div style="font-size: 12.5px; line-height: 1.8; color: #2d3748;">
          {to_ruby("杨同乐和王一飞去商场给父母买衣服。王一飞选了一件毛衣后问杨同乐……，杨同乐觉得样子还可以，但是颜色……。售货员说老年人穿这种颜色……，……，质量也好。王一飞也觉得不错，认为老妈也常穿……，她会……。杨同乐说，老妈高兴……。售货员告诉他们，现在店里正好……，全场……，挺值的。")}
        </div>
      </div>

      <div class="page-footer">015</div>
    </div>
    """

def page_016_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第12课</span> • <span>幸福的家庭</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("刘明下班回到家中，和王一雪聊天儿。")}</span>
      </div>
      <div class="intro-en" style="margin-top: -4px; margin-bottom: 8px;">
        Liu Ming returned home from work and chatted with Wang Yixue.
      </div>

      <div class="audio-task">
        <div class="audio-title">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 12-3</div>
        <div class="audio-item">
          (1) {to_ruby("爷爷、奶奶下午去做什么了？")} ( )
          <div class="audio-opts audio-opts-2col">
            <span>A {to_ruby("打扫卫生")}</span>
            <span>B {to_ruby("在家睡觉")}</span>
            <span>C {to_ruby("接小明放学")}</span>
            <span>D {to_ruby("参加老年班活动")}</span>
          </div>
        </div>
        <div class="audio-item">
          (2) {to_ruby("王一雪批评小明，是因为他：")} ( )
          <div class="audio-opts audio-opts-2col">
            <span>A {to_ruby("总是迟到")}</span>
            <span>B {to_ruby("不打扫房间")}</span>
            <span>C {to_ruby("对奶奶发脾气")}</span>
            <span>D {to_ruby("考试前不复习")}</span>
          </div>
        </div>
      </div>

      <div class="dialogue-wrap">
        <div class="dialogue-main">
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("刘明：")}</span>{to_ruby("爷爷、奶奶还没回来呢？")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("王一雪：")}</span>{to_ruby("没呢，估计快了。下午老年班举办一期听力保护活动，他们去参加活动了。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("刘明：")}</span>{to_ruby("他们的活动还挺丰富的！")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("王一雪：")}</span>{to_ruby("嗯。小明最近要考试，心里有点儿烦，昨天因为脱、挂衣服这点儿小事，就对奶奶发脾气了。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("刘明：")}</span>{to_ruby("是吗？他这样做老人该伤心了。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("王一雪：")}</span>{to_ruby("就是啊。他也不是不知道自己错了，我批评他以后，他马上说放学回来就向奶奶道歉。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("刘明：")}</span>{to_ruby("好的，我也再跟他聊聊。")}
          </div>
          <div class="dialogue-line">
            <span class="speaker">{to_ruby("王一雪：")}</span>{to_ruby("那就更好了。")}
          </div>
        </div>
        <div class="side-col">
          <img src="{p30_photo_p}" class="side-photo" style="height: 125px;" />
          <div class="side-tip">
            <div class="tip-title">💡 {to_ruby("小语助力")} Xiaoyu's Tip</div>
            {to_ruby("在中国家庭中，常常会按照孩子的辈分来称呼家庭成员，这样更亲切，也方便孩子理解家庭关系。")}<br>
            <span style="font-size: 10px; color: #666;">In Chinese families, family members are often addressed from the child's generational perspective. This creates a sense of closeness and helps children understand family relationships more easily.</span>
          </div>
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #1b5e20; font-size: 13px; margin-bottom: 4px;">
          📖 {to_ruby("生词")} New Words <span style="font-size: 11px; color: #666; font-weight: normal;">12-4</span>
        </div>
        {fmt_vocab_table(v_p30, cols=2)}
      </div>

      <div class="page-footer">016</div>
    </div>
    """

def page_017_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第12课 幸福的家庭")}</div>
        <div class="hb-pinyin">Dì-12 Kè Xìngfú de Jiātíng</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("语言点 2")} Xiaoyu's Classroom</span>
      </div>

      <div class="notes-box">
        <div class="notes-title">📌 {to_ruby("双重否定")} Double Negation</div>
        <div class="notes-desc">
          {to_ruby("双重否定表达肯定意义，比普通肯定语气更强。常见的双重否定结构有“不是不、不能不、不得不”等等。例如：")}<br>
          <span style="font-size: 11.5px; color: #718096;">
            Double negation expresses an affirmative meaning with a stronger tone. Common structures include "不是不", "不能不", "不得不", etc. For example:
          </span>
        </div>
        <div class="eg-item">(1) {to_ruby("他也不是不知道自己错了，我批评他以后，他马上说放学回来就向奶奶道歉。")}</div>
        <div class="eg-item">(2) {to_ruby("今天是我们毕业后第一次同学聚餐，你又是班长，不能不来啊！")}</div>
        <div class="eg-item">(3) {to_ruby("由于天气不好，飞机不能起飞，爸爸不得不改变计划，明天再去上海。")}</div>
      </div>

      <div class="ex-complete">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 8px;">
          ✏️ {to_ruby("完成对话")} Complete the dialogues.
        </div>
        <div class="ex-line">
          (1) A：{to_ruby("家里的东西太多了，")} <span class="blank"></span> {to_ruby("。")}<br>
          &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，搬家是很不容易。")}
        </div>
        <div class="ex-line">
          (2) A：{to_ruby("这么重要的活动你不参加吗？")}<br>
          &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank"></span>{to_ruby("，是实在没有时间。")}
        </div>
        <div class="ex-line">
          (3) A：{to_ruby("你们学校真大啊！楼与楼之间距离那么远。")}<br>
          &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，为了能准时上课，")} <span class="blank"></span> {to_ruby("。")}
        </div>
      </div>

      <div style="margin-top: 18px; padding: 12px; background: #fafafa; border-radius: 6px; border: 1px solid #eeeeee;">
        <div style="font-weight: bold; color: #1b5e20; margin-bottom: 6px;">
          💬 {to_ruby("根据课文内容回答问题")} Answer the questions according to the text.
        </div>
        <div style="padding-left: 10px; line-height: 1.8;">
          <div>(1) {to_ruby("小明因为什么对奶奶发了脾气？")}</div>
          <div>(2) {to_ruby("小明发脾气后，王一雪和小明都做了什么？")}</div>
        </div>
      </div>

      <div class="page-footer">017</div>
    </div>
    """

def page_018_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第12课</span> • <span>幸福的家庭</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("为幸福而努力")} Strive for Happiness</span>
      </div>

      <div class="audio-task">
        <div class="audio-title">🎧 {to_ruby("听短文，选择正确答案。")} Listen to the text and choose the correct answer. 12-5</div>
        <div class="audio-item">
          (1) {to_ruby("杨同乐每个周末都会做什么？")} ( )
          <div class="audio-opts">
            <span>A {to_ruby("回上海")}</span>
            <span>B {to_ruby("去北京出差")}</span>
            <span>C {to_ruby("带父母旅游")}</span>
            <span>D {to_ruby("给父母打电话")}</span>
          </div>
        </div>
        <div class="audio-item">
          (2) {to_ruby("刘明的母亲身体变差后，刘明和王一雪：")} ( )
          <div class="audio-opts audio-opts-2col">
            <span>A {to_ruby("不再工作了")}</span>
            <span>B {to_ruby("请别人帮忙照顾")}</span>
            <span>C {to_ruby("带父母回了老家")}</span>
            <span>D {to_ruby("把父母接到了自己家")}</span>
          </div>
        </div>
      </div>

      <div class="dialogue-wrap">
        <div class="dialogue-main" style="line-height: 1.8;">
          <p style="text-indent: 2em; margin-bottom: 10px;">
            {to_ruby("杨同乐的老家在上海，他自毕业后一直在北京工作。虽然没和父母生活在一起，但父子、母子关系特别好。杨同乐很关心父母，无论平时工作有多忙，他每个周末都会给父母打电话。条件允许时，他会回上海看父母。")}
          </p>
          <p style="text-indent: 2em; margin-bottom: 0;">
            {to_ruby("刘明和王一雪结婚后，一直没有和父母生活在一起，他们平时会另外找时间去看父母，帮父母做做饭，打扫打扫卫生。这两年，刘明的母亲身体不太好，他们很担心，就把父母接到了自己家里照顾。父母待在他们身边，他们也终于能放心地去工作了。")}
          </p>
        </div>
        <div class="side-col">
          <img src="{p32_photo_p}" class="side-photo" style="height: 140px;" />
        </div>
      </div>

      <div style="margin-top: 10px;">
        <div style="font-weight: bold; color: #1b5e20; font-size: 13px; margin-bottom: 4px;">
          📖 {to_ruby("生词")} New Words <span style="font-size: 11px; color: #666; font-weight: normal;">12-6</span>
        </div>
        {fmt_vocab_table(v_p32, cols=2)}
      </div>

      <div class="page-footer">018</div>
    </div>
    """

def page_019_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第12课 幸福的家庭")}</div>
        <div class="hb-pinyin">Dì-12 Kè Xìngfú de Jiātíng</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("语言点 3")} Xiaoyu's Classroom</span>
      </div>

      <div class="notes-box">
        <div class="notes-title">📌 {to_ruby("条件复句“无论……，都/也……”")} Conditional Complex Sentence "无论……，都/也……"</div>
        <div class="notes-desc">
          {to_ruby("条件复句“无论……，都/也……”表示在任何条件下，结果都不变。例如：")}<br>
          <span style="font-size: 11.5px; color: #718096;">
            The conditional complex sentence "无论……，都/也……" indicates that the result remains unchanged under any circumstances. For example:
          </span>
        </div>
        <div class="eg-item">(1) {to_ruby("杨同乐很关心父母，无论平时工作有多忙，他每个周末都会给父母打电话。")}</div>
        <div class="eg-item">(2) {to_ruby("只要你努力了，无论你考多少分，你在我们眼里都是最优秀的。")}</div>
        <div class="eg-item">(3) {to_ruby("无论你遇到什么困难，我都会在你身边。")}</div>
      </div>

      <div class="ex-complete">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 8px;">
          ✏️ {to_ruby("完成句子")} Complete the sentences.
        </div>
        <div class="ex-line">
          (1) {to_ruby("她很爱读书，")} <span class="blank"></span> {to_ruby("，都要带上一本书。（待）")}
        </div>
        <div class="ex-line">
          (2) {to_ruby("父亲无论多忙，周末")} <span class="blank"></span> {to_ruby("。（陪）")}
        </div>
        <div class="ex-line">
          (3) <span class="blank"></span>{to_ruby("，我都相信我们能成功。（条件）")}
        </div>
      </div>

      <div style="margin-top: 18px; padding: 12px; background: #fafafa; border-radius: 6px; border: 1px solid #eeeeee;">
        <div style="font-weight: bold; color: #1b5e20; margin-bottom: 6px;">
          💬 {to_ruby("根据课文内容回答问题")} Answer the questions according to the text.
        </div>
        <div style="padding-left: 10px; line-height: 1.8;">
          <div>(1) {to_ruby("杨同乐是怎么关心父母的？")}</div>
          <div>(2) {to_ruby("刘明和王一雪为什么要把父母接到自己家里？")}</div>
        </div>
      </div>

      <div style="margin-top: 14px; padding: 12px; background: #f1f8e9; border-radius: 6px; border: 1px solid #c8e6c9;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 6px;">
          🔄 {to_ruby("根据给出的提示复述课文")} Retell the text using the prompts.
        </div>
        <div style="font-size: 12.2px; line-height: 1.7; color: #2d3748;">
          {to_ruby("杨同乐的老家……，他自毕业后一直在……。虽然没和父母……，但……特别好。杨同乐很关心父母，无论……，他每个周末都会……。条件允许时，他会……。刘明和王一雪结婚后，一直没有和父母……，他们平时会……去看父母，帮父母……，……。这两年，刘明的……，他们……，就把父母……。父母待在他们身边，他们也终于能……。")}
        </div>
      </div>

      <div class="page-footer">019</div>
    </div>
    """

def page_020_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第12课</span> • <span>幸福的家庭</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("幸福的味道")} The Taste of Happiness</span>
      </div>

      <div class="audio-task">
        <div class="audio-title">🎧 {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 12-7</div>
        <div class="audio-item">
          (1) {to_ruby("林静静下班回家后热的是：")} ( )
          <div class="audio-opts">
            <span>A {to_ruby("奶茶")}</span>
            <span>B {to_ruby("鸡汤")}</span>
            <span>C {to_ruby("包子")}</span>
            <span>D {to_ruby("米饭")}</span>
          </div>
        </div>
        <div class="audio-item">
          (2) {to_ruby("父母给林静静寄了什么？")} ( )
          <div class="audio-opts">
            <span>A {to_ruby("好用的")}</span>
            <span>B {to_ruby("好吃的")}</span>
            <span>C {to_ruby("好玩的")}</span>
            <span>D {to_ruby("好看的")}</span>
          </div>
        </div>
      </div>

      <div class="dialogue-wrap">
        <div class="dialogue-main" style="line-height: 1.75;">
          <p style="text-indent: 2em; margin-bottom: 8px;">
            {to_ruby("下班回家，林静静将父母从老家寄来的鸡汤热了热，当闻到从小就熟悉的味道时，平时冷静的她鼻子还是酸了。林静静一个人来北京工作三年了，父母总是担心她为了节约时间而不好好吃饭，所以每个月都给她寄各种好吃的。这次母亲专门做了林静静最爱喝的鸡汤，为了让食物新鲜，父亲选择了城里最快的快递，上午寄出，下午就能收到。")}
          </p>
          <p style="text-indent: 2em; margin-bottom: 0;">
            {to_ruby("鸡汤很鲜，林静静心里更暖，她觉得父母好像就在身边。都说“儿行千里母担忧”，父母总对她说：“遇到困难别害怕，要勇敢面对，任何时候都可以和父母商量。”尽管在大城市生活压力有些大，但每当想到父母的这些话，尝到来自老家熟悉的味道，她就觉得又能笑着面对生活了。")}
          </p>
        </div>
        <div class="side-col">
          <div class="side-tip">
            <div class="tip-title">💡 {to_ruby("小语助力")} Xiaoyu's Tip</div>
            {to_ruby("“儿行千里母担忧”的意思是孩子长大后无论去哪里，父母都担心、牵挂着。")}<br>
            <span style="font-size: 10px; color: #666;">The saying “儿行千里母担忧” means that no matter where grown children go, their parents will always worry about them and keep them in their thoughts.</span>
          </div>
        </div>
      </div>

      <div style="margin-top: 10px;">
        <div style="font-weight: bold; color: #1b5e20; font-size: 13px; margin-bottom: 4px;">
          📖 {to_ruby("生词")} New Words <span style="font-size: 11px; color: #666; font-weight: normal;">12-8</span>
        </div>
        {fmt_vocab_table(v_p34, cols=2)}
      </div>

      <div class="page-footer">020</div>
    </div>
    """

def page_021_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第12课 幸福的家庭")}</div>
        <div class="hb-pinyin">Dì-12 Kè Xìngfú de Jiātíng</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("语言点 4")} Xiaoyu's Classroom</span>
      </div>

      <div class="notes-box">
        <div class="notes-title">📌 {to_ruby("固定格式“为了……而……”")} Fixed Pattern "为了……而……"</div>
        <div class="notes-desc">
          {to_ruby("固定格式“为了……而……”中的“为了……”表示目的或目标，“而……”是为达到目的或目标采取的行动。例如：")}<br>
          <span style="font-size: 11.5px; color: #718096;">
            In the fixed pattern "为了……而……", "为了……" expresses the purpose or goal, while "而……" introduces the action taken to achieve it. For example:
          </span>
        </div>
        <div class="eg-item">(1) {to_ruby("父母总是担心她为了节约时间而不好好吃饭。")}</div>
        <div class="eg-item">(2) {to_ruby("我们都在为了生活幸福而努力工作着。")}</div>
        <div class="eg-item">(3) {to_ruby("他们为了保护环境而拒绝使用纸杯。")}</div>
      </div>

      <div class="ex-complete">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 8px;">
          ✏️ {to_ruby("完成句子")} Complete the sentences.
        </div>
        <div class="ex-line">
          (1) {to_ruby("我为了这次比赛")} <span class="blank"></span> {to_ruby("。")}
        </div>
        <div class="ex-line">
          (2) {to_ruby("他")} <span class="blank"></span> {to_ruby("而努力学中文。")}
        </div>
        <div class="ex-line">
          (3) <span class="blank"></span>{to_ruby("而努力练习。")}
        </div>
      </div>

      <div style="margin-top: 18px; padding: 12px; background: #fafafa; border-radius: 6px; border: 1px solid #eeeeee;">
        <div style="font-weight: bold; color: #1b5e20; margin-bottom: 6px;">
          💬 {to_ruby("根据课文内容回答问题")} Answer the questions according to the text.
        </div>
        <div style="padding-left: 10px; line-height: 1.8;">
          <div>(1) {to_ruby("父亲为什么选择最快的快递？")}</div>
          <div>(2) {to_ruby("是什么让林静静能“笑着面对生活”？")}</div>
        </div>
      </div>

      <div class="page-footer">021</div>
    </div>
    """

def page_022_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第12课</span> • <span>幸福的家庭</span>
      </div>

      <div class="sec-heading" style="margin: 6px 0 6px 0;">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习")} Comprehensive Exercises</span>
      </div>

      <div style="font-size: 12.2px; font-weight: bold; color: #2e7d32; margin-bottom: 4px;">
        1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.
      </div>
      <div class="options-bar" style="padding: 4px 10px; margin-bottom: 5px; gap: 10px; font-size: 12.2px;">
        <span class="opt-item"><span class="opt-letter">A</span> {to_ruby("自")}</span>
        <span class="opt-item"><span class="opt-letter">B</span> {to_ruby("无论")}</span>
        <span class="opt-item"><span class="opt-letter">C</span> {to_ruby("允许")}</span>
        <span class="opt-item"><span class="opt-letter">D</span> {to_ruby("冷静")}</span>
        <span class="opt-item"><span class="opt-letter">E</span> {to_ruby("值")}</span>
        <span class="opt-item"><span class="opt-letter">F</span> {to_ruby("鲜")}</span>
      </div>

      <div style="padding-left: 8px; line-height: 1.48; font-size: 12.2px; margin-bottom: 7px;">
        <div>(1) {to_ruby("这位护士工作认真，最大的优点是遇到任何事情都很")} ( &nbsp; ) {to_ruby("。")}</div>
        <div>(2) {to_ruby("这家饭馆的汤味道特别")} ( &nbsp; ) {to_ruby("，每次来我都要点。")}</div>
        <div>(3) ( &nbsp; ) {to_ruby("你多大，在父母眼里，你一直都是那个需要被照顾的孩子。")}</div>
        <div>(4) {to_ruby("看到母亲那么喜欢这件毛衣，我觉得花多少钱都")} ( &nbsp; ) {to_ruby("了。")}</div>
        <div>(5) {to_ruby("小徐")} ( &nbsp; ) {to_ruby("2006年就离开了老家，在上海读大学，毕业后又在那儿工作了。")}</div>
        <div>(6) {to_ruby("我们换条路走吧，前面那个路口不")} ( &nbsp; ) {to_ruby("右转。")}</div>
      </div>

      <div class="options-bar" style="padding: 4px 10px; margin-bottom: 5px; gap: 10px; font-size: 12.2px;">
        <span class="opt-item"><span class="opt-letter">A</span> {to_ruby("估计")}</span>
        <span class="opt-item"><span class="opt-letter">B</span> {to_ruby("另外")}</span>
        <span class="opt-item"><span class="opt-letter">C</span> {to_ruby("待")}</span>
        <span class="opt-item"><span class="opt-letter">D</span> {to_ruby("烦")}</span>
        <span class="opt-item"><span class="opt-letter">E</span> {to_ruby("质量")}</span>
        <span class="opt-item"><span class="opt-letter">F</span> {to_ruby("脾气")}</span>
      </div>

      <div style="padding-left: 8px; line-height: 1.42; font-size: 12px; margin-bottom: 8px;">
        <div>(7) A：{to_ruby("我想买这条裤子送给妈妈。")} / B：{to_ruby("颜色很适合她，")} ( &nbsp; ) {to_ruby("也不错，她应该会喜欢的。")}</div>
        <div>(8) A：{to_ruby("你好像不太开心，没什么事吧？")} / B：{to_ruby("昨天我的银行卡丢了，我现在心里很")} ( &nbsp; ) {to_ruby("。")}</div>
        <div>(9) A：{to_ruby("排队的人这么多，")} ( &nbsp; ) {to_ruby("得等很长时间。")} / B：{to_ruby("他家的包子好吃又便宜，买的人当然多，咱们等等吧。")}</div>
        <div>(10) A：{to_ruby("对不起，我刚刚不应该对你发")} ( &nbsp; ) {to_ruby("。")} / B：{to_ruby("没关系，我知道你这几天心情不好。")}</div>
        <div>(11) A：{to_ruby("请加一碗米饭，")} ( &nbsp; ) {to_ruby("再加一双筷子。")} / B：{to_ruby("好的，马上就来。")}</div>
        <div>(12) A：{to_ruby("周末时我喜欢去公园散步，不喜欢在家")} ( &nbsp; ) {to_ruby("着。")} / B：{to_ruby("周末我也喜欢出去活动活动。")}</div>
      </div>

      <div style="font-size: 12.2px; font-weight: bold; color: #2e7d32; margin-bottom: 4px;">
        2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.
      </div>
      <div class="options-bar" style="padding: 4px 10px; margin-bottom: 6px; gap: 10px; font-size: 12px;">
        <span class="opt-item"><span class="opt-letter">A</span> {to_ruby("忘记了今天是自己的生日")}</span>
        <span class="opt-item"><span class="opt-letter">B</span> {to_ruby("没想到送餐地址是自己家")}</span>
        <span class="opt-item"><span class="opt-letter">C</span> {to_ruby("外卖员的眼睛红了")}</span>
        <span class="opt-item"><span class="opt-letter">D</span> {to_ruby("要注意身体")}</span>
      </div>
      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 7px 10px; font-size: 12.2px; line-height: 1.55; text-indent: 2em;">
        {to_ruby("中午，一个外卖员到奶茶店取")}<span style="font-size: 10.5px; color: #4a5568;">（qǔ, fetch）</span>{to_ruby("餐，拿到后一看，")} <span class="blank" style="min-width: 70px;"></span> {to_ruby("，上面还写着：“爸爸，生日快乐！天气很热，")} <span class="blank" style="min-width: 70px;"></span> {to_ruby("。”原来")}<span style="font-size: 10.5px; color: #4a5568;">（yuánlái, as a matter of fact）</span>{to_ruby("，外卖员忙着工作，")} <span class="blank" style="min-width: 70px;"></span> {to_ruby("，但他的女儿没有忘。看着这份生日礼物，")} <span class="blank" style="min-width: 70px;"></span> {to_ruby("。他喝了奶茶，又继续努力工作。")}
      </div>

      <div class="page-footer">022</div>
    </div>
    """

def page_023_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第12课 幸福的家庭")}</div>
        <div class="hb-pinyin">Dì-12 Kè Xìngfú de Jiātíng</div>
      </div>

      <div style="font-size: 12.8px; font-weight: bold; color: #2e7d32; margin-bottom: 4px;">
        ■ {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.
      </div>

      <div style="text-align: center; margin: 4px 0;">
        <img src="{p37_photos_p}" style="width: 96%; max-height: 125px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
      </div>

      <div style="padding-left: 12px; line-height: 1.65; margin-bottom: 8px; font-size: 12.5px;">
        <div>(1) {to_ruby("老家：")} <span class="blank" style="min-width: 340px;"></span></div>
        <div>(2) {to_ruby("烦：")} <span class="blank" style="min-width: 340px;"></span></div>
        <div>(3) {to_ruby("商量：")} <span class="blank" style="min-width: 340px;"></span></div>
      </div>

      <div class="sec-heading" style="margin: 6px 0 6px 0;">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动")} Task-Based Activities</span>
      </div>

      <div style="background: #fafafa; border: 1px solid #e0e0e0; border-radius: 6px; padding: 7px 11px; margin-bottom: 7px;">
        <div style="font-weight: bold; color: #1b5e20; margin-bottom: 2px; font-size: 12.5px;">
          👥 {to_ruby("角色扮演")} Role-Play
        </div>
        <div style="font-size: 12px; line-height: 1.48; color: #4a5568;">
          {to_ruby("参考课文内容，三人一组，一人扮演杨同乐，两人扮演杨同乐的父母。周末晚上，杨同乐给父母打电话聊天儿。")}
          <span style="font-size: 11px; color: #718096;">
            Based on the text, work in groups of three. One person plays Yang Tongle, and the other two play his parents. Imagine it is a weekend evening, and Yang Tongle calls his parents to chat.
          </span>
        </div>
      </div>

      <div style="background: #f1f8e9; border: 1px solid #c8e6c9; border-radius: 6px; padding: 7px 11px; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px; font-size: 12.5px;">
          ✍️ {to_ruby("写作")} Writing
        </div>
        <div style="font-size: 12px; line-height: 1.48; color: #2d3748;">
          {to_ruby("有的人生活在大家庭（爷爷、奶奶、父母、孩子等生活在一起）里，有的人生活在小家庭（只有父母和孩子）里，你喜欢大家庭，还是喜欢小家庭？请写一篇短文，说说你的理由，不少于140字。")}
          <span style="font-size: 11px; color: #558b2f;">
            Some people live in extended families (with grandparents, parents, and children living together), while others live in nuclear families (with only parents and children). Which type of family do you prefer, the big one or the small one? Please write a short passage to explain your reasons. It should be at least 140 characters.
          </span>
        </div>
      </div>

      <div class="sec-heading" style="margin: 6px 0 6px 0;">
        <span class="sec-badge">小语的彩蛋</span>
        <span>{to_ruby("中国人的家庭观念")} Xiaoyu's Bonus Content 12-1</span>
      </div>
      <div style="display: flex; align-items: center; gap: 12px; background: #f1f8e9; border: 1px solid #c8e6c9; border-radius: 8px; padding: 8px 12px;">
        <img src="{p37_bonus_p}" style="height: 125px; width: auto; border-radius: 6px; border: 1px solid #a5d6a7; object-fit: contain;" />
        <div style="flex: 1;">
          <div style="font-size: 14.5px; font-weight: bold; color: #1b5e20; margin-bottom: 4px;">
            🎬 {to_ruby("中国人的家庭观念")}
          </div>
          <div style="font-size: 12px; color: #2e7d32; font-weight: bold;">The Chinese Concept of Family</div>
        </div>
      </div>

      <div class="page-footer">023</div>
    </div>
    """

def page_024_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第12课</span> • <span>幸福的家庭</span>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结")} Learning Summary</span>
      </div>

      <div style="font-size: 13px; color: #2d3748; margin-bottom: 10px; line-height: 1.6;">
        {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于幸福家庭的话题，你能表达了吗？请想一想，填写下边的表格：")}
        <div style="font-size: 11.8px; color: #64748b; margin-top: 4px;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in "Xiaoyu's Classroom"? Can you communicate effectively on the topic of happy families? Please reflect on these questions and complete the table below:
        </div>
      </div>

      <table class="summary-table" style="font-size: 12.2px; margin-top: 14px;">
        <tr>
          <th style="width: 58%;">{to_ruby("内容")} Content</th>
          <th style="width: 14%;">{to_ruby("没问题")}<br><span style="font-size: 10px; font-weight: normal;">No Problem</span></th>
          <th style="width: 14%;">{to_ruby("还可以")}<br><span style="font-size: 10px; font-weight: normal;">It's OK</span></th>
          <th style="width: 14%;">{to_ruby("需要努力")}<br><span style="font-size: 10px; font-weight: normal;">Need to Improve</span></th>
        </tr>
        <tr>
          <td>
            {to_ruby("能使用本课“烦、脾气、道歉、老家、父子、母子、待”等词语，谈论幸福家庭的话题。")}
            <div style="font-size: 11px; color: #64748b; margin-top: 3px;">Be able to use key vocabulary from this lesson, such as "烦", "脾气", "道歉", "老家", "父子", "母子", and "待", to discuss the topic of happy families.</div>
          </td>
          <td style="text-align: center;">□</td>
          <td style="text-align: center;">□</td>
          <td style="text-align: center;">□</td>
        </tr>
        <tr>
          <td>
            {to_ruby("能理解并运用“不怎么”、双重否定、“无论……，都/也……”、“为了……而……”等语言点。")}
            <div style="font-size: 11px; color: #64748b; margin-top: 3px;">Be able to understand and apply language points such as "不怎么", double negation, "无论……，都/也……", and "为了……而……".</div>
          </td>
          <td style="text-align: center;">□</td>
          <td style="text-align: center;">□</td>
          <td style="text-align: center;">□</td>
        </tr>
        <tr>
          <td>
            {to_ruby("能表达幸福的家庭应该是什么样子的，能讲述幸福家庭的故事。")}
            <div style="font-size: 11px; color: #64748b; margin-top: 3px;">Be able to express your views on what a happy family should be like and share stories of happy families.</div>
          </td>
          <td style="text-align: center;">□</td>
          <td style="text-align: center;">□</td>
          <td style="text-align: center;">□</td>
        </tr>
      </table>

      <div class="page-footer">024</div>
    </div>
    """

def build_lesson_12():
    pages_html = [
        page_013_html(),
        page_014_html(),
        page_015_html(),
        page_016_html(),
        page_017_html(),
        page_018_html(),
        page_019_html(),
        page_020_html(),
        page_021_html(),
        page_022_html(),
        page_023_html(),
        page_024_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 12 (Pages 27 to 38)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_12_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_12_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 12 pages (Lesson 12)...")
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
            img_p = os.path.join(WORK_DIR, f"lesson12_page_{i+1:02d}.png")
            pix.save(img_p)
        print("All page preview images saved to work directory.")
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_12()
