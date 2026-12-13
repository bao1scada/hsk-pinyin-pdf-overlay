# -*- coding: utf-8 -*-
"""
Generate complete 11-page PDF for HSK 4A - Lesson 1 (Pages 11 to 21)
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

# Custom tone and polyphone overrides for textbook perfection
PINYIN_OVERRIDES = {
    "办好": [("办", "bàn"), ("好", "hǎo")],
    "试听": [("试", "shì"), ("听", "tīng")],
    "在这": [("在", "zài"), ("这", "zhè")],
    "哪儿": [("哪", "nǎ"), ("儿", "r")],
    "不客气": [("不", "bú"), ("客", "kè"), ("气", "qi")],
    "谢谢": [("谢", "xiè"), ("谢", "xie")],
    "什么时候": [("什", "shén"), ("么", "me"), ("时", "shí"), ("候", "hou")],
    "什么": [("什", "shén"), ("么", "me")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "角色": [("角", "jué"), ("色", "sè")],
    "扮演": [("扮", "bàn"), ("演", "yǎn")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "给": [("给", "gěi")],
    "便宜": [("便", "pián"), ("宜", "yi")],
    "学医": [("学", "xué"), ("医", "yī")],
    "音乐": [("音", "yīn"), ("乐", "yuè")],
    "随着": [("随", "suí"), ("着", "zhe")],
    "长": [("长", "cháng")],
    "得": [("得", "de")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "一点儿": [("一", "yì"), ("点", "diǎnr")],
    "晚点儿": [("晚", "wǎn"), ("点", "diǎnr")],
    "了解": [("了", "liǎo"), ("解", "jiě")],
    "不了解": [("不", "bù"), ("了", "liǎo"), ("解", "jiě")],
    "这门": [("这", "zhè"), ("门", "mén")],
}

def to_ruby(text):
    """Convert Chinese text into HTML <ruby> tags, preserving English, numbers, punctuation."""
    tokens = re.findall(r'[\u4e00-\u9fff]+|[^\u4e00-\u9fff]+', text)
    html_parts = []
    
    for token in tokens:
        if re.match(r'[\u4e00-\u9fff]+', token):
            pairs = []
            i = 0
            while i < len(token):
                matched = False
                for length in (4, 3, 2):
                    sub = token[i:i+length]
                    if sub in PINYIN_OVERRIDES:
                        pairs.extend(PINYIN_OVERRIDES[sub])
                        i += length
                        matched = True
                        break
                if not matched:
                    ch = token[i]
                    # check single char overrides
                    if ch in PINYIN_OVERRIDES:
                        pairs.extend(PINYIN_OVERRIDES[ch])
                    else:
                        py = pypinyin.pinyin(ch, style=pypinyin.Style.TONE)[0][0]
                        pairs.append((ch, py))
                    i += 1
            
            for ch, py in pairs:
                html_parts.append(
                    f'<ruby>{ch}<rt>{py}</rt></ruby>'
                )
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
        # 2 column table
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
p11_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p11_photos.png")).replace("\\", "/")
p12_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p12_photo.png")).replace("\\", "/")
p14_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p14_photo.png")).replace("\\", "/")
p16_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p16_photo.png")).replace("\\", "/")
p18_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p18_photo.png")).replace("\\", "/")
p20_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p20_photos.png")).replace("\\", "/")
p21_xiaoyu_p = os.path.abspath(os.path.join(CROPS_DIR, "p21_xiaoyu.png")).replace("\\", "/")

# Vocab lists
v_p12 = [
    ("①", "签证", "qiānzhèng", "n.", "visa"),
    ("②", "入学", "rùxué", "v.", "enter a school/college"),
    ("③", "通知", "tōngzhī", "v./n.", "notify (sb of sth); notice"),
    ("④", "证件", "zhèngjiàn", "n.", "papers"),
    ("⑤", "材料", "cáiliào", "n.", "reference material; material"),
    ("⑥", "证", "zhèng", "n.", "certificate"),
    ("⑦", "任何", "rènhé", "pron.", "any"),
]

v_p14 = [
    ("⑧", "食堂", "shítáng", "n.", "dining hall"),
    ("⑨", "座", "zuò", "m.", "for mountains, buildings, etc."),
    ("⑩", "申请", "shēnqǐng", "v.", "apply for"),
    ("⑪", "奖学金", "jiǎngxuéjīn", "n.", "scholarship"),
    ("⑫", "表现", "biǎoxiàn", "v.", "perform; behave"),
    ("⑬", "获得", "huòdé", "v.", "win; obtain"),
    ("⑭", "要是", "yàoshi", "conj.", "if; suppose"),
    ("⑮", "减轻", "jiǎnqīng", "v.", "ease; lighten"),
    ("⑯", "经济", "jīngjì", "n.", "financial condition; economy"),
    ("⑰", "压力", "yālì", "n.", "pressure"),
    ("⑱", "加油", "jiāyóu", "v.", "cheer; step up efforts"),
]

v_p16 = [
    ("⑲", "随着", "suízhe", "prep.", "along with"),
    ("⑳", "课程", "kèchéng", "n.", "course"),
    ("㉑", "专业", "zhuānyè", "n./adj.", "major; professional"),
    ("㉒", "本科", "běnkē", "n.", "undergraduate course"),
    ("㉓", "硕士", "shuòshì", "n.", "master"),
    ("㉔", "研究生", "yánjiūshēng", "n.", "postgraduate; graduate"),
    ("㉕", "博士", "bóshì", "n.", "doctor"),
    ("㉖", "研究", "yánjiū", "v.", "study; research"),
    ("㉗", "活动", "huódòng", "n./v.", "activity; move about"),
    ("㉘", "通过", "tōngguò", "prep./v.", "through; pass"),
    ("㉙", "交流", "jiāoliú", "v.", "exchange"),
    ("㉚", "适应", "shìyìng", "v.", "adapt to"),
]

v_p18 = [
    ("㉛", "将来", "jiānglái", "n.", "future"),
    ("㉜", "国际", "guójì", "adj./n.", "international; world"),
    ("㉝", "当", "dāng", "v.", "work as"),
    ("㉞", "教育", "jiàoyù", "n./v.", "education; educate"),
    ("㉟", "成为", "chéngwéi", "v.", "become"),
    ("㊱", "教师", "jiàoshī", "n.", "teacher"),
    ("㊲", "贸易", "màoyì", "n.", "trade"),
    ("㊳", "方面", "fāngmiàn", "n.", "aspect; respect"),
    ("㊴", "知识", "zhīshi", "n.", "knowledge"),
    ("㊵", "另", "lìng", "pron.", "another; other"),
]

# Common CSS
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

  /* Ruby typography */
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

  /* Headers */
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
    color: #4b5563;
    font-weight: 600;
  }
  .header-bar-alt .num {
    font-size: 17px;
    font-weight: 800;
    color: #2e7d32;
  }
  .header-title-zh {
    font-size: 14px;
    font-weight: 700;
    color: #111827;
  }
  .header-title-en {
    font-size: 11px;
    color: #6b7280;
  }

  /* Lesson ribbon */
  .lesson-ribbon {
    display: inline-flex;
    align-items: center;
    background: #558b2f;
    color: white;
    border-radius: 4px;
    overflow: hidden;
    margin-bottom: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.12);
  }
  .lesson-ribbon .zh {
    background: #33691e;
    padding: 3px 14px;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 1px;
  }
  .lesson-ribbon .en {
    padding: 3px 12px;
    font-size: 12px;
    font-weight: 600;
    background: #558b2f;
  }

  /* Green indicator */
  .sq-indicator {
    display: inline-block;
    width: 9px;
    height: 9px;
    background-color: #558b2f;
    margin-right: 6px;
    vertical-align: 1px;
    border-radius: 1px;
  }

  /* Setting box */
  .setting-box {
    display: flex;
    align-items: flex-start;
    gap: 7px;
    margin-bottom: 8px;
    font-size: 12.8px;
    background: #fbfbfb;
    padding: 4px 8px;
    border-radius: 5px;
    border-left: 2.5px solid #eab308;
  }
  .setting-icon { font-size: 13px; }
  .setting-en { color: #718096; font-style: italic; font-size: 11.5px; margin-left: 4px; }

  /* Exercise blocks */
  .ex-block { margin-bottom: 9px; }
  .ex-prompt { font-weight: 700; margin-bottom: 4px; font-size: 13.2px; }
  .ex-prompt-en { font-weight: 400; color: #6b7280; font-size: 11.5px; margin-left: 4px; }
  .ex-questions { margin-left: 15px; }
  .ex-q-row { margin-bottom: 2px; font-size: 13.2px; }
  .option-grid {
    display: flex;
    gap: 24px;
    margin-left: 15px;
    margin-bottom: 6px;
    font-size: 13px;
    flex-wrap: wrap;
  }
  .opt-letter { font-weight: 700; color: #1f2937; margin-right: 4px; }
  .opt-item { display: inline-flex; align-items: baseline; gap: 4px; margin-right: 18px; }
  .lesson-banner rt { color: #f0fdf4 !important; }

  /* Passage box */
  .passage-box {
    background: #f0fdf4;
    border: 1px solid #86efac;
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 9px;
    position: relative;
  }
  .passage-text {
    font-size: 14.5px;
    text-indent: 2em;
    line-height: 2.3;
    color: #1e293b;
  }

  /* Speech bubbles */
  .speech-row { display: flex; align-items: flex-start; gap: 8px; margin-bottom: 6px; }
  .speaker-badge {
    min-width: 48px;
    font-size: 10.5px;
    font-weight: 700;
    color: #374151;
    text-align: center;
    padding: 3px 5px;
    background: #f1f5f9;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    margin-top: 6px;
  }
  .speaker-badge-wide { min-width: 78px; }
  .speech-bubble {
    flex: 1;
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    border-radius: 8px;
    padding: 5px 10px;
    position: relative;
    font-size: 13.2px;
  }
  .speech-bubble::before {
    content: ''; position: absolute; left: -7px; top: 12px;
    border-top: 5px solid transparent; border-bottom: 5px solid transparent;
    border-right: 7px solid #cbd5e1;
  }
  .speech-bubble::after {
    content: ''; position: absolute; left: -5px; top: 12px;
    border-top: 5px solid transparent; border-bottom: 5px solid transparent;
    border-right: 6px solid #ffffff;
  }
  .speech-interlude {
    text-align: center; font-size: 12px; color: #64748b; font-style: italic; margin: 2px 0;
  }

  /* Vocab card */
  .vocab-card {
    background: #f0fdf4;
    border: 1.2px solid #86efac;
    border-radius: 8px;
    padding: 6px 9px;
    margin-bottom: 8px;
  }
  .vocab-header {
    font-size: 13px; font-weight: 700; color: #166534;
    margin-bottom: 4px; padding-bottom: 3px;
    border-bottom: 1.5px solid #bbf7d0;
    display: flex; justify-content: space-between; align-items: center;
  }
  .vocab-table { width: 100%; border-collapse: collapse; font-size: 11.5px; }
  .vocab-table tr { border-bottom: 1px dashed #dcfce7; }
  .vocab-table tr:last-child { border-bottom: none; }
  .vocab-table td { padding: 3px 2px; vertical-align: middle; }
  .v-num { width: 16px; color: #15803d; font-weight: 700; }
  .v-han { font-size: 13px; font-weight: 600; color: #111827; white-space: nowrap; padding-right: 5px; }
  .v-py { color: #15803d; font-family: 'Segoe UI', Arial, sans-serif; font-weight: 600; white-space: nowrap; padding-right: 5px; }
  .v-pos { color: #6b7280; font-style: italic; font-size: 10.5px; padding: 0 3px; }
  .v-eng { color: #374151; font-size: 11px; }
  .v-divider { width: 14px; }

  /* Grammar section */
  .grammar-box {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 3.5px solid #0284c7;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 9px;
  }
  .grammar-badge {
    display: inline-flex;
    align-items: center;
    background: #4ade80;
    color: #064e3b;
    font-weight: 800;
    padding: 2px 10px;
    border-radius: 4px;
    font-size: 12.5px;
    margin-bottom: 6px;
    border: 1px solid #22c55e;
  }
  .grammar-title { font-weight: 700; font-size: 13.5px; margin-bottom: 4px; }
  .grammar-desc { font-size: 12.5px; color: #334155; margin-bottom: 6px; line-height: 1.6; }
  .grammar-examples { margin-left: 15px; font-size: 13px; margin-bottom: 6px; }

  /* Complete dialogue lines */
  .dialogue-fill { margin-left: 15px; font-size: 13px; margin-bottom: 4px; }
  .fill-line { display: inline-block; border-bottom: 1px solid #334155; min-width: 280px; }

  /* Retell box */
  .retell-box {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 8px;
    font-size: 13px;
    line-height: 2.1;
  }

  /* Photos */
  .photo-box {
    border-radius: 7px;
    overflow: hidden;
    border: 1px solid #e2e8f0;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
  }
  .photo-box img { width: 100%; display: block; object-fit: cover; }

  /* Bottom exercises */
  .bottom-section {
    border-top: 1.5px dashed #cbd5e1;
    padding-top: 8px;
    margin-top: 3px;
  }
  .bot-ex-row { margin-bottom: 4px; font-size: 12.8px; }
  .bot-q-list { margin-left: 18px; font-size: 12.8px; }

  /* Page Footer */
  .footer {
    position: absolute;
    bottom: 2mm;
    left: 0;
    display: flex;
    align-items: center;
  }
  .footer-right {
    position: absolute;
    bottom: 2mm;
    right: 0;
    display: flex;
    align-items: center;
  }
  .page-num-pill {
    background: #558b2f;
    color: white;
    font-weight: 700;
    font-size: 11px;
    padding: 2px 11px;
    border-radius: 12px;
    letter-spacing: 1px;
  }
"""

