# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 17 (Pages 88 to 99 / Textbook 074 to 085)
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
    "运动让我更健康": [("运", "yùn"), ("动", "dòng"), ("让", "ràng"), ("我", "wǒ"), ("更", "gèng"), ("健", "jiàn"), ("康", "kāng")],
    "杨同乐": [("杨", "yáng"), ("同", "tóng"), ("乐", "lè")],
    "同乐": [("同", "tóng"), ("乐", "lè")],
    "王一雪": [("王", "wáng"), ("一", "yī"), ("雪", "xuě")],
    "一雪姐": [("一", "yī"), ("雪", "xuě"), ("姐", "jiě")],
    "得半": [("得", "děi"), ("半", "bàn")],
    "讲得很": [("讲", "jiǎng"), ("得", "de"), ("很", "hěn")],
    "打得很": [("打", "dǎ"), ("得", "de"), ("很", "hěn")],
    "写得对": [("写", "xiě"), ("得", "de"), ("对", "duì")],
    "做得还": [("做", "zuò"), ("得", "de"), ("还", "hái")],
    "觉得累": [("觉", "jué"), ("得", "de"), ("累", "lèi")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "取得": [("取", "qǔ"), ("得", "dé")],
    "体重": [("体", "tǐ"), ("重", "zhòng")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "作为": [("作", "zuò"), ("为", "wéi")],
    "认为": [("认", "rèn"), ("为", "wéi")],
    "为了": [("为", "wèi"), ("了", "le")],
    "为球队": [("为", "wèi"), ("球", "qiú"), ("队", "duì")],
    "因为": [("因", "yīn"), ("为", "wèi")],
    "为什么": [("为", "wèi"), ("什", "shén"), ("么", "me")],
    "随着": [("随", "suí"), ("着", "zhe")],
    "看着": [("看", "kàn"), ("着", "zhe")],
    "招呼": [("招", "zhāo"), ("呼", "hu")],
    "知道": [("知", "zhī"), ("道", "dào")],
    "朋友": [("朋", "péng"), ("友", "you")],
    "时候": [("时", "shí"), ("候", "hou")],
    "事情": [("事", "shì"), ("情", "qing")],
    "休息": [("休", "xiū"), ("息", "xi")],
    "地方": [("地", "dì"), ("方", "fang")],
    "好处": [("好", "hǎo"), ("处", "chù")],
    "乒乓球": [("乒", "pīng"), ("乓", "pāng"), ("球", "qiú")],
    "不断": [("不", "bú"), ("断", "duàn")],
    "不会": [("不", "bú"), ("会", "huì")],
    "不错": [("不", "bú"), ("错", "cuò")],
    "一定": [("一", "yí"), ("定", "dìng")],
    "一趟": [("一", "yí"), ("趟", "tàng")],
    "一家": [("一", "yì"), ("家", "jiā")],
    "一张": [("一", "yì"), ("张", "zhāng")],
    "一下": [("一", "yí"), ("下", "xià")],
    "一些": [("一", "yì"), ("些", "xiē")],
    "一起": [("一", "yì"), ("起", "qǐ")],
    "一般": [("一", "yì"), ("般", "bān")],
    "一个月": [("一", "yí"), ("个", "gè"), ("月", "yuè")],
    "一来一回": [("一", "yì"), ("来", "lái"), ("一", "yì"), ("回", "huí")],
    "一字一句": [("一", "yí"), ("字", "zì"), ("一", "yí"), ("句", "jù")],
    "一问一答": [("一", "yí"), ("问", "wèn"), ("一", "yì"), ("答", "dá")],
    "一会儿": [("一", "yí"), ("会", "huì"), ("儿", "r")],
    "看了看": [("看", "kàn"), ("了", "le"), ("看", "kàn")],
    "聊了聊": [("聊", "liáo"), ("了", "le"), ("聊", "liáo")],
    "聊天儿": [("聊", "liáo"), ("天", "tiān"), ("儿", "r")],
    "怎么": [("怎", "zěn"), ("么", "me")],
    "这么": [("这", "zhè"), ("么", "me")],
    "什么": [("什", "shén"), ("么", "me")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "人们": [("人", "rén"), ("们", "men")],
    "同学们": [("同", "tóng"), ("学", "xué"), ("们", "men")],
    "队员们": [("队", "duì"), ("员", "yuán"), ("们", "men")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "着": [("着", "zhe")],
    "还": [("还", "hái")],
    "都": [("都", "dōu")],
    "和": [("和", "hé")],
    "长": [("长", "cháng")],
    "好": [("好", "hǎo")],
    "火": [("火", "huǒ")],
    "帅": [("帅", "shuài")],
    "试": [("试", "shì")],
    "试试": [("试", "shì"), ("试", "shi")],
    "来得及": [("来", "lái"), ("得", "de"), ("及", "jí")],
    "锻炼": [("锻", "duàn"), ("炼", "liàn")],
    "健身房": [("健", "jiàn"), ("身", "shēn"), ("房", "fáng")],
    "仅仅": [("仅", "jǐn"), ("仅", "jǐn")],
    "教练": [("教", "jiào"), ("练", "liàn")],
    "跑步": [("跑", "pǎo"), ("步", "bù")],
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

# Asset paths for Lesson 17
p88_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p88_photos.png")).replace("\\", "/")
p89_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p89_photo.png")).replace("\\", "/")
p91_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p91_photo.png")).replace("\\", "/")
p93_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p93_photo.png")).replace("\\", "/")
p95_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p95_photo.png")).replace("\\", "/")
p97_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p97_photos.png")).replace("\\", "/")
p98_bonus_p = os.path.abspath(os.path.join(CROPS_DIR, "p98_bonus.png")).replace("\\", "/")

# Exact Vocab lists from native scans
v_p89 = [
    ("①", "路过", "lùguò", "v.", "pass by"),
    ("②", "趟", "tàng", "m.", "for a round trip"),
    ("③", "健身房", "jiànshēnfáng", "n.", "gym"),
    ("④", "健身", "jiànshēn", "v.", "keep fit"),
    ("⑤", "体重", "tǐzhòng", "n.", "(body) weight"),
    ("⑥", "会员", "huìyuán", "n.", "member"),
]

v_p91 = [
    ("⑦", "饼干", "bǐnggān", "n.", "biscuit"),
    ("⑧", "酸奶", "suānnǎi", "n.", "yogurt"),
    ("⑨", "果汁", "guǒzhī", "n.", "fruit juice"),
    ("⑩", "教练", "jiàoliàn", "n.", "coach"),
    ("⑪", "动作", "dòngzuò", "n.", "movement"),
    ("⑫", "科学", "kēxué", "adj./n.", "scientific; science"),
    ("⑬", "受伤", "shòushāng", "v.", "be injured"),
]

v_p93 = [
    ("⑭", "操场", "cāochǎng", "n.", "playground"),
    ("⑮", "其中", "qízhōng", "n.", "among them"),
    ("⑯", "之", "zhī", "part.", "used between an attribute and the word it modifies"),
    ("⑰", "火", "huǒ", "adj./n.", "popular; fire"),
    ("⑱", "好处", "hǎochù", "n.", "benefit"),
    ("⑲", "设备", "shèbèi", "n.", "equipment"),
    ("⑳", "全身", "quánshēn", "n.", "whole body"),
    ("㉑", "准确", "zhǔnquè", "adj.", "accurate"),
    ("㉒", "仅仅", "jǐnjǐn", "adv.", "only"),
    ("㉓", "表扬", "biǎoyáng", "v.", "praise"),
    ("㉔", "进步", "jìnbù", "v./adj.", "progress; progressive"),
    ("㉕", "鼓励", "gǔlì", "v.", "encourage"),
    ("㉖", "帅", "shuài", "adj.", "handsome"),
]

v_p95 = [
    ("㉗", "乒乓球", "pīngpāngqiú", "n.", "table tennis"),
    ("㉘", "队", "duì", "n.", "team"),
    ("㉙", "项", "xiàng", "m.", "item"),
    ("㉚", "赢得", "yíngdé", "v.", "win"),
    ("㉛", "叫作", "jiàozuò", "v.", "be called"),
    ("㉜", "梦", "mèng", "n./v.", "dream"),
    ("㉝", "不断", "búduàn", "adv./v.", "unceasingly; not stop"),
    ("㉞", "队员", "duìyuán", "n.", "team member"),
    ("㉟", "训练", "xùnliàn", "v.", "train"),
    ("㊱", "球队", "qiúduì", "n.", "(ball game) team"),
    ("㊲", "球迷", "qiúmí", "n.", "(ball game) fan"),
    ("㊳", "梦想", "mèngxiǎng", "n./v.", "dream; dream of"),
    ("㊴", "大赛", "dàsài", "n.", "important event"),
    ("㊵", "赢", "yíng", "v.", "win"),
    ("㊶", "连", "lián", "prep.", "even"),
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
  .vocab-table { width: 100%; border-collapse: collapse; font-size: 10.6px; line-height: 1.25; }
  .vocab-table td { padding: 1.8px 2px; vertical-align: top; }
  .v-num { width: 15px; color: #2e7d32; font-weight: bold; }
  .v-han { font-weight: bold; color: #1a202c; white-space: nowrap; }
  .v-py { color: #2e7d32; white-space: nowrap; padding-left: 3px !important; }
  .v-pos { color: #718096; font-style: italic; white-space: nowrap; }
  .v-eng { color: #4b5563; font-size: 10px; line-height: 1.22; }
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

  .survey-table { width: 100%; border-collapse: collapse; font-size: 11px; margin: 6px 0 10px 0; }
  .survey-table th { background: #2e7d32; color: white; border: 1px solid #1b5e20; padding: 5px 4px; text-align: center; }
  .survey-table td { border: 1px solid #cbd5e0; padding: 7px 6px; text-align: center; height: 26px; }

  .sum-table { width: 100%; border-collapse: collapse; font-size: 11.5px; margin-top: 8px; }
  .sum-table th { background: #e8f5e9; color: #1b5e20; border: 1px solid #c8e6c9; padding: 7px 6px; text-align: center; }
  .sum-table td { border: 1px solid #e0e0e0; padding: 7px 8px; vertical-align: middle; }
  .st-content { width: 55%; font-size: 11.4px; line-height: 1.48; }
  .st-opt { width: 15%; text-align: center; color: #4a5568; }
"""

def page_074_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第17课 运动让我更健康")}</div>
        <div class="hb-pinyin">Dì-17 Kè Yùndòng Ràng Wǒ Gèng Jiànkāng</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 17</div>
        <div class="lb-title-zh">{to_ruby("运动让我更健康")}</div>
        <div class="lb-title-en">Exercise makes me healthier</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流健身方式、锻炼习惯等内容。")}
          <span class="en">Be able to understand and discuss fitness routines, exercise habits, and other related topics.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达自己的健身经历和喜爱的运动。")}
          <span class="en">Be able to share your own fitness experiences and favorite sports orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解乒乓球在中国的发展和影响。")}
          <span class="en">Understand the development and impact of table tennis in China.</span>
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
          <img src="{p88_photos_p}" style="width: 92%; max-height: 195px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.2px; margin-top: 6px;">
          <span>A {to_ruby("酸奶")} (suānnǎi)</span>
          <span>B {to_ruby("饼干")} (bǐnggān)</span>
          <span>C {to_ruby("果汁")} (guǒzhī)</span>
          <span>D {to_ruby("教练")} (jiàoliàn)</span>
          <span>E {to_ruby("操场")} (cāochǎng)</span>
          <span>F {to_ruby("健身房")} (jiànshēnfáng)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.3px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你去过健身房吗？你喜欢去健身房锻炼身体吗？")}</div>
          <div>(2) {to_ruby("你喜欢看什么体育比赛？你有喜欢的运动员或球队吗？")}</div>
        </div>
      </div>

      <div class="page-footer">074</div>
    </div>
    """

def page_075_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第17课</span> • <span>运动让我更健康</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 5px; font-style: italic;">
        {to_ruby("在公司，王一雪准备下班，跟杨同乐打了个招呼。")}<br>
        <span style="font-size: 10.6px; color: #718096;">At the company, Wang Yixue was getting ready to leave for the day and went over to say goodbye to Yang Tongle.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 17-1</div>
        <div class="listen-q">
          (1) {to_ruby("杨同乐一会儿要做什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("加班")}</div>
            <div>B {to_ruby("去健身")}</div>
            <div>C {to_ruby("办会员卡")}</div>
            <div>D {to_ruby("开车送王一雪回家")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("关于那家健身房，下列哪项正确？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("是新开的")}</div>
            <div>B {to_ruby("非常便宜")}</div>
            <div>C {to_ruby("离单位比较远")}</div>
            <div>D {to_ruby("总有打折活动")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.4;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("下班了！同乐，我今天正好要路过你们家那边，用不用我开车送你？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("谢谢一雪姐，不过您走您的吧，我一会儿还要去一趟健身房。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("去健身房？你什么时候开始健身的？")}</div>
        </div>
        <div style="flex: 0.85; text-align: center;">
          <img src="{p89_photo_p}" style="width: 100%; max-height: 155px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-bottom: 6px;">
        <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("我上个星期发现单位旁边新开了一家健身房。我最近体重增加了不少，正好想运动一下，就进去看了看。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("感觉怎么样？")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("挺不错的。当时正好有打折活动，我就办了一张会员卡。")}</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 3px;">{to_ruby("生词 New Words 17-2")}</div>
        {fmt_vocab_table(v_p89, cols=2)}
      </div>

      <div class="page-footer">075</div>
    </div>
    """

def page_076_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第17课 运动让我更健康")}</div>
        <div class="hb-pinyin">Dì-17 Kè Yùndòng Ràng Wǒ Gèng Jiànkāng</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("杨同乐为什么想健身？")}<br>
          (2) {to_ruby("杨同乐为什么办了会员卡？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.98; font-size: 12.2px; background: #f8fafc; border-radius: 6px; padding: 8px 10px;">
          {to_ruby("下班时，王一雪问杨同乐……，因为她今天开车会……。不过，杨同乐不回家，他要先……。他上个星期发现……，就进去……。他最近……，正好想……。那家健身房……，当时……，他就……。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 12px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">1. {to_ruby("固定格式“你×你的吧”")} Fixed Pattern "你×你的吧"</div>
        <div class="cr-desc">
          {to_ruby("固定格式“你×你的吧”表示各做各的事情，不需要一起做某事，常用于礼貌地拒绝。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The fixed pattern "你×你的吧" indicates doing things separately rather than together. It is commonly used to politely decline an offer or invitation. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("您走您的吧，我一会儿还要去一趟健身房。")}<br>
          (2) {to_ruby("你忙你的吧，我自己就能完成。")}<br>
          (3) {to_ruby("你们玩你们的吧，我今天想在家休息。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 5px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.05;">
          <div>(1) A：{to_ruby("你几点回来？我等你一起吃饭吧。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B： <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(2) A：{to_ruby("我有点儿累了，不想继续看这个电影了。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("好，")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(3) A：{to_ruby("你")} <span class="blank" style="min-width: 160px;"></span>，{to_ruby("我去接个电话。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("好，我写完告诉你。")}</div>
        </div>
      </div>

      <div class="page-footer">076</div>
    </div>
    """

def page_077_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第17课</span> • <span>运动让我更健康</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 5px; font-style: italic;">
        {to_ruby("在公司，王一雪和杨同乐下班后在聊天儿。")}<br>
        <span style="font-size: 10.6px; color: #718096;">At the company, Wang Yixue and Yang Tongle were chatting after work.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 17-3</div>
        <div class="listen-q">
          (1) {to_ruby("杨同乐为什么不去家附近的健身房？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("太贵了")}</div>
            <div>B {to_ruby("没有教练")}</div>
            <div>C {to_ruby("环境不好")}</div>
            <div>D {to_ruby("要花不少时间")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("公司附近那家健身房的教练怎么样？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("很专业")}</div>
            <div>B {to_ruby("力气大")}</div>
            <div>C {to_ruby("讲得不清楚")}</div>
            <div>D {to_ruby("动作不标准")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("同乐，你晚上不吃饭就去健身，不会饿吗？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("我带了饼干、酸奶和果汁，一会儿吃完了再去。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("那你为什么不在家附近找健身房？吃完晚饭，休息一下再去，不是更好吗？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("离我家最近的健身房也要坐两站公交车，一来一回得半个小时，太浪费时间了。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("确实。那这家健身房的教练怎么样？")}</div>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 5px;">
            <img src="{p91_photo_p}" style="width: 100%; max-height: 112px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.6px; margin-bottom: 3px;">{to_ruby("生词 New Words 17-4")}</div>
          {fmt_vocab_table(v_p91)}
        </div>
      </div>

      <div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("教练很热情，也非常专业，动作讲得很清楚。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("听你这么一说，我也想试试了。我现在都是在家看着视频练，动作不一定标准。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("好啊，那您也来吧。锻炼要科学，否则容易受伤。")}</div>
      </div>

      <div class="page-footer">077</div>
    </div>
    """

def page_078_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第17课 运动让我更健康")}</div>
        <div class="hb-pinyin">Dì-17 Kè Yùndòng Ràng Wǒ Gèng Jiànkāng</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.72; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("杨同乐去健身房前要做什么？")}<br>
          (2) {to_ruby("王一雪为什么也想去健身房锻炼？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">2. {to_ruby("固定短语“一A一B”")} Set Phrase "一A一B"</div>
        <div class="cr-desc">
          {to_ruby("固定短语“一A一B”表示对称或两个方面的情况，A和B为单字词。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The set phrase "一A一B" describes parallel elements or two different aspects of a situation. A and B are single-character words. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("一来一回得半个小时，太浪费时间了。")}<br>
          (2) {to_ruby("她说话的声音不大，但是一字一句说得很清楚。")}<br>
          (3) {to_ruby("记者（jìzhě, journalist）和运动员一问一答，谈到了很多比赛中的事情。")}
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.9;">
          <div>(1) A：{to_ruby("你怎么没去医院看病？")} &nbsp;&nbsp; B：{to_ruby("只是点儿小问题，而且")} <span class="blank" style="min-width: 120px;"></span>，{to_ruby("所以就没去。")}</div>
          <div>(2) A：{to_ruby("这两个房间怎么安排？")} &nbsp;&nbsp; B： <span class="blank" style="min-width: 120px;"></span>，{to_ruby("你们两个人住大的，我自己住小的。")}</div>
          <div>(3) A：{to_ruby("您看这条裤子，怎么左腿和右腿")} <span class="blank" style="min-width: 110px;"></span>？ &nbsp; B：{to_ruby("实在抱歉，我现在就给您换一条。")}</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("杨同乐的健身情况 Yang Tongle's Fitness Experience")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 17-5</div>
        <div class="listen-q">
          (1) {to_ruby("杨同乐喜欢用什么方式锻炼？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("打球")}</div>
            <div>B {to_ruby("游泳")}</div>
            <div>C {to_ruby("去操场跑步")}</div>
            <div>D {to_ruby("去健身房健身")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("关于杨同乐，下列哪项正确？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("身体更健康了")}</div>
            <div>B {to_ruby("觉得课程简单")}</div>
            <div>C {to_ruby("不喜欢他的教练")}</div>
            <div>D {to_ruby("不想坚持健身了")}</div>
          </div>
        </div>
      </div>

      <div class="page-footer">078</div>
    </div>
    """

def page_079_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第17课</span> • <span>运动让我更健康</span>
      </div>

      <div style="margin-bottom: 6px;">
        <p class="prose-text">
          {to_ruby("有人爱在操场跑步，有人喜欢通过打球锻炼身体，还有一部分人愿意去健身房健身，杨同乐就是其中之一。")}
        </p>
        <p class="prose-text">
          {to_ruby("杨同乐认为健身房火起来是因为它有很多好处——环境好、设备全，可以锻炼全身。另外，健身房里一般还有专业教练，能帮助大家把动作做准确，练习的效果也更好。")}
        </p>
      </div>

      <div class="text-container" style="margin-bottom: 6px;">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("仅仅经过一个月左右的锻炼，杨同乐就感觉自己的身体比以前更健康了。教练也表扬他取得了很大的进步，并鼓励他坚持下去，还说随着身体越来越好，人看起来也会更帅。")}
          </p>
        </div>
        <div style="flex: 0.85; text-align: center;">
          <img src="{p93_photo_p}" style="width: 100%; max-height: 115px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 3px;">{to_ruby("生词 New Words 17-6")}</div>
        {fmt_vocab_table(v_p93, cols=1)}
      </div>

      <div style="font-size: 12px; line-height: 1.68;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("健身房为什么会火起来？")}<br>
          (2) {to_ruby("教练为什么表扬杨同乐？")}
        </div>
      </div>

      <div class="page-footer">079</div>
    </div>
    """

def page_080_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第17课 运动让我更健康")}</div>
        <div class="hb-pinyin">Dì-17 Kè Yùndòng Ràng Wǒ Gèng Jiànkāng</div>
      </div>

      <div style="font-size: 12px; line-height: 1.72; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.88; font-size: 11.8px; background: #f8fafc; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("有人爱……，有人喜欢……，还有一部分人……，杨同乐就是……。杨同乐认为健身房……是因为……。环境……、设备……，可以……。另外，健身房里一般还……，能帮助大家……，……也更好。仅仅经过……，杨同乐就感觉自己的身体……。教练也表扬他……，并鼓励……，还说随着……，人看起来也会……。")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">3. {to_ruby("兼语句“主语+表扬/批评+宾语1+动词+宾语2”")} Pivotal Sentence "Subject+表扬/批评+Object 1+Verb+Object 2"</div>
        <div class="cr-desc">
          {to_ruby("兼语句“主语+表扬/批评+宾语1+动词+宾语2”表示对某人所做的事情进行评价。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The pivotal sentence "Subject+表扬/批评+Object 1+Verb+Object 2" is used to evaluate what someone has done. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("教练也表扬他取得了很大的进步。")}<br>
          (2) {to_ruby("老师表扬白家月坚持每天学习中文。")}<br>
          (3) {to_ruby("经理批评他没有按时完成工作。")}
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.88;">
          <div>(1) {to_ruby("经理表扬他")} <span class="blank" style="min-width: 180px;"></span>。（{to_ruby("细心")}）</div>
          <div>(2) {to_ruby("今天老师表扬我")} <span class="blank" style="min-width: 180px;"></span>。（{to_ruby("成绩")}）</div>
          <div>(3) {to_ruby("妈妈总是批评我")} <span class="blank" style="min-width: 180px;"></span>。（{to_ruby("房间")}）</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("中国的“国球” China's “National Ball”")}</span>
      </div>

      <div class="listen-box" style="margin-bottom: 4px;">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 17-7</div>
        <div class="listen-q">
          (1) {to_ruby("中国乒乓球队为什么被叫作“梦之队”？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("队员很多")}</div>
            <div>B {to_ruby("队员很年轻")}</div>
            <div>C {to_ruby("经常赢得比赛")}</div>
            <div>D {to_ruby("训练时间很长")}</div>
          </div>
        </div>
      </div>

      <div class="page-footer">080</div>
    </div>
    """

def page_081_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第17课</span> • <span>运动让我更健康</span>
      </div>

      <div class="listen-box" style="margin-bottom: 6px;">
        <div class="listen-q">
          (2) {to_ruby("关于乒乓球在中国的情况，下列哪项正确？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("老人最喜欢打乒乓球")}</div>
            <div>B {to_ruby("只有运动员打乒乓球")}</div>
            <div>C {to_ruby("年轻人不喜欢打乒乓球")}</div>
            <div>D {to_ruby("乒乓球是最常见的运动之一")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("中国乒乓球队非常有名，常在各项比赛中赢得第一名，被叫作“梦之队”。为了不断提高自己的水平，队员们每天都要进行严格的训练。正因为这样，球队才能在比赛中取得更好的成绩，获得更多球迷的喜爱。许多年轻的乒乓球运动员都有一个梦想，那就是进入国家队，参加世界大赛，为球队赢下比赛。")}
          </p>
        </div>
        <div style="flex: 0.82; text-align: center;">
          <img src="{p95_photo_p}" style="width: 100%; max-height: 135px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-bottom: 6px;">
        <p class="prose-text">
          {to_ruby("在中国，除了专业运动员，喜欢打乒乓球的普通人也特别多。连一些年龄比较大的老人都坚持打球，年轻人更是把它作为一种日常锻炼的方式。可以说，乒乓球是中国人生活中最常见的运动之一。")}
        </p>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 2px;">{to_ruby("生词 New Words 17-8")}</div>
        {fmt_vocab_table(v_p95, cols=2)}
      </div>

      <div class="page-footer">081</div>
    </div>
    """

def page_082_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第17课 运动让我更健康")}</div>
        <div class="hb-pinyin">Dì-17 Kè Yùndòng Ràng Wǒ Gèng Jiànkāng</div>
      </div>

      <div style="font-size: 12px; line-height: 1.7; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("乒乓球队为什么每天都要进行严格的训练？")}<br>
          (2) {to_ruby("许多年轻的乒乓球运动员有什么梦想？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">4. {to_ruby("递进复句“连……也/都……，……更……”")} Progressive Complex Sentence "连……也/都……，……更……"</div>
        <div class="cr-desc">
          {to_ruby("递进复句“连……也/都……，……更……”表示通过强调一个极端的例子来说明一种情况。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The progressive complex sentence "连……也/都……，……更……" illustrates a situation by emphasizing an extreme example. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("连一些年龄比较大的老人都坚持打球，年轻人更是把它作为一种日常锻炼的方式。")}<br>
          (2) {to_ruby("我有时候连老师说的话也听不懂，听广播就更难了。")}<br>
          (3) {to_ruby("今天早上他连脸都没来得及洗，更没有时间准备早饭了。")}
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.9;">
          <div>(1) {to_ruby("受伤以后，他连走路都困难，")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(2) {to_ruby("他连这么难的事情都能解决，")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(3) {to_ruby("他")} <span class="blank" style="min-width: 150px;"></span>，{to_ruby("硕士研究生课程就更难了。")}</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("趟")} &nbsp;&nbsp; B {to_ruby("科学")} &nbsp;&nbsp; C {to_ruby("路过")} &nbsp;&nbsp; D {to_ruby("会员")} &nbsp;&nbsp; E {to_ruby("酸奶")} &nbsp;&nbsp; F {to_ruby("健身")}
        </div>
        <div class="fill-item">(1) {to_ruby("随着")} <span class="blank"></span> {to_ruby("的发展，人们的生活方式发生了很大的变化。")}</div>
        <div class="fill-item">(2) {to_ruby("昨天我在回家的路上")} <span class="blank"></span> {to_ruby("了一家新开的咖啡店。")}</div>
        <div class="fill-item">(3) {to_ruby("我吃完晚饭后都会去")} <span class="blank"></span>{to_ruby("，已经坚持两年多了。")}</div>
        <div class="fill-item">(4) {to_ruby("她早上一般都会喝杯")} <span class="blank"></span>{to_ruby("，觉得这样对身体有好处。")}</div>
        <div class="fill-item">(5) {to_ruby("明天我要去一")} <span class="blank"></span> {to_ruby("上海，咱们下周再约时间见面吧。")}</div>
        <div class="fill-item">(6) {to_ruby("楼下新开了一家超市，正在做活动，办")} <span class="blank"></span> {to_ruby("还送小礼物。")}</div>
      </div>

      <div class="page-footer">082</div>
    </div>
    """

def page_083_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第17课</span> • <span>运动让我更健康</span>
      </div>

      <div class="ex-block">
        <div class="word-bank">
          A {to_ruby("队")} &nbsp;&nbsp; B {to_ruby("赢")} &nbsp;&nbsp; C {to_ruby("准确")} &nbsp;&nbsp; D {to_ruby("梦想")} &nbsp;&nbsp; E {to_ruby("其中")} &nbsp;&nbsp; F {to_ruby("不断")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("昨天的比赛结果怎么样？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("三比二，我们球队最后")} <span class="blank"></span> {to_ruby("了。")}</div>
        <div class="fill-item">(8) A：{to_ruby("你儿子以后想做什么工作？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("他的")} <span class="blank"></span> {to_ruby("是当一名医生。")}</div>
        <div class="fill-item">(9) A：{to_ruby("您看我这个句子写得对吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("不太")} <span class="blank"></span>{to_ruby("，你再检查一下吧。")}</div>
        <div class="fill-item">(10) A：{to_ruby("你最近工作怎么样？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("公司给我们的任务")} <span class="blank"></span> {to_ruby("增加，我们越来越忙了。")}</div>
        <div class="fill-item">(11) A：{to_ruby("他们班参加羽毛球比赛的人多吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("挺多的，")} <span class="blank"></span> {to_ruby("还有几个水平很高的。")}</div>
        <div class="fill-item">(12) A：{to_ruby("听说你进入了学校的乒乓球")} <span class="blank"></span>？<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没错，我很喜欢打乒乓球，而且打得很好。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 6px;">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 4px 12px; font-size: 11.4px; line-height: 1.5;">
          A {to_ruby("只要方法科学")} &nbsp;&nbsp; B {to_ruby("体重也一直增加")} &nbsp;&nbsp; C {to_ruby("他决定去健身房锻炼")} &nbsp;&nbsp; D {to_ruby("虽然他刚开始做得还不太标准")}
        </div>
        <div style="font-size: 11.6px; line-height: 1.8; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("小张以前不太爱运动，下班以后常常在家看电视或玩手机，很少锻炼身体。时间长了，他感觉自己的身体越来越差，")} <span class="blank"></span>{to_ruby("，工作的时候还容易觉得累。后来在朋友的建议下，")} <span class="blank"></span>{to_ruby("。教练先教了他一些最简单的动作。")} <span class="blank"></span>{to_ruby("，但他慢慢练、慢慢改，最后还是坚持了下来。现在，小张已经养成了运动的习惯。他觉得，")} <span class="blank"></span>{to_ruby("，并且坚持锻炼，就一定能取得不错的效果。")}
        </div>
      </div>

      <div class="ex-block" style="margin-top: 6px;">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 4px 0;">
          <img src="{p97_photos_p}" style="width: 92%; max-height: 115px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="font-size: 12px; padding-left: 8px;">(1) {to_ruby("赢得：")} <span class="blank" style="min-width: 360px;"></span></div>
      </div>

      <div class="page-footer">083</div>
    </div>
    """

def page_084_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第17课 运动让我更健康")}</div>
        <div class="hb-pinyin">Dì-17 Kè Yùndòng Ràng Wǒ Gèng Jiànkāng</div>
      </div>

      <div style="padding-left: 8px; font-size: 12.2px; line-height: 1.95; margin-bottom: 8px;">
        <div>(2) {to_ruby("受伤：")} <span class="blank" style="min-width: 360px;"></span></div>
        <div>(3) {to_ruby("球迷：")} <span class="blank" style="min-width: 360px;"></span></div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 11.6px; line-height: 1.6; color: #374151; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("调查 Survey")}</div>
        <div>
          {to_ruby("请在班级中做一个调查，了解同学们的运动情况，包括是否有锻炼的习惯、锻炼的方式、选择这种方式的原因、每周锻炼的次数以及每次多长时间等等。")}
          <span style="color: #718096; font-size: 10.4px;">Please survey your classmates to learn about their exercise habits.</span>
        </div>
        <table class="survey-table">
          <thead>
            <tr>
              <th style="width: 6%;"></th>
              <th style="width: 15%;">{to_ruby("姓名")}</th>
              <th style="width: 22%;">{to_ruby("是否有锻炼的习惯")}</th>
              <th style="width: 19%;">{to_ruby("锻炼方式")}</th>
              <th style="width: 16%;">{to_ruby("原因")}</th>
              <th style="width: 22%;">{to_ruby("每周锻炼的次数和时长")}</th>
            </tr>
          </thead>
          <tbody>
            <tr><td>1</td><td></td><td></td><td></td><td></td><td></td></tr>
            <tr><td>2</td><td></td><td></td><td></td><td></td><td></td></tr>
            <tr><td>3</td><td></td><td></td><td></td><td></td><td></td></tr>
            <tr><td>4</td><td></td><td></td><td></td><td></td><td></td></tr>
          </tbody>
        </table>

        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("写作 Writing")}</div>
        <div>
          {to_ruby("学校运动会就要到了，老师希望了解同学们的运动情况。请你根据上面调查的内容，写一份调查报告，不少于140字。")}
          <span style="color: #718096; font-size: 10.4px;">The school sports meet is approaching. Based on your survey findings above, write a report of at least 140 characters.</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语的彩蛋</span>
        <span>{to_ruby("小语的彩蛋 Xiaoyu's Bonus Content 17-1")}</span>
      </div>

      <div style="text-align: center; margin-top: 4px;">
        <img src="{p98_bonus_p}" style="width: 68%; max-height: 155px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        <div style="font-size: 11.6px; font-weight: bold; color: #1b5e20; margin-top: 3px;">
          {to_ruby("从公园到手机：中国人的健身日常")}
        </div>
        <div style="font-size: 10.4px; color: #718096;">
          From Parks to Apps: Everyday Fitness in China
        </div>
      </div>

      <div class="page-footer">084</div>
    </div>
    """

def page_085_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第17课</span> • <span>运动让我更健康</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.2px; line-height: 1.75; color: #2d3748; margin-bottom: 10px;">
        <p style="margin: 0 0 6px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于健身和运动的话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11px; line-height: 1.45;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of fitness and sports? Please reflect on these questions and complete the table below:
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
              {to_ruby("能使用本课“健身房、体重、会员、教练、动作、受伤”等词语，谈论健身和运动的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “健身房”, “体重”, “会员”, “教练”, “动作”, and “受伤”, to discuss the topic of fitness and sports.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“你×你的吧”“一A一B”“主语+表扬/批评+宾语1+动词+宾语2”“连……也/都……，……更……”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “你×你的吧”, “一A一B”, “Subject+表扬/批评+Object 1+Verb+Object 2”, and “连……也/都……，……更……”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能交流健身方式和锻炼习惯等内容。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to discuss and share fitness routines and exercise habits.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能表达自己的健身经历和喜欢的运动。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to share your fitness experiences and favorite sports.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">085</div>
    </div>
    """

def build_lesson_17():
    pages_html = [
        page_074_html(),
        page_075_html(),
        page_076_html(),
        page_077_html(),
        page_078_html(),
        page_079_html(),
        page_080_html(),
        page_081_html(),
        page_082_html(),
        page_083_html(),
        page_084_html(),
        page_085_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 17 (Pages 88 to 99)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_17_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_17_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 12 pages (Lesson 17)...")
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
            pix.save(os.path.join(WORK_DIR, f"lesson17_page_{i+1:02d}.png"))
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_17()
