# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 16 (Pages 76 to 87 / Textbook 062 to 073)
with full typography Ruby Pinyin annotations and 100% real textbook content.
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

PINYIN_OVERRIDES = {
    "计划赶不上变化": [("计", "jì"), ("划", "huà"), ("赶", "gǎn"), ("不", "bu"), ("上", "shàng"), ("变", "biàn"), ("化", "huà")],
    "赶不上": [("赶", "gǎn"), ("不", "bu"), ("上", "shàng")],
    "杨同乐": [("杨", "yáng"), ("同", "tóng"), ("乐", "lè")],
    "王一雪": [("王", "wáng"), ("一", "yī"), ("雪", "xuě")],
    "南京": [("南", "nán"), ("京", "jīng")],
    "调整": [("调", "tiáo"), ("整", "zhěng")],
    "还得": [("还", "hái"), ("得", "děi")],
    "睡一觉": [("睡", "shuì"), ("一", "yí"), ("觉", "jiào")],
    "睡觉": [("睡", "shuì"), ("觉", "jiào")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "准备得": [("准", "zhǔn"), ("备", "bèi"), ("得", "de")],
    "讲得": [("讲", "jiǎng"), ("得", "de")],
    "过得": [("过", "guò"), ("得", "de")],
    "做得": [("做", "zuò"), ("得", "de")],
    "变得": [("变", "biàn"), ("得", "de")],
    "长得": [("长", "zhǎng"), ("得", "de")],
    "强": [("强", "qiáng")],
    "较强": [("较", "jiào"), ("强", "qiáng")],
    "重新": [("重", "chóng"), ("新", "xīn")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "不得不": [("不", "bù"), ("得", "dé"), ("不", "bù")],
    "说不定": [("说", "shuō"), ("不", "bu"), ("定", "dìng")],
    "请假": [("请", "qǐng"), ("假", "jià")],
    "为了": [("为", "wèi"), ("了", "le")],
    "以为": [("以", "yǐ"), ("为", "wéi")],
    "因为": [("因", "yīn"), ("为", "wèi")],
    "为什么": [("为", "wèi"), ("什", "shén"), ("么", "me")],
    "试着": [("试", "shì"), ("着", "zhe")],
    "逛了逛": [("逛", "guàng"), ("了", "le"), ("逛", "guàng")],
    "看了一部": [("看", "kàn"), ("了", "le"), ("一", "yí"), ("部", "bù")],
    "一部": [("一", "yí"), ("部", "bù")],
    "一部分": [("一", "yí"), ("部", "bù"), ("分", "fèn")],
    "部分": [("部", "bù"), ("分", "fèn")],
    "一切": [("一", "yí"), ("切", "qiè")],
    "一次": [("一", "yí"), ("次", "cì")],
    "一下": [("一", "yí"), ("下", "xià")],
    "一些": [("一", "yì"), ("些", "xiē")],
    "一点儿": [("一", "yì"), ("点", "diǎn"), ("儿", "r")],
    "一会儿": [("一", "yí"), ("会", "huì"), ("儿", "r")],
    "一定": [("一", "yí"), ("定", "dìng")],
    "一遍": [("一", "yí"), ("遍", "biàn")],
    "一边": [("一", "yì"), ("边", "biān")],
    "第一位": [("第", "dì"), ("一", "yī"), ("位", "wèi")],
    "第一": [("第", "dì"), ("一", "yī")],
    "聊天儿": [("聊", "liáo"), ("天", "tiān"), ("儿", "r")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "着": [("着", "zhe")],
    "什么": [("什", "shén"), ("么", "me")],
    "怎么": [("怎", "zěn"), ("么", "me")],
    "这么": [("这", "zhè"), ("么", "me")],
    "那么": [("那", "nà"), ("么", "me")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "人们": [("人", "rén"), ("们", "men")],
    "朋友": [("朋", "péng"), ("友", "you")],
    "朋友们": [("朋", "péng"), ("友", "you"), ("们", "men")],
    "早晨": [("早", "zǎo"), ("晨", "chen")],
    "喜欢": [("喜", "xǐ"), ("欢", "huan")],
    "时候": [("时", "shí"), ("候", "hou")],
    "事情": [("事", "shì"), ("情", "qing")],
    "看看": [("看", "kàn"), ("看", "kan")],
    "聊聊": [("聊", "liáo"), ("聊", "liao")],
    "东西": [("东", "dōng"), ("西", "xi")],
    "明白": [("明", "míng"), ("白", "bai")],
    "松弛感": [("松", "sōng"), ("弛", "chí"), ("感", "gǎn")],
    "还是": [("还", "hái"), ("是", "shì")],
    "还有": [("还", "hái"), ("有", "yǒu")],
    "还": [("还", "hái")],
    "都": [("都", "dōu")],
    "和": [("和", "hé")],
    "好": [("好", "hǎo")],
    "好吧": [("好", "hǎo"), ("吧", "ba")],
    "好好": [("好", "hǎo"), ("好", "hǎo")],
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

# Asset paths for Lesson 16
p76_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p76_photos.png")).replace("\\", "/")
p77_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p77_photo.png")).replace("\\", "/")
p79_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p79_photo.png")).replace("\\", "/")
p81_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p81_photo.png")).replace("\\", "/")
p86_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p86_photos.png")).replace("\\", "/")
p86_bonus_p = os.path.abspath(os.path.join(CROPS_DIR, "p86_bonus.png")).replace("\\", "/")

# Exact Vocab lists from native scans
v_p77 = [
    ("①", "本来", "běnlái", "adv./adj.", "originally; original"),
    ("②", "只好", "zhǐhǎo", "adv.", "have to"),
    ("③", "赶上", "gǎnshàng", "v.", "catch up with"),
    ("④", "旅行", "lǚxíng", "v.", "travel"),
    ("⑤", "推迟", "tuīchí", "v.", "delay"),
    ("⑥", "取消", "qǔxiāo", "v.", "cancel"),
    ("⑦", "可惜", "kěxī", "adj.", "regrettable"),
    ("⑧", "确实", "quèshí", "adv.", "really"),
    ("⑨", "等到", "děngdào", "prep.", "by the time"),
]

v_p80 = [
    ("⑩", "早晨", "zǎochen", "n.", "morning"),
    ("⑪", "忽然", "hūrán", "adv.", "suddenly"),
    ("⑫", "增加", "zēngjiā", "v.", "increase"),
    ("⑬", "调整", "tiáozhěng", "v.", "adjust"),
    ("⑭", "错误", "cuòwù", "n./adj.", "mistake; wrong"),
    ("⑮", "并且", "bìngqiě", "conj.", "and"),
    ("⑯", "例子", "lìzi", "n.", "example"),
    ("⑰", "关键", "guānjiàn", "n./adj.", "key; crucial"),
]

v_p81 = [
    ("⑱", "详细", "xiángxì", "adj.", "detailed"),
    ("⑲", "时间表", "shíjiānbiǎo", "n.", "schedule"),
    ("⑳", "把握", "bǎwò", "n.", "certainty"),
    ("㉑", "相反", "xiāngfǎn", "conj./adj.", "instead; opposite"),
    ("㉒", "部分", "bùfen", "n.", "part"),
    ("㉓", "轻松", "qīngsōng", "adj.", "relaxed"),
    ("㉔", "标准", "biāozhǔn", "adj./n.", "standard"),
    ("㉕", "严格", "yángé", "adj./v.", "strict; rigorously enforce"),
    ("㉖", "取得", "qǔdé", "v.", "gain"),
    ("㉗", "说不定", "shuōbudìng", "adv.", "perhaps"),
    ("㉘", "灵活", "línghuó", "adj.", "flexible"),
]

v_p84 = [
    ("㉙", "一切", "yíqiè", "pron.", "everything"),
    ("㉚", "却", "què", "adv.", "but"),
    ("㉛", "不得不", "bùdébù", "adv.", "have to"),
    ("㉜", "约", "yuē", "v./adv.", "make an appointment; about"),
    ("㉝", "不便", "búbiàn", "adj./v.", "inconvenient; be unsuitable (to do sth)"),
    ("㉞", "失望", "shīwàng", "adj./v.", "disappointed; lose hope"),
    ("㉟", "也许", "yěxǔ", "adv.", "perhaps"),
    ("㊱", "逛", "guàng", "v.", "stroll"),
    ("㊲", "有趣", "yǒuqù", "adj.", "interesting"),
    ("㊳", "观看", "guānkàn", "v.", "watch"),
    ("㊴", "部", "bù", "m.", "for books, films, etc."),
    ("㊵", "无法", "wúfǎ", "v.", "have no way (in doing sth)"),
    ("㊶", "接受", "jiēshòu", "v.", "accept"),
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
    font-size: 13px; line-height: 1.48;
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
    font-size: 13.6px;
    line-height: 2.15;
    margin: 0 0.5px;
  }
  rt {
    font-size: 8.9px;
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
    margin-bottom: 8px;
  }
  .header-bar-alt {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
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
    padding: 15px 22px;
    border-radius: 8px;
    margin-bottom: 14px;
    box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
  }
  .lesson-banner rt { color: #e8f5e9 !important; }
  .lb-num { font-size: 13.5px; font-weight: bold; letter-spacing: 1px; opacity: 0.9; margin-bottom: 2px; }
  .lb-title-zh { font-size: 25px; font-weight: bold; letter-spacing: 2px; }
  .lb-title-en { font-size: 13.5px; font-style: italic; opacity: 0.9; margin-top: 3px; }

  .objectives-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 4px solid #2e7d32;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 12px;
  }
  .obj-title { font-weight: bold; color: #2e7d32; font-size: 13.5px; margin-bottom: 5px; }
  .obj-item { font-size: 12px; line-height: 1.5; margin-bottom: 5px; color: #2d3748; }
  .obj-item:last-child { margin-bottom: 0; }
  .obj-item .en { color: #718096; display: block; margin-top: 1px; font-size: 11px; }

  .sec-heading {
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 9px 0 6px 0;
    font-weight: bold;
    color: #2e7d32;
    font-size: 14px;
  }
  .sec-badge {
    background: #2e7d32;
    color: white;
    padding: 2px 7px;
    border-radius: 4px;
    font-size: 11.8px;
  }

  .warmup-box {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 10px 12px;
    margin-bottom: 10px;
    background: #fafafa;
  }
  .warmup-sub { font-weight: bold; color: #2d3748; margin-bottom: 5px; font-size: 12.8px; }
  .warmup-sub-en { font-weight: normal; color: #718096; font-size: 11.2px; margin-left: 4px; }

  .listen-box {
    background: #f1f8e9;
    border: 1px solid #c5e1a5;
    border-radius: 6px;
    padding: 6px 11px;
    margin-bottom: 8px;
    font-size: 11.8px;
  }
  .listen-header { font-weight: bold; color: #33691e; margin-bottom: 3px; }
  .listen-q { margin: 2px 0; }
  .listen-opts {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 2px;
    margin-left: 12px;
    color: #374151;
  }

  .text-container { display: flex; gap: 12px; margin-bottom: 8px; }
  .text-body { flex: 1.25; }
  .text-sidebar {
    flex: 1.05;
    background: #fdfbf7;
    border: 1px solid #f0e6d2;
    border-radius: 6px;
    padding: 6px 8px;
  }

  .dialogue-turn { margin-bottom: 5px; line-height: 2.02; font-size: 12.5px; }
  .d-role { font-weight: bold; color: #2e7d32; margin-right: 4px; display: inline-block; }

  .prose-text {
    line-height: 2.06;
    font-size: 12.6px;
    text-indent: 2em;
    margin-bottom: 5px;
  }

  .vocab-box {
    background: #fdfbf7;
    border: 1px solid #f0e6d2;
    border-radius: 6px;
    padding: 6px 10px;
    margin-bottom: 8px;
  }
  .vocab-table { width: 100%; border-collapse: collapse; font-size: 10.8px; line-height: 1.28; }
  .vocab-table td { padding: 2px 2px; vertical-align: top; }
  .v-num { width: 15px; color: #2e7d32; font-weight: bold; }
  .v-han { font-weight: bold; color: #1a202c; white-space: nowrap; }
  .v-py { color: #2e7d32; white-space: nowrap; padding-left: 3px !important; }
  .v-pos { color: #718096; font-style: italic; white-space: nowrap; }
  .v-eng { color: #4b5563; font-size: 10.2px; line-height: 1.24; }
  .v-divider { width: 8px; border-left: 1px dashed #cbd5e0; }

  .classroom-card {
    background: #f9fbf9;
    border: 1px solid #d4ecd5;
    border-radius: 6px;
    padding: 8px 11px;
    margin-top: 7px;
    margin-bottom: 7px;
  }
  .cr-title { font-weight: bold; color: #1b5e20; font-size: 13px; margin-bottom: 3px; }
  .cr-desc { font-size: 11.4px; line-height: 1.45; color: #374151; margin-bottom: 4px; }
  .cr-example { font-size: 12px; line-height: 1.95; margin: 2px 0; padding-left: 10px; border-left: 2px solid #81c784; }

  .ex-block { margin-bottom: 8px; }
  .ex-num { font-weight: bold; color: #2e7d32; margin-bottom: 3px; font-size: 12.4px; }
  .word-bank {
    background: #f0fdf4;
    border: 1px dashed #86efac;
    padding: 5px 10px;
    border-radius: 6px;
    margin: 4px 0 6px 0;
    text-align: center;
    font-size: 12px;
    color: #166534;
  }
  .fill-item { margin: 3.5px 0; line-height: 1.85; font-size: 12px; }
  .blank {
    display: inline-block;
    border-bottom: 1px solid #1a202c;
    min-width: 60px;
    height: 16px;
    margin: 0 3px;
    vertical-align: bottom;
  }

  .sum-table { width: 100%; border-collapse: collapse; font-size: 11.5px; margin-top: 8px; }
  .sum-table th { background: #e8f5e9; color: #1b5e20; border: 1px solid #c8e6c9; padding: 7px 6px; text-align: center; }
  .sum-table td { border: 1px solid #e0e0e0; padding: 7px 8px; vertical-align: middle; }
  .st-content { width: 55%; font-size: 11.4px; line-height: 1.48; }
  .st-opt { width: 15%; text-align: center; color: #4a5568; }
"""

def page_062_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第16课 计划赶不上变化")}</div>
        <div class="hb-pinyin">Dì-16 Kè Jìhuà Gǎnbushàng Biànhuà</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 16</div>
        <div class="lb-title-zh">{to_ruby("计划赶不上变化")}</div>
        <div class="lb-title-en">Plans can't keep up with changes</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流生活和工作中的计划与变化。")}
          <span class="en">Be able to understand and discuss plans and changes in both life and work.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达自己的计划安排和调整方式。")}
          <span class="en">Be able to describe your plans, arrangements, and adjustments orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解人们对做计划的不同看法以及如何应对变化。")}
          <span class="en">Understand people's different views on making plans and how they cope with changes.</span>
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
          <img src="{p76_photos_p}" style="width: 92%; max-height: 195px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.2px; margin-top: 6px;">
          <span>A {to_ruby("时间表")} (shíjiānbiǎo)</span>
          <span>B {to_ruby("观看")} (guānkàn)</span>
          <span>C {to_ruby("增加")} (zēngjiā)</span>
          <span>D {to_ruby("早晨")} (zǎochen)</span>
          <span>E {to_ruby("旅行")} (lǚxíng)</span>
          <span>F {to_ruby("失望")} (shīwàng)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.3px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你平时经常做计划吗？一般会做哪些计划？")}</div>
          <div>(2) {to_ruby("你觉得做计划重要吗？为什么？")}</div>
        </div>
      </div>

      <div class="page-footer">062</div>
    </div>
    """

def page_063_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第16课</span> • <span>计划赶不上变化</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 5px; font-style: italic;">
        {to_ruby("在王一雪家，王一雪和白家月在聊天儿。")}<br>
        <span style="font-size: 10.6px; color: #718096;">At Wang Yixue's home, she and Bai Jiayue were chatting.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 16-1</div>
        <div class="listen-q">
          (1) {to_ruby("白家月本来计划周末做什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("去旅游")}</div>
            <div>B {to_ruby("买机票")}</div>
            <div>C {to_ruby("订酒店")}</div>
            <div>D {to_ruby("在家复习")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("王一雪建议白家月什么时候去旅游？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("明天")}</div>
            <div>B {to_ruby("这个周末")}</div>
            <div>C {to_ruby("下个周末")}</div>
            <div>D {to_ruby("考试结束后")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.4;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("家月，周末你还打算去南京旅游吗？我去年去过那里，可以给你介绍一下。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("本来都计划好了，可是昨天突然接到通知，下周学校要安排一次考试，所以周末只好在家复习了。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("真是计划赶不上变化啊！看来你的旅行计划只能推迟了。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("是的，我已经把机票和酒店取消了。虽然有点儿可惜，但学习更重要。")}</div>
        </div>
        <div style="flex: 0.85; text-align: center; display: flex; align-items: center;">
          <img src="{p77_photo_p}" style="width: 100%; max-height: 135px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-bottom: 6px;">
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("学习确实要放在第一位。等到考试结束后，你再找个时间去。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("我也是这么想的，以后肯定还有很多机会。")}</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 3px;">{to_ruby("生词 New Words 16-2")}</div>
        {fmt_vocab_table(v_p77, cols=2)}
      </div>

      <div class="page-footer">063</div>
    </div>
    """

def page_064_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第16课 计划赶不上变化")}</div>
        <div class="hb-pinyin">Dì-16 Kè Jìhuà Gǎnbushàng Biànhuà</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("白家月为什么周末不能去南京了？")}<br>
          (2) {to_ruby("旅行计划推迟后，白家月做什么了？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.98; font-size: 12.2px; background: #f8fafc; border-radius: 6px; padding: 8px 10px;">
          {to_ruby("白家月本来计划……，可是昨天突然……，下周学校要……。她周末需要……，旅游计划……。她已经把……，虽然……，但学习……。她打算……后，找个时间……。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 12px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">1. {to_ruby("“把”字句“主语+把+宾语+动词+了”")} "把" Sentence "Subject+把+Object+Verb+了"</div>
        <div class="cr-desc">
          {to_ruby("“把”字句“主语+把+宾语+动词+了”表示对确定的人或事物做出相应的处置，并产生某种结果。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The "把" sentence "Subject+把+Object+Verb+了" indicates that a targeted action is performed on a specific, definite person or object, resulting in a clear, completed outcome. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("我已经把机票和酒店取消了。")}<br>
          (2) {to_ruby("你把灯关了吧，我想睡觉了。")}<br>
          (3) {to_ruby("你别忘了把衣服洗了，明天还得穿呢。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 5px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.05;">
          <div>(1) A： <span class="blank" style="min-width: 220px;"></span>？</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("好，我也觉得房间里挺热的。")}</div>
          <div>(2) A： <span class="blank" style="min-width: 220px;"></span>。</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("放心吧，我一会儿就去图书馆。")}</div>
          <div>(3) A：{to_ruby("快")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("这样你才能快点儿好。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("好的，吃完药我再睡一觉。")}</div>
        </div>
      </div>

      <div class="page-footer">064</div>
    </div>
    """

def page_065_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第16课</span> • <span>计划赶不上变化</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 5px; font-style: italic;">
        {to_ruby("在公司，王一雪和杨同乐在谈论工作。")}<br>
        <span style="font-size: 10.6px; color: #718096;">In the office, Wang Yixue and Yang Tongle were discussing work matters.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 16-3</div>
        <div class="listen-q">
          (1) {to_ruby("杨同乐接到了什么通知？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("会议时间变化了")}</div>
            <div>B {to_ruby("会议材料要调整")}</div>
            <div>C {to_ruby("会议地点变化了")}</div>
            <div>D {to_ruby("会议内容增加了")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("王一雪让杨同乐做什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("检查细节问题")}</div>
            <div>B {to_ruby("重新准备材料")}</div>
            <div>C {to_ruby("通知会议地点")}</div>
            <div>D {to_ruby("安排会议时间")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.32;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("刚接到通知，明天早晨的会议，时间改到下周了。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("啊？时间都安排好了，怎么说变就变了？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("是啊，没想到忽然要改时间。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("好吧，那再看看有没有新的安排，或者增加的会议内容。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("好的。会议材料还需要调整吗？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("再检查一下有没有细节上的错误，并且试着增加一些例子，把内容准备得更全一些。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("没问题，这样效果肯定会更好。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("看来有时候变化不一定是坏事，关键是我们怎么去适应变化。")}</div>
        </div>

        <div style="flex: 0.92; display: flex; flex-direction: column; gap: 8px;">
          <div style="background: #f0fdf4; border: 1px dashed #86efac; border-radius: 6px; padding: 7px 9px; font-size: 11px; line-height: 1.5; color: #2d3748;">
            <strong style="color: #1b5e20;">💡 {to_ruby("小语助力 Xiaoyu's Tip")}</strong><br>
            {to_ruby("“说+动词/形容词+就+动词/形容词”表示动作、状态或变化出现得快。例如：（他）说去就去、（天气）说冷就冷、（安排）说变就变。")}<br>
            <span style="color: #718096; font-size: 10px;">“说+Verb/Adjective+就+Verb/Adjective” indicates that an action, state, or change occurs rapidly or unexpectedly.</span>
          </div>
          <img src="{p79_photo_p}" style="width: 100%; max-height: 215px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="page-footer">065</div>
    </div>
    """

def page_066_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第16课 计划赶不上变化")}</div>
        <div class="hb-pinyin">Dì-16 Kè Jìhuà Gǎnbushàng Biànhuà</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 16-4")}</div>
        {fmt_vocab_table(v_p80, cols=1)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.72; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("王一雪建议怎么调整会议材料？")}<br>
          (2) {to_ruby("对于变化，王一雪是怎么看的？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">2. {to_ruby("递进复句“……，并且……”")} Progressive Complex Sentence "……, 并且……"</div>
        <div class="cr-desc">
          {to_ruby("递进复句“……，并且……”中的“并且”用来连接动作或情况，表示进一步说明。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">In the progressive complex sentence "……, 并且……", "并且" connects actions or situations to build on a point or add further detail. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("再检查一下有没有细节上的错误，并且试着增加一些例子。")}<br>
          (2) {to_ruby("他按时完成了任务，并且做得很好。")}<br>
          (3) {to_ruby("人们的生活水平提高了，并且生活方式也发生了很大的变化。")}
        </div>
      </div>

      <div>
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.92;">
          <div>(1) A：{to_ruby("你觉得小王这个人怎么样？")} &nbsp;&nbsp; B： <span class="blank" style="min-width: 220px;"></span>。</div>
          <div>(2) A：{to_ruby("为什么你建议我看这本书？")} &nbsp;&nbsp; B： <span class="blank" style="min-width: 220px;"></span>。</div>
          <div>(3) A：{to_ruby("明天的会议，你做好准备了吗？")} &nbsp;&nbsp; B： <span class="blank" style="min-width: 200px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">066</div>
    </div>
    """

def page_067_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第16课</span> • <span>计划赶不上变化</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("课文 3 Text 3")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 5px; font-style: italic;">
        {to_ruby("在课堂上，白家月表达自己对做计划的看法。")}<br>
        <span style="font-size: 10.6px; color: #718096;">In class, Bai Jiayue shared her thoughts on making plans.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 16-5</div>
        <div class="listen-q">
          (1) {to_ruby("有的人为什么喜欢做计划？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("可以省钱")}</div>
            <div>B {to_ruby("可以省时间")}</div>
            <div>C {to_ruby("做事更有把握")}</div>
            <div>D {to_ruby("感觉比较轻松")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("根据课文，不做计划可能会有什么结果？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("带来新的发现")}</div>
            <div>B {to_ruby("让任务变简单")}</div>
            <div>C {to_ruby("提前完成任务")}</div>
            <div>D {to_ruby("增加工作压力")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body">
          <p class="prose-text">
            {to_ruby("在生活和工作中，有的人喜欢做计划，他们会提前安排好每天要做的事情，然后按照详细的时间表去完成任务，觉得这样做更有把握。相反，也有一部分人不爱做计划，他们认为随意一些也很好，想到什么就去做什么，感觉这样比较轻松。")}
          </p>
          <p class="prose-text">
            {to_ruby("其实，事前做计划是好是坏没有标准答案。严格按照计划做事，常常能取得不错的效果；而不做计划，说不定也会带来新的发现。无论做不做计划，只要既能按时完成任务，又能根据情况灵活调整，就是适合自己的方式。")}
          </p>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 5px;">
            <img src="{p81_photo_p}" style="width: 100%; max-height: 112px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.6px; margin-bottom: 3px;">{to_ruby("生词 New Words 16-6")}</div>
          {fmt_vocab_table(v_p81)}
        </div>
      </div>

      <div class="page-footer">067</div>
    </div>
    """

def page_068_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第16课 计划赶不上变化")}</div>
        <div class="hb-pinyin">Dì-16 Kè Jìhuà Gǎnbushàng Biànhuà</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("喜欢做计划的人一般是怎么安排事情的？")}<br>
          (2) {to_ruby("事前做计划是好是坏？为什么？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.95; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 7px 10px;">
          {to_ruby("在生活和工作中，有的人喜欢做计划，他们会……，然后按照……，觉得这样做……。相反，也有一部分人……，他们认为……，想到什么……，感觉……。")}<br>
          {to_ruby("其实，事前做计划是好是坏……。严格按照计划做事，常常能……；而不做计划，说不定……。无论做不做计划，只要既能……，又能……，就是……。")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">3. {to_ruby("固定短语“说不定”")} Set Phrase "说不定"</div>
        <div class="cr-desc">
          {to_ruby("固定短语“说不定”表示对可能发生的情况或结果的推测、估计。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The set phrase "说不定" indicates speculation and estimation about possibilities, likelihoods, or potential outcomes. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("不做计划，说不定也会带来新的发现。")}<br>
          (2) {to_ruby("今天这么阴，说不定会下雨。")}<br>
          (3) {to_ruby("你再试一次，说不定就成功了。")}
        </div>
      </div>

      <div style="margin-top: 6px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.4px; margin-bottom: 4px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 2.0;">
          <div>(1) {to_ruby("他今天没来，")} <span class="blank" style="min-width: 180px;"></span>。（{to_ruby("有事")}）</div>
          <div>(2) <span class="blank" style="min-width: 180px;"></span>，{to_ruby("再等一会儿吧。（路上）")}</div>
          <div>(3) {to_ruby("这件事你找经理说吧，")} <span class="blank" style="min-width: 180px;"></span>。（{to_ruby("同意")}）</div>
        </div>
      </div>

      <div class="page-footer">068</div>
    </div>
    """

def page_069_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第16课</span> • <span>计划赶不上变化</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("计划与变化 Plans and Changes")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 16-7</div>
        <div class="listen-q">
          (1) {to_ruby("根据课文，变化可能会带来什么影响？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("心情变得更加愉快")}</div>
            <div>B {to_ruby("以后不用再做计划")}</div>
            <div>C {to_ruby("让事情更容易完成")}</div>
            <div>D {to_ruby("给生活带来新可能")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("面对变化，人们应该怎么做？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("随意地安排计划")}</div>
            <div>B {to_ruby("坚持本来的计划")}</div>
            <div>C {to_ruby("发现并解决问题")}</div>
            <div>D {to_ruby("接受并适应变化")}</div>
          </div>
        </div>
      </div>

      <div style="margin: 10px 0 12px 0; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px 16px;">
        <p class="prose-text">
          {to_ruby("人们常说“计划赶不上变化”。有时候，你准备好了一切，却突然出现了新情况，让你不得不改变计划。比如准备出去旅行，可能因为有事而取消；约好见朋友，可能因为天气不好而推迟。")}
        </p>
        <p class="prose-text">
          {to_ruby("虽然变化经常打乱计划，给我们带来不便，甚至让人感到失望，但这些变化也许会给生活带来新的可能。比如没去成旅行，于是在家门口的小公园逛了逛，发现那里也很有趣；没见到朋友，于是在家观看了一部电影，心情也变得很愉快。")}
        </p>
        <p class="prose-text" style="margin-bottom: 0;">
          {to_ruby("生活中很多变化是无法提前知道的，我们要做的就是学会接受变化、适应变化，在变化中找到新的解决办法。这样不仅能锻炼自己在面对不同情况时解决问题的能力，也能让我们的生活更轻松。")}
        </p>
      </div>

      <div class="page-footer">069</div>
    </div>
    """

def page_070_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第16课 计划赶不上变化")}</div>
        <div class="hb-pinyin">Dì-16 Kè Jìhuà Gǎnbushàng Biànhuà</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 16-8")}</div>
        {fmt_vocab_table(v_p84, cols=1)}
      </div>

      <div style="font-size: 12px; line-height: 1.7; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("“计划赶不上变化”是什么意思？")}<br>
          (2) {to_ruby("我们为什么应该积极适应变化？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">4. {to_ruby("关联副词“却”")} Connective Adverb "却"</div>
        <div class="cr-desc">
          {to_ruby("关联副词“却”表示转折。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The connective adverb "却" indicates a contrast or a turn in meaning. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("你准备好了一切，却突然出现了新情况，让你不得不改变计划。")}<br>
          (2) {to_ruby("他通过了面试，却一点儿也不激动。")}<br>
          (3) {to_ruby("她长得很像她姐姐，性格却完全不同。")}
        </div>
      </div>

      <div>
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.85;">
          <div>(1) {to_ruby("他没有做太多准备，")} <span class="blank" style="min-width: 190px;"></span>。</div>
          <div>(2) {to_ruby("我觉得这个电影很有趣，")} <span class="blank" style="min-width: 190px;"></span>。</div>
          <div>(3) {to_ruby("这些打折的商品虽然便宜，")} <span class="blank" style="min-width: 190px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">070</div>
    </div>
    """

def page_071_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第16课</span> • <span>计划赶不上变化</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("等到")} &nbsp;&nbsp; B {to_ruby("关键")} &nbsp;&nbsp; C {to_ruby("例子")} &nbsp;&nbsp; D {to_ruby("本来")} &nbsp;&nbsp; E {to_ruby("确实")} &nbsp;&nbsp; F {to_ruby("可惜")}
        </div>
        <div class="fill-item">(1) {to_ruby("要想提高成绩，")} <span class="blank"></span> {to_ruby("是坚持每天复习。")}</div>
        <div class="fill-item">(2) {to_ruby("他")} <span class="blank"></span> {to_ruby("说得很对，我也同意他的看法。")}</div>
        <div class="fill-item">(3) {to_ruby("你没能参加文化节活动，真是太")} <span class="blank"></span> {to_ruby("了。")}</div>
        <div class="fill-item">(4) <span class="blank"></span> {to_ruby("工作不那么忙了，我想和家人去旅游。")}</div>
        <div class="fill-item">(5) {to_ruby("我")} <span class="blank"></span> {to_ruby("打算周末出去玩，可是后来有事，就没去成。")}</div>
        <div class="fill-item">(6) {to_ruby("王老师讲课时常常会用一些")} <span class="blank"></span> {to_ruby("帮助学生们更好地理解。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 4px;">
        <div class="word-bank">
          A {to_ruby("约")} &nbsp;&nbsp; B {to_ruby("标准")} &nbsp;&nbsp; C {to_ruby("相反")} &nbsp;&nbsp; D {to_ruby("详细")} &nbsp;&nbsp; E {to_ruby("无法")} &nbsp;&nbsp; F {to_ruby("一切")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("这次公司招聘的")} <span class="blank"></span> {to_ruby("是什么？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("至少有五年的工作经验，并且有较强的个人工作能力。")}</div>
        <div class="fill-item">(8) A：{to_ruby("老师，这个问题可以讲得再")} <span class="blank"></span> {to_ruby("一点儿吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，我再给你讲一遍。")}</div>
        <div class="fill-item">(9) A：{to_ruby("很久没有见到你了，你最近过得怎么样？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("还不错，")} <span class="blank"></span> {to_ruby("都很顺利。")}</div>
        <div class="fill-item">(10) A：{to_ruby("我以为他会同意，没想到结果正好")} <span class="blank"></span>。<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，看来他还是不太愿意参加。")}</div>
        <div class="fill-item">(11) A：{to_ruby("你什么时候有时间？我想")} <span class="blank"></span> {to_ruby("你喝杯咖啡。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好啊，我也正想跟你聊聊呢。明天中午怎么样？")}</div>
        <div class="fill-item">(12) A：{to_ruby("经理，我明天有事，")} <span class="blank"></span> {to_ruby("参加会议，想跟您请假。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，那你提前把工作安排好吧。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 4px;">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 4px 10px; font-size: 11.2px; line-height: 1.45;">
          A {to_ruby("虽然有点儿失望")} &nbsp;&nbsp; B {to_ruby("天气忽然变阴了")} &nbsp;&nbsp; C {to_ruby("他只好取消了爬山的计划")} &nbsp;&nbsp; D {to_ruby("需要学会接受新的情况")}
        </div>
        <div style="font-size: 11.3px; line-height: 1.78; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 5px 9px;">
          {to_ruby("小李周末本来计划和朋友去爬山，还提前准备好了水和食物。可是周六早晨，")} <span class="blank"></span>{to_ruby("，看起来可能会下雨。为了安全，")} <span class="blank"></span>{to_ruby("。")} <span class="blank"></span>{to_ruby("，但小李重新做了计划，用原来爬山的时间完成了一些学习任务。周末结束后，他觉得这样安排也不错。这次经历让他明白，遇到变化时，")} <span class="blank"></span>{to_ruby("，只要灵活调整计划，就能把事情安排好，让自己过得轻松、愉快。")}
        </div>
      </div>

      <div class="page-footer">071</div>
    </div>
    """

def page_072_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第16课 计划赶不上变化")}</div>
        <div class="hb-pinyin">Dì-16 Kè Jìhuà Gǎnbushàng Biànhuà</div>
      </div>

      <div class="ex-block">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 4px 0;">
          <img src="{p86_photos_p}" style="width: 94%; max-height: 120px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="padding-left: 10px; line-height: 1.9; font-size: 12px; margin-bottom: 6px;">
          <div>(1) {to_ruby("逛：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(2) {to_ruby("有趣：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(3) {to_ruby("错误：")} <span class="blank" style="min-width: 360px;"></span></div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 11.6px; line-height: 1.62; color: #374151; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("小组辩论 Group Debate")}</div>
        <div style="margin-bottom: 5px; padding-left: 8px;">
          {to_ruby("全班分成两组，以“做计划是好是坏”为主题进行辩论。各组先准备自己的观点和理由，然后进行辩论。")}
          <span style="color: #718096; font-size: 10.5px;">Divide the class into two groups to debate "To Plan or Not to Plan".</span><br>
          <strong>{to_ruby("正方（Pro side）：")}</strong>{to_ruby("做计划更好。")} &nbsp;&nbsp;&nbsp;
          <strong>{to_ruby("反方（Con side）：")}</strong>{to_ruby("随意些更好。")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("写作 Writing")}</div>
        <div style="padding-left: 8px;">
          {to_ruby("你的一个朋友最近总是完不成任务。请你根据上面辩论的内容，给他/她写一份建议，不少于140字。")}
          <span style="color: #718096; font-size: 10.5px;">One of your friends has been struggling to finish their tasks lately. Write some advice in at least 140 characters.</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语的彩蛋</span>
        <span>{to_ruby("小语的彩蛋 Xiaoyu's Bonus Content 16-1")}</span>
      </div>

      <div style="text-align: center; margin-top: 4px;">
        <img src="{p86_bonus_p}" style="width: 72%; max-height: 165px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        <div style="font-size: 11.8px; font-weight: bold; color: #1b5e20; margin-top: 4px;">
          {to_ruby("中国职场新哲学——你有“松弛感”吗？")}
        </div>
        <div style="font-size: 10.6px; color: #718096;">
          China's New Workplace Philosophy: Do You Have a "Sense of Ease"?
        </div>
      </div>

      <div class="page-footer">072</div>
    </div>
    """

def page_073_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第16课</span> • <span>计划赶不上变化</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.2px; line-height: 1.75; color: #2d3748; margin-bottom: 10px;">
        <p style="margin: 0 0 6px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于计划与变化的话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11px; line-height: 1.45;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of plans and changes? Please reflect on these questions and complete the table below:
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
              {to_ruby("能使用本课“本来、推迟、取消、时间表、不得不、不便”等词语，谈论计划与变化的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “本来”, “推迟”, “取消”, “时间表”, “不得不”, and “不便”, to discuss the topic of plans and changes.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“主语+把+宾语+动词+了”“……，并且……”“说不定”“却”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “Subject+把+Object+Verb+了”, “……，并且……”, “说不定”, and “却”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能交流计划安排等内容。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to discuss and share schedules and plans.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能表达对变化的看法和应对方式。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to express your opinions on changes and discuss how to cope with them.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">073</div>
    </div>
    """

def build_lesson_16():
    pages_html = [
        page_062_html(),
        page_063_html(),
        page_064_html(),
        page_065_html(),
        page_066_html(),
        page_067_html(),
        page_068_html(),
        page_069_html(),
        page_070_html(),
        page_071_html(),
        page_072_html(),
        page_073_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 16 (Pages 76 to 87)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_16_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_16_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 12 pages (Lesson 16)...")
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
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=150)
            pix.save(os.path.join(WORK_DIR, f"lesson16_page_{i+1:02d}.png"))
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_16()