# Page 11 (001) Generator
def render_page_11():
    obj_zh = [
        "能够听懂并交流办理入学手续和申请奖学金的信息。",
        "能够口头或书面表达专业选择理由及未来职业发展方向。",
        "了解外国学生在中国大学的学习和生活情况。"
    ]
    obj_en = [
        "Be able to understand and discuss information about enrollment procedures and scholarship applications.",
        "Be able to express the reasons for choosing a major and describe future career development plans orally or in writing.",
        "Understand the study and life of international students at Chinese universities."
    ]
    obj_items = "".join([f'<div style="margin-bottom: 5px;"><span style="color: #65a30d; margin-right: 6px;">□</span>{to_ruby(z)} <span style="color: #64748b; font-size: 11.5px;">{e}</span></div>' for z, e in zip(obj_zh, obj_en)])

    warmup_words = [
        ("A", "证件", "zhèngjiàn"),
        ("B", "博士", "bóshì"),
        ("C", "食堂", "shítáng"),
        ("D", "材料", "cáiliào"),
        ("E", "教师", "jiàoshī"),
        ("F", "加油", "jiāyóu"),
    ]
    w_items = "".join([f'<span style="margin: 0 16px;"><span class="opt-letter">{ltr}</span> {to_ruby(w)}</span>' for ltr, w, py in warmup_words])

    return f"""
    <div class="page-sheet page-011">
      <!-- Lesson Big Banner -->
      <div class="lesson-banner" style="background: #33691e; color: white; border-radius: 8px; padding: 10px 18px; margin-bottom: 12px; display: flex; align-items: center; justify-content: space-between;">
        <div style="display: flex; align-items: baseline; gap: 14px;">
          <span style="font-size: 26px; font-weight: 800; letter-spacing: 1px; color: #86efac;">Lesson 1</span>
          <span style="font-size: 24px; font-weight: 700; letter-spacing: 1px;">{to_ruby("我们来中国学习了")}</span>
        </div>
        <div style="font-size: 13.5px; color: #dcfce7; font-style: italic;">We have come to China to study</div>
      </div>

      <!-- Objectives Card -->
      <div style="background: #f0fdf4; border: 1.5px solid #86efac; border-radius: 8px; padding: 10px 14px; margin-bottom: 14px;">
        <div style="font-size: 14px; font-weight: 700; color: #166534; margin-bottom: 8px; display: flex; align-items: center; gap: 6px;">
          <span>🎯 目标 Objectives</span>
        </div>
        <div style="font-size: 12.8px; line-height: 1.8;">
          {obj_items}
        </div>
      </div>

      <!-- Warm-up Section -->
      <div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 12px 14px; margin-bottom: 10px;">
        <div class="lesson-ribbon" style="margin-bottom: 10px;">
          <div class="zh">热身</div>
          <div class="en">Warm-Up</div>
        </div>

        <div style="margin-bottom: 8px; font-weight: 700; font-size: 13.2px;">
          <span class="sq-indicator"></span><span style="color:#166534; font-weight:800; margin-right:4px;">1</span>{to_ruby("给下面的词语选择对应的图片。")}
          <span class="ex-prompt-en">Match the words with the pictures.</span>
        </div>

        <div class="photo-box" style="margin: 6px 0 10px 0; border: none; box-shadow: none;">
          <img src="file:///{p11_photos_p}" alt="Warmup photos" style="max-height: 185px; object-fit: contain; margin: 0 auto; display: block;">
        </div>

        <div style="display: flex; justify-content: center; font-size: 13.5px; margin-bottom: 16px;">
          {w_items}
        </div>

        <div style="margin-bottom: 6px; font-weight: 700; font-size: 13.2px;">
          <span class="sq-indicator"></span><span style="color:#166534; font-weight:800; margin-right:4px;">2</span>{to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="ex-prompt-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>

        <div style="margin-left: 20px; font-size: 13.2px; line-height: 2.2;">
          <div>(1) {to_ruby("到中国留学，需要准备什么证件和材料？")}</div>
          <div>(2) {to_ruby("你打算学习什么专业？为什么？")}</div>
        </div>
      </div>

      <div class="footer">
        <div class="page-num-pill">001</div>
      </div>
    </div>
    """

