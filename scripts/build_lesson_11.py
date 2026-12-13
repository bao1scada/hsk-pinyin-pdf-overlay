# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 11 (Pages 15 to 26 / Textbook 001 to 012)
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
    "活到老学到老": [("活", "huó"), ("到", "dào"), ("老", "lǎo"), ("学", "xué"), ("到", "dào"), ("老", "lǎo")],
    "散步": [("散", "sàn"), ("步", "bù")],
    "即使": [("即", "jí"), ("使", "shǐ")],
    "继续": [("继", "jì"), ("续", "xù")],
    "网友": [("网", "wǎng"), ("友", "yǒu")],
    "太极拳": [("太", "tài"), ("极", "jí"), ("拳", "quán")],
    "数字": [("数", "shù"), ("字", "zì")],
    "点名": [("点", "diǎn"), ("名", "míng")],
    "教授": [("教", "jiào"), ("授", "shòu")],
    "自学": [("自", "zì"), ("学", "xué")],
    "口语": [("口", "kǒu"), ("语", "yǔ")],
    "科技": [("科", "kē"), ("技", "jì")],
    "获取": [("获", "huò"), ("取", "qǔ")],
    "打招呼": [("打", "dǎ"), ("招", "zhāo"), ("呼", "hu")],
    "家长": [("家", "jiā"), ("长", "zhǎng")],
    "成功": [("成", "chéng"), ("功", "gōng")],
    "做法": [("做", "zuò"), ("法", "fǎ")],
    "一生": [("一", "yì"), ("生", "shēng")],
    "快速": [("快", "kuài"), ("速", "sù")],
    "优秀": [("优", "yōu"), ("秀", "xiù")],
    "律师": [("律", "lǜ"), ("师", "shī")],
    "准时": [("准", "zhǔn"), ("时", "shí")],
    "网页": [("网", "wǎng"), ("页", "yè")],
    "弹钢琴": [("弹", "tán"), ("钢", "gāng"), ("琴", "qín")],
    "弹": [("弹", "tán")],
    "重新": [("重", "chóng"), ("新", "xīn")],
    "孔子": [("孔", "kǒng"), ("子", "zǐ")],
    "学而不厌": [("学", "xué"), ("而", "ér"), ("不", "bù"), ("厌", "yàn")],
    "一回": [("一", "yì"), ("回", "huí")],
    "缺水": [("缺", "quē"), ("水", "shuǐ")],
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
p15_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p15_photos.png")).replace("\\", "/")
p16_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p16_photo.png")).replace("\\", "/")
p18_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p18_photo.png")).replace("\\", "/")
p20_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p20_photo.png")).replace("\\", "/")
p22_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p22_photo.png")).replace("\\", "/")
p25_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p25_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p16 = [
    ("①", "老年", "lǎonián", "n.", "old age"),
    ("②", "散步", "sànbù", "v.", "take a walk"),
    ("③", "丰富", "fēngfù", "adj.", "plentiful; rich"),
    ("④", "羡慕", "xiànmù", "v.", "admire"),
    ("⑤", "即使", "jíshǐ", "conj.", "even"),
    ("⑥", "活", "huó", "v./adj./n.", "live; lively; work"),
    ("⑦", "继续", "jìxù", "v.", "continue"),
    ("⑧", "网友", "wǎngyǒu", "n.", "Internet friend"),
    ("⑨", "无聊", "wúliáo", "adj.", "boring; bored"),
]

v_p19 = [
    ("⑩", "数字", "shùzì", "adj./n.", "digital; numeral"),
    ("⑪", "点名", "diǎnmíng", "v.", "call the roll"),
    ("⑫", "教授", "jiàoshòu", "n.", "professor"),
    ("⑬", "线上", "xiànshàng", "n.", "online"),
    ("⑭", "线下", "xiànxià", "n.", "offline"),
    ("⑮", "视频", "shìpín", "n.", "video"),
    ("⑯", "记录", "jìlù", "n.", "record"),
    ("⑰", "资料", "zīliào", "n.", "material"),
    ("⑱", "自学", "zìxué", "v.", "study on one's own"),
    ("⑲", "口语", "kǒuyǔ", "n.", "spoken language"),
    ("⑳", "科技", "kējì", "n.", "science and technology"),
    ("㉑", "获取", "huòqǔ", "v.", "obtain"),
]