# Page 12 (002) Generator
def render_page_12():
    d1_spk, d1_txt = "老师", "你们好，欢迎来到中国留学！请把护照、签证和入学通知书给我。"
    d2_spk, d2_txt = "白家月", "好的。这是我们的证件和材料。"
    d_inter = "(几分钟后。)"
    d3_spk, d3_txt = "老师", "办好了，这是你们的学生证，下周一开始上课。先试听两周，然后在这选课。"
    d4_spk, d4_txt = "白家月、陈天中", "谢谢老师。"
    d5_spk, d5_txt = "老师", "不客气，你们以后有任何问题都可以来找我。"

    q1_opts = [("A", "护照"), ("B", "签证"), ("C", "学生证"), ("D", "入学通知书")]
    q2_opts = [("A", "今天"), ("B", "明天"), ("C", "下周一"), ("D", "两周后")]

    return f"""
    <div class="page-sheet page-012">
      <div class="header-bar">
        <div>
          <div class="header-title-zh">新HSK教程 4上</div>
          <div class="header-title-en">New HSK Course 4A</div>
        </div>
      </div>

      <div class="lesson-ribbon">
        <div class="zh">课文 1</div>
        <div class="en">Text 1</div>
      </div>

      <div class="setting-box">
        <span class="setting-icon">💡</span>
        <div class="setting-text">
          {to_ruby("在学院办公室，白家月和陈天中在办理入学手续。")}
          <span class="setting-en">At the college office, Bai Jiayue and Chen Tianzhong were going through the enrollment procedures.</span>
        </div>
      </div>

      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("听对话，选择正确答案。")}
          <span class="ex-prompt-en">Listen to the dialogue and choose the correct answer. 🔊 1-1</span>
        </div>
        <div class="ex-questions">
          <div class="ex-q-row">{to_ruby("(1) 老师给白家月什么了？ (   )")}</div>
          <div class="option-grid">{fmt_options(q1_opts)}</div>
          <div class="ex-q-row">{to_ruby("(2) 他们什么时候开始上课？ (   )")}</div>
          <div class="option-grid">{fmt_options(q2_opts)}</div>
        </div>
      </div>

      <div style="display: flex; gap: 14px; margin-bottom: 8px;">
        <div style="flex: 1.18; display: flex; flex-direction: column; gap: 5px;">
          <div class="speech-row"><div class="speaker-badge">{d1_spk}</div><div class="speech-bubble">{to_ruby(d1_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d2_spk}</div><div class="speech-bubble">{to_ruby(d2_txt)}</div></div>
          <div class="speech-interlude">{to_ruby(d_inter)}</div>
          <div class="speech-row"><div class="speaker-badge">{d3_spk}</div><div class="speech-bubble">{to_ruby(d3_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge speaker-badge-wide">{d4_spk}</div><div class="speech-bubble">{to_ruby(d4_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d5_spk}</div><div class="speech-bubble">{to_ruby(d5_txt)}</div></div>
        </div>

        <div style="flex: 0.92; display: flex; flex-direction: column; gap: 7px;">
          <div class="vocab-card">
            <div class="vocab-header">
              <span>生词 New Words</span>
              <span style="font-size: 11px; font-weight: 500; color: #166534;">🔊 1-2</span>
            </div>
            {fmt_vocab_table(v_p12)}
          </div>
          <div class="photo-box">
            <img src="file:///{p12_photo_p}" alt="Photo">
          </div>
        </div>
      </div>

      <div class="bottom-section">
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("分角色朗读对话。")} <span class="ex-prompt-en">Role-play the dialogue.</span></div>
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("根据课文内容回答问题。")} <span class="ex-prompt-en">Answer the questions according to the text.</span></div>
        <div class="bot-q-list">
          <div>{to_ruby("(1) 他们要给老师什么证件和材料？")}</div>
          <div>{to_ruby("(2) 他们在哪儿选课？")}</div>
        </div>
      </div>

      <div class="footer">
        <div class="page-num-pill">002</div>
      </div>
    </div>
    """

# Page 13 (003) Generator
def render_page_13():
    q1_opts = [("A", "不太大"), ("B", "很安静"), ("C", "非常不方便"), ("D", "像座小城市")]
    return f"""
    <div class="page-sheet page-013">
      <div class="header-bar-alt">
        <span>我们来中国学习了 | Lesson</span>
        <span class="num">1</span>
      </div>

      <!-- Retell exercise -->
      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("根据给出的提示复述课文。")}
          <span class="ex-prompt-en">Retell the text using the provided prompts.</span>
        </div>
        <div class="retell-box">
          {to_ruby("白家月和陈天中来中国……。他们把……给老师，老师给他们办了……。老师告诉他们，下周一……，先……，然后……。以后如果有……，都可以……。")}
        </div>
      </div>

      <!-- Grammar 1 -->
      <div class="grammar-box">
        <div class="grammar-badge">小语讲堂 Xiaoyu's Classroom</div>
        <div class="grammar-title">
          <span class="sq-indicator"></span><span style="color:#0284c7; font-weight:800; margin-right:4px;">1</span>{to_ruby("指示代词“任何”")}
          <span style="font-weight: normal; color: #475569; font-size: 12px;">Demonstrative Pronoun “任何”</span>
        </div>
        <div class="grammar-desc">
          {to_ruby("指示代词“任何”表示“无论什么”的意思，修饰名词时一般不带“的”，后面常有“都”或“也”与之搭配。例如：")}<br>
          <span style="color:#64748b; font-size:11.5px;">The demonstrative pronoun “任何” means “whatever; any”. When modifying nouns, it generally does not take “的”, and is often followed by “都” or “也”. For example:</span>
        </div>
        <div class="grammar-examples">
          <div>(1) {to_ruby("你们以后有任何问题都可以来找我。")}</div>
          <div>(2) {to_ruby("明天我们8点出发，任何人都不能迟到。")}</div>
          <div>(3) {to_ruby("学校有任何通知，我都会第一时间告诉你。")}</div>
        </div>

        <div style="font-weight: 700; font-size: 13px; margin: 8px 0 4px 0;">
          <span class="sq-indicator"></span>{to_ruby("完成对话。")} <span style="font-weight: normal; color: #64748b; font-size: 11.5px;">Complete the dialogues.</span>
        </div>
        <div class="dialogue-fill">
          <div>(1) A: {to_ruby("听说王老师特别热情？")}</div>
          <div style="margin-left: 20px;">B: <span class="fill-line" style="min-width: 320px;"></span>。</div>
          <div>(2) A: {to_ruby("外国学生能参加学校运动会吗？")}</div>
          <div style="margin-left: 20px;">B: <span class="fill-line" style="min-width: 320px;"></span>。</div>
          <div>(3) A: {to_ruby("明天的会议，不会有变化了吧？")}</div>
          <div style="margin-left: 20px;">B: <span class="fill-line" style="min-width: 320px;"></span>。</div>
        </div>
      </div>

      <!-- Text 2 ribbon -->
      <div class="lesson-ribbon">
        <div class="zh">课文 2</div>
        <div class="en">Text 2</div>
      </div>

      <div class="setting-box">
        <span class="setting-icon">💡</span>
        <div class="setting-text">
          {to_ruby("在大学校园，白家月和陈天中边逛边聊。")}
          <span class="setting-en">On the university campus, Bai Jiayue and Chen Tianzhong were strolling and chatting.</span>
        </div>
      </div>

      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("听对话，选择正确答案。")}
          <span class="ex-prompt-en">Listen to the dialogue and choose the correct answer. 🔊 1-3</span>
        </div>
        <div class="ex-questions">
          <div class="ex-q-row">{to_ruby("(1) 白家月觉得学校怎么样？ (   )")}</div>
          <div class="option-grid">{fmt_options(q1_opts)}</div>
        </div>
      </div>

      <div class="footer-right">
        <div class="page-num-pill">003</div>
      </div>
    </div>
    """

# Page 14 (004) Generator
def render_page_14():
    q2_opts = [("A", "想提高成绩"), ("B", "想让家人高兴"), ("C", "为了减轻经济压力"), ("D", "为了认识表现好的同学")]
    
    d1_spk, d1_txt = "陈天中", "你看，咱们的校园真大！有图书馆、体育馆、超市，还有好几个食堂。"
    d2_spk, d2_txt = "白家月", "是啊，我觉得学校就像一座小城市，什么都有，方便极了。"
    d3_spk, d3_txt = "陈天中", "刚才老师说，咱们可以申请奖学金，你了解过吗？"
    d4_spk, d4_txt = "白家月", "我听说过一点儿，好像成绩好、表现好的学生都有机会获得奖学金。"
    d5_spk, d5_txt = "陈天中", "那太好了，要是申请到奖学金，就能减轻不少经济压力。"
    d6_spk, d6_txt = "白家月", "没错，我们一起加油吧！"

    return f"""
    <div class="page-sheet page-014">
      <div class="header-bar">
        <div>
          <div class="header-title-zh">新HSK教程 4上</div>
          <div class="header-title-en">New HSK Course 4A</div>
        </div>
      </div>

      <!-- Question 2 of Text 2 -->
      <div class="ex-block" style="margin-bottom: 8px;">
        <div class="ex-questions">
          <div class="ex-q-row">{to_ruby("(2) 陈天中为什么想申请奖学金？ (   )")}</div>
          <div class="option-grid">{fmt_options(q2_opts)}</div>
        </div>
      </div>

      <div style="display: flex; gap: 14px; margin-bottom: 8px;">
        <!-- Left: Dialogues -->
        <div style="flex: 1.15; display: flex; flex-direction: column; gap: 6px;">
          <div class="speech-row"><div class="speaker-badge">{d1_spk}</div><div class="speech-bubble">{to_ruby(d1_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d2_spk}</div><div class="speech-bubble">{to_ruby(d2_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d3_spk}</div><div class="speech-bubble">{to_ruby(d3_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d4_spk}</div><div class="speech-bubble">{to_ruby(d4_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d5_spk}</div><div class="speech-bubble">{to_ruby(d5_txt)}</div></div>
          <div class="speech-row"><div class="speaker-badge">{d6_spk}</div><div class="speech-bubble">{to_ruby(d6_txt)}</div></div>
        </div>

        <!-- Right: Photo -->
        <div style="flex: 0.85;">
          <div class="photo-box">
            <img src="file:///{p14_photo_p}" alt="Photo walking on campus">
          </div>
        </div>
      </div>

      <!-- Vocab Card 2-col -->
      <div class="vocab-card" style="margin-top: 6px;">
        <div class="vocab-header">
          <span>生词 New Words</span>
          <span style="font-size: 11px; font-weight: 500; color: #166534;">🔊 1-4</span>
        </div>
        {fmt_vocab_table(v_p14, cols=2)}
      </div>

      <div class="footer">
        <div class="page-num-pill">004</div>
      </div>
    </div>
    """