v_p21 = [
    ("㉒", "礼貌", "lǐmào", "n./adj.", "courtesy; polite"),
    ("㉓", "打招呼", "dǎ zhāohu", "v.", "greet"),
    ("㉔", "家长", "jiāzhǎng", "n.", "parent of a child"),
    ("㉕", "成功", "chénggōng", "adj./v.", "be successful; succeed"),
    ("㉖", "分数", "fēnshù", "n.", "mark"),
    ("㉗", "目的", "mùdì", "n.", "purpose"),
    ("㉘", "养成", "yǎngchéng", "v.", "cultivate"),
    ("㉙", "留", "liú", "v.", "reserve; stay"),
    ("㉚", "做法", "zuòfǎ", "n.", "way of doing/making"),
    ("㉛", "棒", "bàng", "adj.", "excellent"),
]

v_p23 = [
    ("㉜", "一生", "yìshēng", "n.", "all one's life"),
    ("㉝", "快速", "kuàisù", "adj.", "rapid; fast"),
    ("㉞", "优秀", "yòuxiù", "adj.", "excellent"),
    ("㉟", "律师", "lǜshī", "n.", "lawyer"),
    ("㊱", "仍", "réng", "adv.", "still"),
    ("㊲", "准时", "zhǔnshí", "adj.", "punctual"),
    ("㊳", "网页", "wǎngyè", "n.", "webpage"),
    ("㊴", "弹", "tán", "v.", "play (instrument)"),
    ("㊵", "钢琴", "gāngqín", "n.", "piano"),
    ("㊶", "重新", "chóngxīn", "adv.", "again"),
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

  .prop-box {
    border-top: 1px dashed #c8e6c9;
    padding-top: 6px;
    margin-top: 6px;
  }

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

def build_lesson_11():
    pages = []

    # =========================================================================
    # PAGE 1 / Textbook 001 (PDF 15)
    # =========================================================================
    p1_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第11课 活到老学到老</span>
        <span class="hb-pinyin">Dì 11 Kè  Huó dào lǎo xué dào lǎo</span>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 11</div>
        <div class="lb-title-zh">{to_ruby("活到老学到老")}</div>
        <div class="lb-title-en">One is never too old to learn</div>
      </div>

      <div class="sec-title">{to_ruby("目标")} <span class="sec-title-en">Objectives</span></div>
      <div class="obj-box">
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够听懂并交流终身教育、线上教学、网络学习等话题。")}</div>
          <div class="obj-en">Be able to understand and discuss topics such as lifelong learning, online teaching, and e-learning.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("能够口头或书面表达终身教育、网络学习的意义。")}</div>
          <div class="obj-en">Be able to express the significance of lifelong learning and e-learning orally or in writing.</div>
        </div>
        <div class="obj-item">
          <div class="obj-zh">● {to_ruby("了解中国人的教育观。")}</div>
          <div class="obj-en">Understand Chinese views on education.</div>
        </div>
      </div>

      <div class="sec-title">{to_ruby("热身")} <span class="sec-title-en">Warm-Up</span></div>
      <div class="instruction-row">
        <span>{to_ruby("给下面的词语选择对应的图片。")}</span>
        <span class="instruction-en">Match the words with the pictures.</span>
      </div>

      <div class="opt-grid">
        {fmt_options([
          ("A", "分数"),
          ("B", "资料"),
          ("C", "自学"),
          ("D", "钢琴"),
          ("E", "网页"),
          ("F", "家长")
        ])}
      </div>

      <div style="text-align: center; margin: 10px 0;">
        <img src="file:///{p15_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.12);" />
      </div>

      <div class="instruction-row">
        <span>{to_ruby("两人一组，根据实际情况互相问答。")}</span>
        <span class="instruction-en">Work in pairs and ask each other questions based on real-life situations.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("你上过线上课吗？你觉得怎么样？")}</div>
      <div class="qa-item">（2）{to_ruby("在你的国家，老年人都怎么生活？")}</div>

      <div class="page-footer">001</div>
    </div>
    """
    pages.append(p1_html)

    # =========================================================================
    # PAGE 2 / Textbook 002 (PDF 16)
    # =========================================================================
    p2_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4下 &nbsp; New HSK Course 4B</span>
      </div>

      <div class="sec-title">{to_ruby("课文1")} <span class="sec-title-en">Text 1</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("李文和白家月在公园里散步聊天儿。")} <span style="font-size: 11px; color: #718096;">In the park, Li Wen and Bai Jiayue were walking and chatting.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 11-1</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("白家月觉得公园里老年人的生活怎么样？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("很开心")}</span>
          <span>B {to_ruby("很丰富")}</span>
          <span>C {to_ruby("很辛苦")}</span>
          <span>D {to_ruby("很无聊")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("李文的爷爷每周去老年班做什么？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("学电脑")}</span>
          <span>B {to_ruby("学唱歌")}</span>
          <span>C {to_ruby("学写字")}</span>
          <span>D {to_ruby("学太极拳")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("这里的老年人真不少。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("嗯，住在附近的老年人都会来这儿，有的散步，有的唱歌、跳舞，还有的打太极拳。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("他们的生活真丰富，让人羡慕。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("是的。有些人即使年龄大了，也坚持去老年班学习。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("真是活到老学到老啊。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("对，我爷爷就每周都去老年班学电脑。他总说，老年人也要继续学习，“你看，我都七八十岁了，还上网和网友们聊天儿呢，生活一点儿都不无聊。”")}</div>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p16_photo_p}" style="height: 120px; object-fit: cover;" />
          <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px;">
            生词 New Words 🎧 11-2
          </div>
          {fmt_vocab_table(v_p16)}
          <div class="prop-box">
            <div style="font-size: 11px; font-weight: bold; color: #2e7d32; margin-bottom: 2px;">专有名词 Proper Noun</div>
            <div style="font-size: 12px;">① <b>太极拳</b> Tàijíquán <i>Tai Chi</i></div>
          </div>
        </div>
      </div>

      <div class="page-footer">002</div>
    </div>
    """
    pages.append(p2_html)

    # =========================================================================
    # PAGE 3 / Textbook 003 (PDF 17)
    # =========================================================================
    p3_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第11课 活到老学到老</span>
        <span class="hb-pinyin">Lesson 11 One is never too old to learn</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("在公园里，老年人都会做些什么活动？")}</div>
      <div class="qa-item">（2）{to_ruby("李文的爷爷为什么去老年班学习？")}</div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="margin-bottom: 12px;">
        {to_ruby("李文和白家月在公园里散步。白家月觉得公园里的老年人……。李文说，住在附近的老年人都……，有的……，有的……，还有的……。白家月说，这里的老年人生活……，让人……。李文告诉她，有些老年人即使……，也坚持……。比如，他爷爷每周都去老年班……。爷爷说：“你看，我都……，还上网……呢，生活……。”")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("让步复句“即使……，也……”")}</div>
        <div class="gc-title-en">Concessive Complex Sentence “即使……，也……”</div>
        <div class="gc-desc">
          让步复句“即使……，也……”中，前一分句提出假设，所假设的一般都是不利或极端的情况，后一分句表明结果不会改变或受影响。例如：<br/>
          <span style="font-size: 11px; color: #718096;">In the concessive complex sentence “即使……，也……”, the first clause presents a hypothetical situation, which is generally an unfavorable or extreme one, and the second clause indicates that the result remains unchanged or unaffected. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("有些人即使年龄大了，也坚持去老年班学习。")}</div>
        <div class="gc-example">（2）{to_ruby("即使明天下大雨，我们也会按时出发。")}</div>
        <div class="gc-example">（3）{to_ruby("即使大家都说很难，我也要试一试。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("门前的花长得真不错！")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，即使缺（quē, be short of）水，")}<span class="blank-line" style="min-width: 220px;"></span>。
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("即使不在一个学校了，")}<span class="blank-line" style="min-width: 200px;"></span>？<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("当然！平时没时间，假期也要多聚聚。")}
      </div>
      <div class="qa-item">
        （3）A：{to_ruby("任务这么重，你们能完成吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line" style="min-width: 320px;"></span>。
      </div>

      <div class="page-footer">003</div>
    </div>
    """
    pages.append(p3_html)

    # =========================================================================
    # PAGE 4 / Textbook 004 (PDF 18)
    # =========================================================================
    p4_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4下 &nbsp; New HSK Course 4B</span>
      </div>

      <div class="sec-title">{to_ruby("课文2")} <span class="sec-title-en">Text 2</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("在餐馆，李文请白家月、安妮一起吃饭。")} <span style="font-size: 11px; color: #718096;">At the restaurant, Li Wen was treating Bai Jiayue and Annie to a meal.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听对话，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the dialogue and choose the correct answer. 🎧 11-3</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("白家月认为线上点名怎么样？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("节约时间")}</span>
          <span>B {to_ruby("不太方便")}</span>
          <span>C {to_ruby("比较随意")}</span>
          <span>D {to_ruby("很吸引学生")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("对安妮来说，线上上课时，自己不用急着做的事情是：")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("写作业")}</span>
          <span>B {to_ruby("找资料")}</span>
          <span>C {to_ruby("记笔记")}</span>
          <span>D {to_ruby("提问题")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("家月，我们今天的课是在数字教室上的，感觉挺不一样的。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("是的，数字教室可以拍照点名，教授在线上点名，不用像线下那样一个个叫名字，特别节约时间。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("最方便的是，课上没听明白时，课后还能在学校网站上找到视频记录看。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("对，上课我都不用着急记笔记了。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("李文")}：</div>
            <div class="speech-text">{to_ruby("不仅数字教室很方便，现在网上到处是学习资料，想查什么都能查到，自学也更方便了。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("白家月")}：</div>
            <div class="speech-text">{to_ruby("是的，只要有手机或电脑，我就是不在教室，也可以学习中文，和同学一起练口语。")}</div>
          </div>
          <div class="speech-row">
            <div class="speaker">{to_ruby("安妮")}：</div>
            <div class="speech-text">{to_ruby("科技真是让获取知识变得简单多了。")}</div>
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p18_photo_p}" style="height: 120px; object-fit: cover;" />
        </div>
      </div>

      <div class="page-footer">004</div>
    </div>
    """
    pages.append(p4_html)

    # =========================================================================
    # PAGE 5 / Textbook 005 (PDF 19)
    # =========================================================================
    p5_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第11课 活到老学到老</span>
        <span class="hb-pinyin">Lesson 11 One is never too old to learn</span>
      </div>

      <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px; margin-bottom: 6px;">
        生词 New Words 🎧 11-4
      </div>
      {fmt_vocab_table(v_p19, cols=2)}

      <div class="instruction-row" style="margin-top: 10px;">
        <span>{to_ruby("分角色朗读对话。")}</span>
        <span class="instruction-en">Role-play the dialogue.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("李文说，线上上课时，如果没听懂，课后还可以怎么做？")}</div>
      <div class="qa-item">（2）{to_ruby("人们自学为什么变得越来越方便了？")}</div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("让步复句“就是……，也……”")}</div>
        <div class="gc-title-en">Concessive Complex Sentence “就是……，也……”</div>
        <div class="gc-desc">
          让步复句“就是……，也……”中的“就是”为连词，该复句常用于口语中。前一分句提出极端性的假设或让步条件，后一分句表示在上述条件下，结果仍不变，或者仍坚持某种态度、行动。例如：<br/>
          <span style="font-size: 11px; color: #718096;">“就是” in the concessive complex sentence “就是……，也……” is a conjunction. This complex sentence is commonly used in spoken Chinese. The first clause presents an extreme hypothesis or concessive condition, while the second clause indicates that under such conditions, the result remains unchanged, or that a certain attitude or action will still be maintained. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("我就是不在教室，也可以学习中文，和同学一起练口语。")}</div>
        <div class="gc-example">（2）{to_ruby("锻炼身体很重要，就是再忙，也要坚持运动。")}</div>
        <div class="gc-example">（3）{to_ruby("明天开会需要这份材料，我就是今晚不睡觉，也要把它改完。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成对话。")}</span>
        <span class="instruction-en">Complete the dialogues.</span>
      </div>
      <div class="qa-item">
        （1）A：{to_ruby("经理不来，我们怎么办呢？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("经理就是不来，")}<span class="blank-line" style="min-width: 260px;"></span>。
      </div>
      <div class="qa-item">
        （2）A：{to_ruby("外边下小雨呢，我们还去吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("我们也得去。")}
      </div>

      <div class="page-footer">005</div>
    </div>
    """
    pages.append(p5_html)

    # =========================================================================
    # PAGE 6 / Textbook 006 (PDF 20)
    # =========================================================================
    p6_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4下 &nbsp; New HSK Course 4B</span>
      </div>

      <div class="qa-item" style="margin-bottom: 8px;">
        （3）A：{to_ruby("李教授不在北京，这个问题咱们怎么解决呢？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("咱们可以和他在线上交流。")}
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 10px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文3")} <span class="sec-title-en">Text 3</span></div>
      <div style="color: #4a5568; font-size: 12.5px; margin-bottom: 6px;">
        {to_ruby("周六，白家月和李文去王一雪家玩。回来后，白家月在家写日记。")} <span style="font-size: 11px; color: #718096;">On Saturday, Bai Jiayue and Li Wen went to Wang Yixue's place. After coming back, Bai Jiayue wrote in her diary at home.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("听课文，选择正确答案。")}</span>
        <span class="instruction-en">Listen to the text and choose the correct answer. 🎧 11-5</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("以前，王一雪和刘明认为孩子的人生怎样才是成功的？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("变得有名")}</span>
          <span>B {to_ruby("有很多钱")}</span>
          <span>C {to_ruby("上个好大学")}</span>
          <span>D {to_ruby("有个好工作")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("后来，王一雪和刘明认为教育是为了让孩子：")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("获得高分")}</span>
          <span>B {to_ruby("按时做作业")}</span>
          <span>C {to_ruby("有个好身体")}</span>
          <span>D {to_ruby("养成好习惯")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("今天星期六，我们去了一雪姐姐家。姐姐家的两个孩子很有礼貌，我们一进门，就马上和我们打招呼。")}<br/><br/>
            {to_ruby("在姐姐家，我们也聊到了孩子的教育。姐姐说，以前他们和很多家长一样，觉得孩子上个好大学，人生才是成功的。所以，他们只关心孩子的分数，结果孩子压力特别大，每天都很不开心。后来，他们认识到，教育的目的不是让孩子考高分，而是帮助孩子养成好习惯。于是，他们做出改变，每天都给孩子留出时间外出锻炼身体，或者看些自己感兴趣的书。")}<br/><br/>
            {to_ruby("我觉得他们的做法真棒。")}
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p20_photo_p}" style="height: 140px; object-fit: cover;" />
        </div>
      </div>

      <div class="page-footer">006</div>
    </div>
    """
    pages.append(p6_html)

    # =========================================================================
    # PAGE 7 / Textbook 007 (PDF 21)
    # =========================================================================
    p7_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第11课 活到老学到老</span>
        <span class="hb-pinyin">Lesson 11 One is never too old to learn</span>
      </div>

      <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px; margin-bottom: 6px;">
        生词 New Words 🎧 11-6
      </div>
      {fmt_vocab_table(v_p21, cols=2)}

      <div class="instruction-row" style="margin-top: 10px;">
        <span>{to_ruby("大声朗读课文。")}</span>
        <span class="instruction-en">Read the text aloud.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("以前，王一雪的孩子为什么不开心？")}</div>
      <div class="qa-item">（2）{to_ruby("王一雪和刘明做出了什么样的改变？")}</div>

      <div class="instruction-row">
        <span>{to_ruby("根据给出的提示复述课文。")}</span>
        <span class="instruction-en">Retell the text using the provided prompts.</span>
      </div>
      <div class="text-box" style="font-size: 12.8px; line-height: 2.1; margin-bottom: 10px;">
        {to_ruby("星期六，白家月和李文去了……。王一雪的两个孩子……，他们一进门，两个孩子就……。在王一雪家，他们也聊到了……。王一雪说，以前他们……，觉得孩子……，人生才是成功的。所以，他们只关心……，结果孩子每天都……。后来，他们认识到，教育的目的不是……，而是帮助孩子……。于是，他们……，每天都给孩子……外出锻炼身体，或者看……。白家月觉得王一雪和刘明的做法……。")}
      </div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card" style="margin-bottom: 0;">
        <div class="gc-title-zh">{to_ruby("并列复句“不是……，而是……”")}</div>
        <div class="gc-title-en">Coordinate Complex Sentence “不是……，而是……”</div>
        <div class="gc-desc">
          并列复句“不是……，而是……”否定前者的情况，肯定后者，强调前后的区别或对立。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The coordinate complex sentence “不是……，而是……” negates the former clause, affirms the latter, and emphasizes the contrast or opposition between the two. For example:</span>
        </div>
      </div>

      <div class="page-footer">007</div>
    </div>
    """
    pages.append(p7_html)

    # =========================================================================
    # PAGE 8 / Textbook 008 (PDF 22)
    # =========================================================================
    p8_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4下 &nbsp; New HSK Course 4B</span>
      </div>

      <div class="grammar-card">
        <div class="gc-example">（1）{to_ruby("教育的目的不是让孩子考高分，而是帮助孩子养成好习惯。")}</div>
        <div class="gc-example">（2）{to_ruby("我不是想喝茶，而是想喝水。")}</div>
        <div class="gc-example">（3）{to_ruby("我放学后不是直接回家，而是先去超市买笔。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("他们不是在聊天儿，")}<span class="blank-line" style="min-width: 220px;"></span>。（{to_ruby("线上会议")}）
      </div>
      <div class="qa-item">
        （2）{to_ruby("他")}<span class="blank-line" style="min-width: 140px;"></span>，{to_ruby("而是在练口语。")}（{to_ruby("游戏")}）
      </div>
      <div class="qa-item">
        （3）<span class="blank-line" style="min-width: 140px;"></span>，{to_ruby("而是")}<span class="blank-line" style="min-width: 160px;"></span>。（{to_ruby("礼貌")}）
      </div>

      <div style="border-top: 1.5px solid #e2e8f0; margin: 12px 0 8px 0;"></div>

      <div class="sec-title">{to_ruby("课文4 学习，让生活更有意义")} <span class="sec-title-en">Text 4 Learning Makes Life More Meaningful 🎧 11-7</span></div>
      <div class="instruction-row">
        <span>{to_ruby("快速阅读短文，选择正确答案。")}</span>
        <span class="instruction-en">Read the passage quickly and choose the correct answer.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("“学而不厌”是孔子什么时候说的？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("二十多年前")}</span>
          <span>B {to_ruby("两百多年前")}</span>
          <span>C {to_ruby("两千多年前")}</span>
          <span>D {to_ruby("五千多年前")}</span>
        </div>
      </div>
      <div class="qa-item">
        （2）{to_ruby("坚持学习，爷爷觉得怎么样？")}（ &nbsp; ）<br/>
        <div style="display: flex; gap: 20px; margin-left: 20px;">
          <span>A {to_ruby("很开心")}</span>
          <span>B {to_ruby("有点儿累")}</span>
          <span>C {to_ruby("更健康了")}</span>
          <span>D {to_ruby("年轻起来了")}</span>
        </div>
      </div>

      <div class="two-col-layout">
        <div class="col-dialogue">
          <div class="text-box" style="margin-bottom: 8px; line-height: 2.25;">
            {to_ruby("“学而不厌”是两千多年前中国教育家孔子说过的话，意思是人要一直坚持学习，就是说，学习是人一生的事情，要活到老学到老。在世界快速变化的今天，“学而不厌”变得更加重要。")}<br/><br/>
            {to_ruby("我有一位很优秀的律师朋友，他一直在学习新的法律知识。他说，这不仅是律师的要求和责任，也是提高自己能力的重要方法。")}<br/><br/>
            {to_ruby("同时我也认为，人就是不再工作了，坚持学习仍很重要。就像我爷爷，虽然七十多岁了，每天还准时去老年大学上课，学习做网页、弹钢琴。他说，重新当一回学生，生活更有意思了，也感觉自己变年轻了。")}
          </div>
        </div>

        <div class="col-sidebar">
          <img src="file:///{p22_photo_p}" style="height: 120px; object-fit: cover;" />
        </div>
      </div>

      <div class="page-footer">008</div>
    </div>
    """
    pages.append(p8_html)

    # =========================================================================
    # PAGE 9 / Textbook 009 (PDF 23)
    # =========================================================================
    p9_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第11课 活到老学到老</span>
        <span class="hb-pinyin">Lesson 11 One is never too old to learn</span>
      </div>

      <div style="font-weight: bold; color: #1b5e20; font-size: 12px; border-bottom: 1.5px solid #43a047; padding-bottom: 2px; margin-bottom: 6px;">
        生词 New Words 🎧 11-8
      </div>
      {fmt_vocab_table(v_p23, cols=2)}
      <div class="prop-box" style="margin-bottom: 8px;">
        <div style="font-size: 11px; font-weight: bold; color: #2e7d32; margin-bottom: 2px;">专有名词 Proper Noun</div>
        <div style="font-size: 12px;">② <b>孔子</b> Kǒngzǐ <i>Confucius</i></div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("大声朗读课文。")}</span>
        <span class="instruction-en">Read the text aloud.</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("根据课文内容回答问题。")}</span>
        <span class="instruction-en">Answer the questions according to the text.</span>
      </div>
      <div class="qa-item">（1）{to_ruby("“活到老学到老”是什么意思？")}</div>
      <div class="qa-item">（2）{to_ruby("那位律师为什么一直坚持学习法律知识？")}</div>

      <div class="sec-title">{to_ruby("小语讲堂")} <span class="sec-title-en">Xiaoyu's Classroom</span></div>
      <div class="grammar-card">
        <div class="gc-title-zh">{to_ruby("固定短语“就是说”")}</div>
        <div class="gc-title-en">Set Phrase “就是说”</div>
        <div class="gc-desc">
          固定短语“就是说”是对前边的内容做进一步说明，换一种解释。例如：<br/>
          <span style="font-size: 11px; color: #718096;">The set phrase “就是说” is used to further elaborate on the preceding content, offering an alternative or clearer explanation. For example:</span>
        </div>
        <div class="gc-example">（1）{to_ruby("人要一直坚持学习，就是说，学习是人一生的事情，要活到老学到老。")}</div>
        <div class="gc-example">（2）{to_ruby("别着急写，就是说，别着急动笔，想好后再写。")}</div>
        <div class="gc-example">（3）{to_ruby("这份工作的工资是根据你工作的完成情况来发的，就是说，你完成得越多，工资越高。")}</div>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("完成句子。")}</span>
        <span class="instruction-en">Complete the sentences.</span>
      </div>
      <div class="qa-item">
        （1）{to_ruby("他想了想才回答，就是说，")}<span class="blank-line" style="min-width: 240px;"></span>。
      </div>
      <div class="qa-item">
        （2）<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("就是说，我们要注意学习方法。")}
      </div>
      <div class="qa-item">
        （3）<span class="blank-line" style="min-width: 160px;"></span>，{to_ruby("就是说，休息好，你的病才能快点儿好起来。")}
      </div>

      <div class="page-footer">009</div>
    </div>
    """
    pages.append(p9_html)

    # =========================================================================
    # PAGE 10 / Textbook 010 (PDF 24)
    # =========================================================================
    p10_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4下 &nbsp; New HSK Course 4B</span>
      </div>

      <div class="sec-title">{to_ruby("综合练习")} <span class="sec-title-en">Comprehensive Exercises</span></div>
      <div class="instruction-row">
        <span>{to_ruby("选词填空。")}</span>
        <span class="instruction-en">Choose the proper words/phrases to fill in the blanks.</span>
      </div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 2px;">第一组 Group 1</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "一生"),
          ("B", "打招呼"),
          ("C", "丰富"),
          ("D", "留"),
          ("E", "弹"),
          ("F", "优秀")
        ])}
      </div>
      <div class="qa-item">（1）{to_ruby("即使每天工作很忙，我也会")}<span class="blank-line-short"></span>{to_ruby("出时间读书。")}</div>
      <div class="qa-item">（2）{to_ruby("我刚坐下，她就过来和我")}<span class="blank-line-short"></span>。</div>
      <div class="qa-item">（3）{to_ruby("他")}<span class="blank-line-short"></span>{to_ruby("只做了一件事，那就是研究数学，最后他成为了一位很有名的数学家。")}</div>
      <div class="qa-item">（4）{to_ruby("小雪很喜欢")}<span class="blank-line-short"></span>{to_ruby("钢琴，每天都会练习至少两个小时。")}</div>
      <div class="qa-item">（5）{to_ruby("他非常")}<span class="blank-line-short"></span>，{to_ruby("把任务交给他，我很放心。")}</div>
      <div class="qa-item">（6）{to_ruby("老王工作三十年了，有很")}<span class="blank-line-short"></span>{to_ruby("的工作经验，这个问题他能解决。")}</div>

      <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-top: 4px;">第二组 Group 2</div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "羡慕"),
          ("B", "礼貌"),
          ("C", "律师"),
          ("D", "数字"),
          ("E", "继续"),
          ("F", "口语")
        ])}
      </div>
      <div class="qa-item">
        （7）A：{to_ruby("你们还要")}<span class="blank-line-short"></span>{to_ruby("加班吗？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("对，今天必须要把这些货全部发出去。")}
      </div>
      <div class="qa-item">
        （8）A：{to_ruby("你觉得怎样才能学好外语？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我自己学外语的经验是，开始学习时要特别重视")}<span class="blank-line-short"></span>，{to_ruby("多听多说。")}
      </div>
      <div class="qa-item">
        （9）A：{to_ruby("你女儿真有")}<span class="blank-line-short"></span>！<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("谢谢，从小我们就教她要尊重别人，得到别人的帮助时，要说“谢谢”。")}
      </div>
      <div class="qa-item">
        （10）A：{to_ruby("你们做")}<span class="blank-line-short"></span>{to_ruby("的，平时工作一定很忙吧？")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("也不一定，有时候周末也不能休息，有时候就能按时下班。")}
      </div>
      <div class="qa-item">
        （11）A：{to_ruby("姐姐，我太")}<span class="blank-line-short"></span>{to_ruby("你的工作了！从来不加班，而且工资高。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("可是我们经常出差，很累的。")}
      </div>
      <div class="qa-item">
        （12）A：{to_ruby("真是")}<span class="blank-line-short"></span>{to_ruby("社会啊，我要的信息马上就查到了。")}<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，不仅是查资料，现在很多事情也都可以在网上解决了。")}
      </div>

      <div class="page-footer">010</div>
    </div>
    """
    pages.append(p10_html)

    # =========================================================================
    # PAGE 11 / Textbook 011 (PDF 25)
    # =========================================================================
    p11_html = f"""
    <div class="page-sheet">
      <div class="header-bar">
        <span class="hb-title">第11课 活到老学到老</span>
        <span class="hb-pinyin">Lesson 11 One is never too old to learn</span>
      </div>

      <div class="instruction-row">
        <span>{to_ruby("选择合适的内容完成短文。")}</span>
        <span class="instruction-en">Choose the appropriate options to complete the passage.</span>
      </div>
      <div class="opt-grid">
        {fmt_options([
          ("A", "还可以直接给大家放视频"),
          ("B", "第一个进教室的人"),
          ("C", "老师和学生都觉得方便"),
          ("D", "上课时")
        ])}
      </div>
      <div class="text-box" style="margin-bottom: 8px; line-height: 2.15;">
        {to_ruby("现在有了数字教室，上课方式和以前大不相同了。")}（ 1 ）<span class="blank-line-short"></span>，{to_ruby("只要按（àn, press）下门口的“上课”，灯和空调就会自己打开，不用一个一个去开。")}（ 2 ）<span class="blank-line-short"></span>{to_ruby("用到的“黑板”是一块能上网的电子屏幕（píngmù, screen），老师不仅可以在上面写字，")}（ 3 ）<span class="blank-line-short"></span>。{to_ruby("数字教室里的桌椅也分成几个小组（xiǎozǔ, group），小组里的人聚在一起，都能互相看到对方，这样方便大家交流。这些变化让上课方式丰富了不少，")}（ 4 ）<span class="blank-line-short"></span>，{to_ruby("所以数字教室很受欢迎。")}
      </div>

      <div class="instruction-row">
        <span>{to_ruby("看图，用词语造句。")}</span>
        <span class="instruction-en">Look at the pictures and write sentences using the given words/phrases.</span>
      </div>
      <div style="text-align: center; margin: 4px 0;">
        <img src="file:///{p25_photos_p}" style="max-width: 96%; height: auto; border-radius: 6px;" />
      </div>
      <div style="display: flex; justify-content: space-around; font-size: 13px; font-weight: bold; color: #1b5e20; margin-bottom: 4px;">
        <span>（1）{to_ruby("老年人")}</span>
        <span>（2）{to_ruby("准时")}</span>
        <span>（3）{to_ruby("散步")}</span>
      </div>
      <div class="qa-item">（1）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（2）<span class="blank-line" style="min-width: 90%;"></span></div>
      <div class="qa-item">（3）<span class="blank-line" style="min-width: 90%;"></span></div>

      <div class="sec-title" style="margin-top: 6px;">{to_ruby("任务活动")} <span class="sec-title-en">Task-Based Activities</span></div>

      <div class="task-box" style="margin-bottom: 6px; padding: 8px 12px;">
        <div class="task-title">👥 {to_ruby("小组讨论")} Group Discussion</div>
        <div class="task-desc" style="font-size: 11.8px;">
          {to_ruby("现在，人们越来越离不开网络，上网成为很多人每天一定要做的事情。三人一组，请以“网络给我们带来的影响”为题，从好的影响和坏的影响两方面进行讨论。讨论后，填写下边的表格。")}
        </div>
      </div>

      <div class="task-box" style="margin-bottom: 0; padding: 8px 12px;">
        <div class="task-title">✍️ {to_ruby("写作")} Writing</div>
        <div class="task-desc" style="font-size: 11.8px;">
          {to_ruby("你喜欢老师怎样上课？请根据你的经历，写一篇短文，说说你喜欢的课堂教学方式，并说明理由，不少于140字。")}
        </div>
      </div>

      <div class="page-footer">011</div>
    </div>
    """
    pages.append(p11_html)

    # =========================================================================
    # PAGE 12 / Textbook 012 (PDF 26)
    # =========================================================================
    p12_html = f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>新HSK教程4下 &nbsp; New HSK Course 4B</span>
      </div>

      <div class="sec-title">{to_ruby("学习小结")} <span class="sec-title-en">Learning Summary</span></div>
      <div style="font-size: 12.5px; color: #4a5568; line-height: 1.6; margin-bottom: 10px;">
        {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于终身教育、线上教学等话题，你能表达了吗？请想一想，填写下边的表格：")}<br/>
        <span style="font-size: 11px; color: #718096;">How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on topics such as lifelong learning and online teaching? Please reflect on these questions and complete the table below:</span>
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
              {to_ruby("能使用本课“老年、数字、线上、自学、成功、分数、一生”等词语，谈论终身教育、线上教学等话题。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to use key vocabulary from this lesson, such as “老年”, “数字”, “线上”, “自学”, “成功”, “分数”, and “一生”, to discuss topics like lifelong learning and online teaching.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能理解并运用“即使……，也……”、“就是……，也……”、“不是……，而是……”、“就是说”等语言点。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to understand and apply language points such as “即使……，也……”, “就是……，也……”, “不是……，而是……”, and “就是说”.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能介绍线上教学等信息。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to share information about online teaching and related learning methods.</span>
            </td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
            <td><span class="checkbox-circle"></span></td>
          </tr>
          <tr>
            <td>
              {to_ruby("能表达对终身教育的看法。")}<br/>
              <span style="font-size: 11px; color: #64748b;">Be able to express your views on lifelong learning.</span>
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

      <div class="page-footer">012</div>
    </div>
    """
    pages.append(p12_html)

    # Output full HTML
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4B - Lesson 11 (Pages 001-012) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_11_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4B_Lesson_11_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 12 pages (Lesson 11)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 12)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson11_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

def main():
    build_lesson_11()

if __name__ == "__main__":
    main()