# Page 15 (005) Generator
def render_page_15():
    q1_opts = [("A", "中文水平"), ("B", "自己的兴趣"), ("C", "学校的要求"), ("D", "家人的需要")]
    return f"""
    <div class="page-sheet page-015">
      <div class="header-bar-alt">
        <span>我们来中国学习了 | Lesson</span>
        <span class="num">1</span>
      </div>

      <div class="bottom-section" style="border-top: none; padding-top: 0; margin-bottom: 8px;">
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("分角色朗读对话。")} <span class="ex-prompt-en">Role-play the dialogue.</span></div>
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("根据课文内容回答问题。")} <span class="ex-prompt-en">Answer the questions according to the text.</span></div>
        <div class="bot-q-list">
          <div>{to_ruby("(1) 他们的校园里有什么？")}</div>
          <div>{to_ruby("(2) 什么样的学生有机会获得奖学金？")}</div>
        </div>
      </div>

      <!-- Grammar 2 -->
      <div class="grammar-box">
        <div class="grammar-badge">小语讲堂 Xiaoyu's Classroom</div>
        <div class="grammar-title">
          <span class="sq-indicator"></span><span style="color:#0284c7; font-weight:800; margin-right:4px;">2</span>{to_ruby("假设复句“要是……，就……”")}
          <span style="font-weight: normal; color: #475569; font-size: 12px;">Hypothetical Complex Sentence “要是……，就……”</span>
        </div>
        <div class="grammar-desc">
          {to_ruby("前一分句提出假设，后一分句表示假设实现后产生的结果。例如：")}<br>
          <span style="color:#64748b; font-size:11.5px;">The first clause proposes a hypothetical condition, while the second clause indicates the resulting outcome if the condition is fulfilled. For example:</span>
        </div>
        <div class="grammar-examples">
          <div>(1) {to_ruby("要是申请到奖学金，就能减轻不少经济压力。")}</div>
          <div>(2) {to_ruby("你要是明天有时间，就跟我一起去爬山吧。")}</div>
          <div>(3) {to_ruby("要是她不愿意参加比赛，我们就再问问别人。")}</div>
        </div>

        <div style="font-weight: 700; font-size: 13px; margin: 8px 0 4px 0;">
          <span class="sq-indicator"></span>{to_ruby("完成对话。")} <span style="font-weight: normal; color: #64748b; font-size: 11.5px;">Complete the dialogues.</span>
        </div>
        <div class="dialogue-fill">
          <div>(1) A: {to_ruby("你不开心的时候会做什么？")}</div>
          <div style="margin-left: 20px;">B: {to_ruby("我要是不开心，")}<span class="fill-line" style="min-width: 250px;"></span>。</div>
          <div>(2) A: <span class="fill-line" style="min-width: 200px;"></span>，{to_ruby("咱们就去看电影。")}</div>
          <div style="margin-left: 20px;">B: {to_ruby("好啊，没问题。")}</div>
          <div>(3) A: {to_ruby("谢谢你帮助了我。要是")}<span class="fill-line" style="min-width: 150px;"></span>，<span class="fill-line" style="min-width: 150px;"></span>。</div>
          <div style="margin-left: 20px;">B: {to_ruby("不客气。")}</div>
        </div>
      </div>

      <!-- Text 3 ribbon -->
      <div class="lesson-ribbon">
        <div class="zh">课文 3</div>
        <div class="en">Text 3</div>
      </div>

      <div style="background: #f8fafc; border-left: 3px solid #2e7d32; padding: 4px 8px; margin-bottom: 8px; font-weight: 700; font-size: 13.5px;">
        {to_ruby("外国学生在中国大学的学习和生活")}
        <span style="font-weight: normal; color: #64748b; font-size: 12px; margin-left: 4px;">The Study and Life of International Students at Chinese Universities</span>
      </div>

      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("听课文，选择正确答案。")}
          <span class="ex-prompt-en">Listen to the text and choose the correct answer. 🔊 1-5</span>
        </div>
        <div class="ex-questions">
          <div class="ex-q-row">{to_ruby("(1) 外国学生可以根据什么选择专业？ (   )")}</div>
          <div class="option-grid">{fmt_options(q1_opts)}</div>
        </div>
      </div>

      <div class="footer-right">
        <div class="page-num-pill">005</div>
      </div>
    </div>
    """

# Page 16 (006) Generator
def render_page_16():
    q2_opts = [("A", "多上中文课程"), ("B", "多去图书馆学习"), ("C", "多研究中国文化"), ("D", "多跟中国学生交流")]
    passage1 = "随着中国的发展，越来越多的外国学生来到中国的大学学习。他们可以先上一年的中文课程，然后根据自己的兴趣和需要选择专业。除了读本科课程，他们还可以申请读硕士研究生或者博士研究生。"
    passage2 = "在大学里，外国学生可以和中国学生一起学习、做研究、参加校园活动。通过这些交流，外国学生能更快地适应中国的大学生活。"

    return f"""
    <div class="page-sheet page-016">
      <div class="header-bar">
        <div>
          <div class="header-title-zh">新HSK教程 4上</div>
          <div class="header-title-en">New HSK Course 4A</div>
        </div>
      </div>

      <div class="ex-block" style="margin-bottom: 6px;">
        <div class="ex-questions">
          <div class="ex-q-row">{to_ruby("(2) 外国学生怎么能更快地适应中国的大学生活？ (   )")}</div>
          <div class="option-grid">{fmt_options(q2_opts)}</div>
        </div>
      </div>

      <!-- Passage + Photo Grid -->
      <div style="display: flex; gap: 14px; margin-bottom: 8px;">
        <div class="passage-box" style="flex: 1.25; margin-bottom: 0;">
          <div class="passage-text">
            {to_ruby(passage1)}
          </div>
          <div class="passage-text" style="margin-top: 6px;">
            {to_ruby(passage2)}
          </div>
        </div>
        <div style="flex: 0.75;">
          <div class="photo-box">
            <img src="file:///{p16_photo_p}" alt="International students studying together">
          </div>
        </div>
      </div>

      <!-- Vocab Card 2-col -->
      <div class="vocab-card" style="margin-top: 4px;">
        <div class="vocab-header">
          <span>生词 New Words</span>
          <span style="font-size: 11px; font-weight: 500; color: #166534;">🔊 1-6</span>
        </div>
        {fmt_vocab_table(v_p16, cols=2)}
      </div>

      <div class="bottom-section">
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("大声朗读课文。")} <span class="ex-prompt-en">Read the text aloud.</span></div>
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("根据课文内容回答问题。")} <span class="ex-prompt-en">Answer the questions according to the text.</span></div>
        <div class="bot-q-list">
          <div>{to_ruby("(1) 为什么很多外国学生来中国学习？")}</div>
          <div>{to_ruby("(2) 除了学习，外国学生还可以和中国学生一起做什么？")}</div>
        </div>
      </div>

      <div class="footer">
        <div class="page-num-pill">006</div>
      </div>
    </div>
    """

# Page 17 (007) Generator
def render_page_17():
    q1_opts = [("A", "学会了中文"), ("B", "找好了工作"), ("C", "想好了发展方向"), ("D", "认识了很多中国朋友")]
    q2_opts = [("A", "当医生"), ("B", "成为老师"), ("C", "自己开公司"), ("D", "做国际贸易")]
    return f"""
    <div class="page-sheet page-017">
      <div class="header-bar-alt">
        <span>我们来中国学习了 | Lesson</span>
        <span class="num">1</span>
      </div>

      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("根据给出的提示复述课文。")}
          <span class="ex-prompt-en">Retell the text using the provided prompts.</span>
        </div>
        <div class="retell-box">
          {to_ruby("随着……，越来越多的外国学生……。他们可以先……，然后根据自己的兴趣和需要……。除了读……，他们还可以申请读……。在大学里，他们可以和中国学生一起……。通过这些交流，外国学生能……。")}
        </div>
      </div>

      <!-- Grammar 3 -->
      <div class="grammar-box">
        <div class="grammar-badge">小语讲堂 Xiaoyu's Classroom</div>
        <div class="grammar-title">
          <span class="sq-indicator"></span><span style="color:#0284c7; font-weight:800; margin-right:4px;">3</span>{to_ruby("介词“随着”")}
          <span style="font-weight: normal; color: #475569; font-size: 12px;">Preposition “随着”</span>
        </div>
        <div class="grammar-desc">
          {to_ruby("介词“随着”后面一般是表示变化的词语或小句，表示一件事是另一件事发生的条件。例如：")}<br>
          <span style="color:#64748b; font-size:11.5px;">The preposition “随着” is generally followed by phrases or clauses indicating change, expressing that one event serves as the condition for another to happen. For example:</span>
        </div>
        <div class="grammar-examples">
          <div>(1) {to_ruby("随着中国的发展，越来越多的外国学生来到中国的大学学习。")}</div>
          <div>(2) {to_ruby("随着中文水平的提高，我现在能看懂中文报纸了。")}</div>
          <div>(3) {to_ruby("随着小区的环境越来越好，来这里买房子的人也变多了。")}</div>
        </div>

        <div style="font-weight: 700; font-size: 13px; margin: 8px 0 4px 0;">
          <span class="sq-indicator"></span>{to_ruby("完成句子。")} <span style="font-weight: normal; color: #64748b; font-size: 11.5px;">Complete the sentences.</span>
        </div>
        <div class="dialogue-fill">
          <div>(1) {to_ruby("随着")}<span class="fill-line" style="min-width: 200px;"></span>，{to_ruby("人们越来越关注身体健康。（提高）")}</div>
          <div>(2) {to_ruby("随着来中国留学的人越来越多，")}<span class="fill-line" style="min-width: 250px;"></span>。{to_ruby("（交流）")}</div>
          <div>(3) {to_ruby("随着")}<span class="fill-line" style="min-width: 200px;"></span>，{to_ruby("人们都换上了凉快的衣服。（天气）")}</div>
        </div>
      </div>

      <!-- Text 4 ribbon -->
      <div class="lesson-ribbon">
        <div class="zh">课文 4</div>
        <div class="en">Text 4</div>
      </div>

      <div style="background: #f8fafc; border-left: 3px solid #2e7d32; padding: 4px 8px; margin-bottom: 8px; font-weight: 700; font-size: 13.5px;">
        {to_ruby("专业选择与职业发展")}
        <span style="font-weight: normal; color: #64748b; font-size: 12px; margin-left: 4px;">Major Selection and Career Development 🔊 1-7</span>
      </div>

      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("快速阅读短文，选择正确答案。")}
          <span class="ex-prompt-en">Read the passage quickly and choose the correct answer.</span>
        </div>
        <div class="ex-questions">
          <div class="ex-q-row">{to_ruby("(1) 很多外国学生来中国学习以前，做了什么准备？ (   )")}</div>
          <div class="option-grid">{fmt_options(q1_opts)}</div>
          <div class="ex-q-row">{to_ruby("(2) 安妮以后想做什么？ (   )")}</div>
          <div class="option-grid">{fmt_options(q2_opts)}</div>
        </div>
      </div>

      <div class="footer-right">
        <div class="page-num-pill">007</div>
      </div>
    </div>
    """

# Page 18 (008) Generator
def render_page_18():
    t4_p1 = "很多外国学生来中国学习以前，就已经想好了自己的发展方向。有人对经济感兴趣，希望将来在国际公司工作；有人喜欢学医，打算回国后当一名医生；还有人对教育有热情，想要成为一名教师。"
    t4_p2 = "陈天中想选择跟经济有关的专业，希望通过学习，了解更多国际贸易方面的知识。安妮以后想做一名中文老师，所以要选择国际中文教育专业。对他们来说，来到中国留学，一方面是为了学习语言和知识，另一方面也是为将来的工作和生活做准备。"

    return f"""
    <div class="page-sheet page-018">
      <div class="header-bar">
        <div>
          <div class="header-title-zh">新HSK教程 4上</div>
          <div class="header-title-en">New HSK Course 4A</div>
        </div>
      </div>

      <div style="display: flex; gap: 14px; margin-bottom: 6px;">
        <div class="passage-box" style="flex: 1.25; margin-bottom: 0;">
          <div class="passage-text">
            {to_ruby(t4_p1)}
          </div>
          <div class="passage-text" style="margin-top: 6px;">
            {to_ruby(t4_p2)}
          </div>
        </div>
        <div style="flex: 0.75;">
          <div class="photo-box">
            <img src="file:///{p18_photo_p}" alt="Major planning">
          </div>
        </div>
      </div>

      <div class="vocab-card" style="margin-top: 4px;">
        <div class="vocab-header">
          <span>生词 New Words</span>
          <span style="font-size: 11px; font-weight: 500; color: #166534;">🔊 1-8</span>
        </div>
        {fmt_vocab_table(v_p18, cols=2)}
      </div>

      <div class="bottom-section" style="margin-top: 2px; padding-top: 6px;">
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("大声朗读课文。")} <span class="ex-prompt-en">Read the text aloud.</span></div>
        <div class="bot-ex-row"><span class="sq-indicator"></span>{to_ruby("根据课文内容回答问题。")} <span class="ex-prompt-en">Answer the questions according to the text.</span></div>
        <div class="bot-q-list">
          <div>{to_ruby("(1) 陈天中想选择什么专业？为什么？")}</div>
          <div>{to_ruby("(2) 陈天中和安妮来到中国留学是为了什么？")}</div>
        </div>
      </div>

      <!-- Grammar 4 start -->
      <div class="grammar-box" style="margin-top: 6px; margin-bottom: 0;">
        <div class="grammar-badge">小语讲堂 Xiaoyu's Classroom</div>
        <div class="grammar-title">
          <span class="sq-indicator"></span><span style="color:#0284c7; font-weight:800; margin-right:4px;">4</span>{to_ruby("并列复句“一方面……，另一方面……”")}
          <span style="font-weight: normal; color: #475569; font-size: 12px;">Coordinate Complex Sentence “一方面……，另一方面……”</span>
        </div>
        <div class="grammar-desc" style="margin-bottom: 0;">
          {to_ruby("并列复句“一方面……，另一方面……”一般用于说明同时存在的两个方面的原因、情况等。例如：")}<br>
        </div>
      </div>

      <div class="footer">
        <div class="page-num-pill">008</div>
      </div>
    </div>
    """

# Page 19 (009) Generator
def render_page_19():
    part1_words = [("A", "入学"), ("B", "签证"), ("C", "获得"), ("D", "专业"), ("E", "食堂")]
    part2_words = [("A", "加油"), ("B", "研究"), ("C", "活动"), ("D", "任何"), ("E", "将来")]

    return f"""
    <div class="page-sheet page-019">
      <div class="header-bar-alt">
        <span>我们来中国学习了 | Lesson</span>
        <span class="num">1</span>
      </div>

      <div class="grammar-box" style="margin-bottom: 10px;">
        <div class="grammar-desc">
          <span style="color:#64748b; font-size:11.5px;">The coordinate complex sentence “一方面……，另一方面……” is generally used to explain two simultaneous aspects, such as reasons and situations. For example:</span>
        </div>
        <div class="grammar-examples">
          <div>(1) {to_ruby("来到中国留学，一方面是为了学习语言和知识，另一方面也是为将来的工作和生活做准备。")}</div>
          <div>(2) {to_ruby("他经常在网上买东西，一方面因为便宜，另一方面因为方便。")}</div>
          <div>(3) {to_ruby("多做运动一方面能让身体更健康，另一方面也能减轻压力。")}</div>
        </div>

        <div style="font-weight: 700; font-size: 13px; margin: 6px 0 4px 0;">
          <span class="sq-indicator"></span>{to_ruby("完成句子。")} <span style="font-weight: normal; color: #64748b; font-size: 11.5px;">Complete the sentences.</span>
        </div>
        <div class="dialogue-fill">
          <div>(1) {to_ruby("我很喜欢旅游，因为")}<span class="fill-line" style="min-width: 160px;"></span>，<span class="fill-line" style="min-width: 160px;"></span>。</div>
          <div>(2) {to_ruby("要想学好中文，")}<span class="fill-line" style="min-width: 160px;"></span>，<span class="fill-line" style="min-width: 160px;"></span>。</div>
          <div>(3) {to_ruby("我每天骑自行车上下班，")}<span class="fill-line" style="min-width: 160px;"></span>，<span class="fill-line" style="min-width: 160px;"></span>。</div>
        </div>
      </div>

      <!-- Comprehensive Exercises -->
      <div class="lesson-ribbon">
        <div class="zh">综合练习</div>
        <div class="en">Comprehensive Exercises</div>
      </div>

      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("选词填空。")}
          <span class="ex-prompt-en">Choose the proper words to fill in the blanks.</span>
        </div>

        <div class="option-grid" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 6px 14px; margin-left: 15px; margin-bottom: 6px; font-size: 13px; gap: 20px;">
          {fmt_options(part1_words)}
        </div>

        <div class="ex-questions" style="line-height: 2.1;">
          <div>(1) {to_ruby("她")} <span class="fill-line" style="min-width: 80px;"></span> {to_ruby("了三年的奖学金，高兴极了。")}</div>
          <div>(2) {to_ruby("我是2024年")} <span class="fill-line" style="min-width: 80px;"></span> {to_ruby("的，学的是国际经济专业。")}</div>
          <div>(3) {to_ruby("我打算考研究生，提高自己的")} <span class="fill-line" style="min-width: 80px;"></span> {to_ruby("水平。")}</div>
          <div>(4) {to_ruby("咱们晚上别去")} <span class="fill-line" style="min-width: 80px;"></span> {to_ruby("吃饭了，我请你出去吃饭吧。")}</div>
          <div>(5) {to_ruby("王经理今天下午去办")} <span class="fill-line" style="min-width: 80px;"></span> {to_ruby("了，您明天再来找他吧。")}</div>
        </div>

        <div class="option-grid" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 6px 14px; margin-left: 15px; margin-top: 8px; margin-bottom: 6px; font-size: 13px; gap: 20px;">
          {fmt_options(part2_words)}
        </div>

        <div class="ex-questions" style="line-height: 2.1;">
          <div>(6) A: {to_ruby("你")} <span class="fill-line" style="min-width: 60px;"></span> {to_ruby("想做什么工作？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B: {to_ruby("我想在国际公司工作，有更多的发展机会。")}</div>
          <div>(7) A: {to_ruby("你为什么选择这门（m. for subjects of study, etc.）课程？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B: {to_ruby("因为我想认真")} <span class="fill-line" style="min-width: 60px;"></span> {to_ruby("中国的历史和文化。")}</div>
          <div>(8) A: {to_ruby("今天下午公司有")} <span class="fill-line" style="min-width: 60px;"></span> {to_ruby("，我晚点儿回家。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B: {to_ruby("好。大概几点结束？需要我去接你吗？")}</div>
          <div>(9) A: {to_ruby("你们要去哪儿？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B: {to_ruby("我们要去给参加比赛的同学")} <span class="fill-line" style="min-width: 60px;"></span> {to_ruby("，你去吗？")}</div>
          <div>(10) A: {to_ruby("你们这次旅游怎么样？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B: {to_ruby("虽然天气不太好，但是和朋友在一起，做")} <span class="fill-line" style="min-width: 60px;"></span> {to_ruby("事情都很有意思。")}</div>
        </div>
      </div>

      <div class="footer-right">
        <div class="page-num-pill">009</div>
      </div>
    </div>
    """

# Page 20 (010) Generator
def render_page_20():
    cloze_opts = [
        ("A", "也会觉得有一些压力"),
        ("B", "她除了复习大学学过的课程"),
        ("C", "她决定参加硕士研究生考试"),
        ("D", "希望拿到研究生的入学通知书"),
    ]
    cloze_text = "李雪还有一年就本科毕业（bìyè, graduate）了，____(1)____。为了准备考试，____(2)____，还读了一些新的专业书，希望更多地了解这方面的知识。有时候她学习的时间很长，____(3)____，但是她还是坚持每天学习。随着考试的时间越来越近，李雪也更努力地复习，____(4)____，在新的学校里继续学习更多知识。"

    return f"""
    <div class="page-sheet page-020">
      <div class="header-bar">
        <div>
          <div class="header-title-zh">新HSK教程 4上</div>
          <div class="header-title-en">New HSK Course 4A</div>
        </div>
      </div>

      <!-- Passage Cloze -->
      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("选择合适的内容完成短文。")}
          <span class="ex-prompt-en">Choose the appropriate options to complete the passage.</span>
        </div>
        <div style="margin-left: 15px; margin-bottom: 6px; font-size: 13px;">
          <div class="option-grid">{fmt_options(cloze_opts)}</div>
        </div>
        <div class="passage-box" style="margin-left: 15px; margin-bottom: 8px;">
          <div class="passage-text" style="font-size: 13.5px; line-height: 2.1;">
            {to_ruby(cloze_text)}
          </div>
        </div>
      </div>

      <!-- Look at picture and write sentences -->
      <div class="ex-block">
        <div class="ex-prompt">
          <span class="sq-indicator"></span>{to_ruby("看图，用词语造句。")}
          <span class="ex-prompt-en">Look at the pictures and write sentences using the given words.</span>
        </div>
        <div class="photo-box" style="margin: 4px 0 6px 15px; border: none; box-shadow: none;">
          <img src="file:///{p20_photos_p}" alt="Photos 1, 2, 3" style="max-height: 110px; object-fit: contain; margin: 0 auto; display: block;">
        </div>
        <div style="margin-left: 15px; font-size: 13px; line-height: 2.2;">
          <div>(1) <span class="fill-line" style="min-width: 600px;"></span></div>
          <div>(2) <span class="fill-line" style="min-width: 600px;"></span></div>
          <div>(3) <span class="fill-line" style="min-width: 600px;"></span></div>
        </div>
      </div>

      <!-- Task-based activities -->
      <div class="lesson-ribbon" style="margin-top: 6px;">
        <div class="zh">任务活动</div>
        <div class="en">Task-Based Activities</div>
      </div>

      <div style="font-size: 12.8px; line-height: 1.8; margin-bottom: 6px;">
        <div style="font-weight: 700; color: #166534; margin-bottom: 2px;">
          <span class="sq-indicator"></span>{to_ruby("角色扮演 Role-Play")}
        </div>
        <div style="margin-left: 15px; color: #334155;">
          {to_ruby("你的好朋友计划明年也来中国留学，但他/她对留学手续以及在中国的学习和生活还有很多不了解的地方。今天你们视频通话时，请你根据自己的经历向他/她介绍相关情况并给出建议。")}<br>
          <span style="color:#64748b; font-size: 11.5px;">Your good friend is also planning to study in China next year, but he/she still has many questions about the application procedures and studying and living in China. During your video call today, please share relevant information based on your experience and offer your advice.</span>
        </div>

        <div style="font-weight: 700; color: #166534; margin-top: 6px; margin-bottom: 2px;">
          <span class="sq-indicator"></span>{to_ruby("写作 Writing")}
        </div>
        <div style="margin-left: 15px; color: #334155;">
          {to_ruby("学校即将举办“留学中国”宣讲会。为了让外国学生更好地了解他们在中国大学的学习和生活，请根据上面谈论的内容，写一段介绍，不少于120字。")}<br>
          <span style="color:#64748b; font-size: 11.5px;">The university is about to hold a “Study in China” information session. In order to help international students better understand their studies and lives at Chinese universities, please write an introduction based on the content discussed above, with at least 120 characters.</span>
        </div>
      </div>

      <div class="footer">
        <div class="page-num-pill">010</div>
      </div>
    </div>
    """

# Page 21 (011) Generator
def render_page_21():
    intro_zh = "本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于留学的话题，你能表达了吗？请想一想，填写下边的表格："
    intro_en = "How much did you learn in this lesson? How many words do you remember? Can you apply the language points from “Xiaoyu's Classroom”? Can you communicate effectively on the topic of studying abroad? Please reflect on these questions and complete the table below:"

    table_rows = [
        (
            "能使用本课“入学、奖学金、课程、专业、研究、活动、教育”等词语，谈论留学话题。",
            "Be able to use key vocabulary from this lesson, such as “入学”, “奖学金”, “课程”, “专业”, “研究”, “活动”, and “教育”, to discuss the topic of studying abroad.",
        ),
        (
            "能理解并运用“任何”“要是……，就……”“随着”“一方面……，另一方面……”等语言点。",
            "Be able to understand and apply language points such as “任何”, “要是……，就……”, “随着”, and “一方面……，另一方面……”.",
        ),
        (
            "能介绍办理入学手续、申请奖学金等信息。",
            "Be able to share information on enrollment procedures and scholarship applications.",
        ),
        (
            "能表达自己选择专业的理由和未来职业发展方向。",
            "Be able to express the reasons for choosing a major and describe future career development plans.",
        ),
    ]

    rows_html = ""
    for r_zh, r_en in table_rows:
        rows_html += f"""
        <tr>
          <td style="padding: 10px 12px; border: 1px solid #cbd5e1; text-align: left; line-height: 1.8;">
            <div>{to_ruby(r_zh)}</div>
            <div style="color: #64748b; font-size: 11px; margin-top: 3px; font-weight: normal;">{r_en}</div>
          </td>
          <td style="width: 85px; border: 1px solid #cbd5e1; text-align: center; font-size: 16px; color: #94a3b8;">○</td>
          <td style="width: 85px; border: 1px solid #cbd5e1; text-align: center; font-size: 16px; color: #94a3b8;">○</td>
          <td style="width: 85px; border: 1px solid #cbd5e1; text-align: center; font-size: 16px; color: #94a3b8;">○</td>
        </tr>
        """

    return f"""
    <div class="page-sheet page-021">
      <div class="header-bar-alt">
        <span>我们来中国学习了 | Lesson</span>
        <span class="num">1</span>
      </div>

      <div style="display: flex; align-items: flex-end; justify-content: space-between; margin-bottom: 8px;">
        <div class="lesson-ribbon" style="margin-bottom: 0;">
          <div class="zh">学习小结</div>
          <div class="en">Learning Summary</div>
        </div>
        <div style="max-height: 120px;">
          <img src="file:///{p21_xiaoyu_p}" alt="Xiaoyu" style="max-height: 120px; display: block;">
        </div>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; margin-bottom: 14px; font-size: 13px; line-height: 1.8;">
        <div>{to_ruby(intro_zh)}</div>
        <div style="color: #64748b; font-size: 11.5px; margin-top: 4px;">{intro_en}</div>
      </div>

      <table style="width: 100%; border-collapse: collapse; border: 1.5px solid #2e7d32; border-radius: 6px; overflow: hidden; font-size: 12.8px;">
        <thead>
          <tr style="background: #2e7d32; color: white;">
            <th style="padding: 8px 12px; border: 1px solid #2e7d32; text-align: center;">内容 Content</th>
            <th style="padding: 8px 6px; border: 1px solid #2e7d32; text-align: center;">没问题<br><span style="font-size:10.5px; font-weight:normal;">No Problem</span></th>
            <th style="padding: 8px 6px; border: 1px solid #2e7d32; text-align: center;">还可以<br><span style="font-size:10.5px; font-weight:normal;">It's OK</span></th>
            <th style="padding: 8px 6px; border: 1px solid #2e7d32; text-align: center;">需要努力<br><span style="font-size:10.5px; font-weight:normal;">Need to Improve</span></th>
          </tr>
        </thead>
        <tbody>
          {rows_html}
        </tbody>
      </table>

      <div class="footer-right">
        <div class="page-num-pill">011</div>
      </div>
    </div>
    """

def main():
    print("Building complete Lesson 1 HTML...")
    pages = [
        render_page_11(),
        render_page_12(),
        render_page_13(),
        render_page_14(),
        render_page_15(),
        render_page_16(),
        render_page_17(),
        render_page_18(),
        render_page_19(),
        render_page_20(),
        render_page_21(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>New HSK 4A - Lesson 1 (Pages 001-011) with Ruby Pinyin</title>
<style>
{css_shared}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_01_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    pdf_file = os.path.join(OUT_DIR, "HSK4A_Lesson_01_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    print("Running Edge print-to-pdf for 11 pages...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Edge return code:", res.returncode)

    if os.path.exists(pdf_file):
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Generated PDF at {pdf_file} ({size_kb:.1f} KB)")
        
        # Open PDF to verify page count and render previews
        doc = pymupdf.open(pdf_file)
        print(f"PDF Page Count: {doc.page_count} (Expected: 11)")
        for idx in range(doc.page_count):
            pix = doc[idx].get_pixmap(dpi=150)
            preview_img = os.path.join(WORK_DIR, f"lesson1_page_{idx+1:02d}.png")
            pix.save(preview_img)
        print("All page preview images saved to work directory.")
    else:
        print("FAILED to generate PDF.")

if __name__ == "__main__":
    main()
