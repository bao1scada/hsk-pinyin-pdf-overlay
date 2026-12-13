# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 15 (Pages 64 to 75 / Textbook 050 to 061)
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
    "我去应聘了": [("我", "wǒ"), ("去", "qù"), ("应", "yìng"), ("聘", "pìn"), ("了", "le")],
    "应聘": [("应", "yìng"), ("聘", "pìn")],
    "应聘者": [("应", "yìng"), ("聘", "pìn"), ("者", "zhě")],
    "应该": [("应", "yīng"), ("该", "gāi")],
    "理发": [("理", "lǐ"), ("发", "fà")],
    "理发店": [("理", "lǐ"), ("发", "fà"), ("店", "diàn")],
    "头发": [("头", "tóu"), ("发", "fa")],
    "理了理": [("理", "lǐ"), ("了", "le"), ("理", "lǐ")],
    "跳了起来": [("跳", "tiào"), ("了", "le"), ("起", "qǐ"), ("来", "lái")],
    "起来": [("起", "qǐ"), ("来", "lái")],
    "听起来": [("听", "tīng"), ("起", "qǐ"), ("来", "lái")],
    "镜子": [("镜", "jìng"), ("子", "zi")],
    "屋子": [("屋", "wū"), ("子", "zi")],
    "消息": [("消", "xiāo"), ("息", "xi")],
    "知识": [("知", "zhī"), ("识", "shi")],
    "熟悉": [("熟", "shú"), ("悉", "xī")],
    "经历": [("经", "jīng"), ("历", "lì")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "重视": [("重", "zhòng"), ("视", "shì")],
    "为了": [("为", "wèi"), ("了", "le")],
    "为什么": [("为", "wèi"), ("什", "shén"), ("么", "me")],
    "为将来": [("为", "wèi"), ("将", "jiāng"), ("来", "lái")],
    "因为": [("因", "yīn"), ("为", "wèi")],
    "脏": [("脏", "zāng")],
    "只能": [("只", "zhǐ"), ("能", "néng")],
    "只有": [("只", "zhǐ"), ("有", "yǒu")],
    "答得": [("答", "dá"), ("得", "de")],
    "答案": [("答", "dá"), ("案", "àn")],
    "答": [("答", "dá")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "着": [("着", "zhe")],
    "忙着": [("忙", "máng"), ("着", "zhe")],
    "什么": [("什", "shén"), ("么", "me")],
    "怎么": [("怎", "zěn"), ("么", "me")],
    "这么": [("这", "zhè"), ("么", "me")],
    "那么": [("那", "nà"), ("么", "me")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "学生们": [("学", "xué"), ("生", "shēng"), ("们", "men")],
    "朋友": [("朋", "péng"), ("友", "you")],
    "地方": [("地", "dì"), ("方", "fang")],
    "检查检查": [("检", "jiǎn"), ("查", "chá"), ("检", "jiǎn"), ("查", "cha")],
    "看了看": [("看", "kàn"), ("了", "le"), ("看", "kàn")],
    "有点儿": [("有", "yǒu"), ("点", "diǎn"), ("儿", "r")],
    "一会儿": [("一", "yí"), ("会", "huì"), ("儿", "r")],
    "一下": [("一", "yí"), ("下", "xià")],
    "一些": [("一", "yì"), ("些", "xiē")],
    "一家": [("一", "yì"), ("家", "jiā")],
    "一天": [("一", "yì"), ("天", "tiān")],
    "一条": [("一", "yì"), ("条", "tiáo")],
    "一身": [("一", "yì"), ("身", "shēn")],
    "一个": [("一", "yí"), ("个", "gè")],
    "一遍": [("一", "yí"), ("遍", "biàn")],
    "一直": [("一", "yì"), ("直", "zhí")],
    "一起": [("一", "yì"), ("起", "qǐ")],
    "一样": [("一", "yí"), ("样", "yàng")],
    "一定": [("一", "yí"), ("定", "dìng")],
    "一人": [("一", "yì"), ("人", "rén")],
    "一边": [("一", "yì"), ("边", "biān")],
    "一段时间": [("一", "yí"), ("段", "duàn"), ("时", "shí"), ("间", "jiān")],
    "还是": [("还", "hái"), ("是", "shì")],
    "还有": [("还", "hái"), ("有", "yǒu")],
    "还在": [("还", "hái"), ("在", "zài")],
    "还": [("还", "hái")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "觉得自己": [("觉", "jué"), ("得", "de"), ("自", "zì"), ("己", "jǐ")],
    "角色": [("角", "jué"), ("色", "sè")],
    "扮演": [("扮", "bàn"), ("演", "yǎn")],
    "各种": [("各", "gè"), ("种", "zhǒng")],
    "好": [("好", "hǎo")],
    "长": [("长", "cháng")],
    "和": [("和", "hé")],
    "都": [("都", "dōu")],
    "快乐": [("快", "kuài"), ("乐", "lè")],
    "兴趣爱好": [("兴", "xìng"), ("趣", "qù"), ("爱", "ài"), ("好", "hào")],
    "不好": [("不", "bù"), ("好", "hǎo")],
    "不如": [("不", "bù"), ("如", "rú")],
    "不论": [("不", "bú"), ("论", "lùn")],
    "不仅": [("不", "bù"), ("仅", "jǐn")],
    "不错": [("不", "bú"), ("错", "cuò")],
    "不完全": [("不", "bù"), ("完", "wán"), ("全", "quán")],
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

# Asset paths for Lesson 15
p64_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p64_photos.png")).replace("\\", "/")
p65_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p65_photo.png")).replace("\\", "/")
p67_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p67_photo.png")).replace("\\", "/")
p69_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p69_photo.png")).replace("\\", "/")
p71_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p71_photo.png")).replace("\\", "/")
p73_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p73_photos.png")).replace("\\", "/")
p74_bonus_p = os.path.abspath(os.path.join(CROPS_DIR, "p74_bonus.png")).replace("\\", "/")

# Exact Vocab lists from native scans
v_p65 = [
    ("①", "期中", "qīzhōng", "n.", "midterm"),
    ("②", "医药", "yīyào", "n.", "medicine"),
    ("③", "应聘", "yìngpìn", "v.", "apply for an advertised post"),
    ("④", "招聘", "zhāopìn", "v.", "invite applications for a job"),
    ("⑤", "实习", "shíxí", "v.", "serve as an intern"),
    ("⑥", "考虑", "kǎolǜ", "v.", "consider"),
    ("⑦", "单位", "dānwèi", "n.", "workplace; organization"),
    ("⑧", "毕业生", "bìyèshēng", "n.", "graduate"),
    ("⑨", "经历", "jīnglì", "n./v.", "experience; undergo"),
    ("⑩", "消息", "xiāoxi", "n.", "news"),
]

v_p68 = [
    ("⑪", "报名", "bàomíng", "v.", "sign up"),
    ("⑫", "填写", "tiánxiě", "v.", "fill in"),
    ("⑬", "笔试", "bǐshì", "v.", "written examination"),
    ("⑭", "面试", "miànshì", "v.", "interview"),
    ("⑮", "答", "dá", "v.", "answer"),
    ("⑯", "由", "yóu", "prep.", "by"),
    ("⑰", "部门", "bùmén", "n.", "department"),
    ("⑱", "负责人", "fùzérén", "n.", "person in charge"),
    ("⑲", "不论", "búlùn", "conj.", "regardless of"),
    ("⑳", "肯定", "kěndìng", "adv./adj.", "certainly; sure"),
]

v_p69 = [
    ("㉑", "短信", "duǎnxìn", "n.", "text message"),
    ("㉒", "激动", "jīdòng", "adj./v.", "excited; excite"),
    ("㉓", "扔", "rēng", "v.", "throw"),
    ("㉔", "理发", "lǐfà", "v.", "get a haircut"),
    ("㉕", "镜子", "jìngzi", "n.", "mirror"),
    ("㉖", "自我", "zìwǒ", "pron.", "oneself"),
    ("㉗", "能够", "nénggòu", "v.", "can"),
    ("㉘", "运用", "yùnyòng", "v.", "utilize"),
]

v_p71 = [
    ("㉙", "工厂", "gōngchǎng", "n.", "factory"),
    ("㉚", "规定", "guīdìng", "n./v.", "stipulation; prescribe"),
    ("㉛", "课堂", "kètáng", "n.", "classroom"),
    ("㉜", "完全", "wánquán", "adv./adj.", "completely; complete"),
    ("㉝", "例如", "lìrú", "v.", "take for example"),
    ("㉞", "不如", "bùrú", "v.", "had better; not be equal to"),
    ("㉟", "细节", "xìjié", "n.", "detail"),
    ("㊱", "答案", "dá'àn", "n.", "answer"),
    ("㊲", "职业", "zhíyè", "n.", "occupation"),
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
    line-height: 2.08;
    font-size: 12.7px;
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
  .vocab-table { width: 100%; border-collapse: collapse; font-size: 10.8px; line-height: 1.3; }
  .vocab-table td { padding: 2px 2px; vertical-align: top; }
  .v-num { width: 15px; color: #2e7d32; font-weight: bold; }
  .v-han { font-weight: bold; color: #1a202c; white-space: nowrap; }
  .v-py { color: #2e7d32; white-space: nowrap; padding-left: 3px !important; }
  .v-pos { color: #718096; font-style: italic; white-space: nowrap; }
  .v-eng { color: #4b5563; font-size: 10.2px; line-height: 1.25; }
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
  .fill-item { margin: 4px 0; line-height: 1.88; font-size: 12.2px; }
  .blank {
    display: inline-block;
    border-bottom: 1px solid #1a202c;
    min-width: 65px;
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

def page_050_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第15课 我去应聘了")}</div>
        <div class="hb-pinyin">Dì-15 Kè Wǒ Qù Yìngpìn Le</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 15</div>
        <div class="lb-title-zh">{to_ruby("我去应聘了")}</div>
        <div class="lb-title-en">I went for a job interview</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流应聘、面试、实习等信息。")}
          <span class="en">Be able to understand and discuss information regarding job applications, interviews, and internships.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达求职经历。")}
          <span class="en">Be able to describe job-hunting experiences orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解中国大学生的实习情况及意义。")}
          <span class="en">Understand the current state and significance of internships for Chinese college students.</span>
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
          <img src="{p64_photos_p}" style="width: 92%; max-height: 195px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.2px; margin-top: 6px;">
          <span>A {to_ruby("工厂")} (gōngchǎng)</span>
          <span>B {to_ruby("镜子")} (jìngzi)</span>
          <span>C {to_ruby("理发")} (lǐfà)</span>
          <span>D {to_ruby("面试")} (miànshì)</span>
          <span>E {to_ruby("短信")} (duǎnxìn)</span>
          <span>F {to_ruby("毕业生")} (bìyèshēng)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.3px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你以前实习过吗？是在哪儿实习的？")}</div>
          <div>(2) {to_ruby("你觉得面试的时候需要注意哪些方面？")}</div>
        </div>
      </div>

      <div class="page-footer">050</div>
    </div>
    """

def page_051_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第15课</span> • <span>我去应聘了</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("李文来到陈天中的学校，跟他边走边聊。")}<br>
        <span style="font-size: 10.6px; color: #718096;">Li Wen went to Chen Tianzhong's campus and chatted with him as they walked.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 15-1</div>
        <div class="listen-q">
          (1) {to_ruby("李文最近在忙什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("去公司应聘")}</div>
            <div>B {to_ruby("在公司实习")}</div>
            <div>C {to_ruby("准备期中考试")}</div>
            <div>D {to_ruby("为毕业做准备")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("很多单位招聘毕业生时，比较重视什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("身体情况")}</div>
            <div>B {to_ruby("学习成绩")}</div>
            <div>C {to_ruby("实习经历")}</div>
            <div>D {to_ruby("毕业的学校")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("李文，期中考试后就再也没见过你了，你这段时间在忙什么呢？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("我最近去一家医药公司应聘了，他们正在招聘实习生。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("你这么早就考虑实习了？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("现在很多单位在招聘毕业生时，都很重视有没有实习经历，所以我想提前去锻炼一下，积累一些经验。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("那现在有结果了吗？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("我还在等消息，希望能有好结果。")}</div>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 5px;">
            <img src="{p65_photo_p}" style="width: 100%; max-height: 110px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 3px;">{to_ruby("生词 New Words 15-2")}</div>
          {fmt_vocab_table(v_p65)}
        </div>
      </div>

      <div class="page-footer">051</div>
    </div>
    """

def page_052_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第15课 我去应聘了")}</div>
        <div class="hb-pinyin">Dì-15 Kè Wǒ Qù Yìngpìn Le</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("李文为什么现在就想去实习？")}<br>
          (2) {to_ruby("李文应聘成功了吗？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.98; font-size: 12.2px; background: #f8fafc; border-radius: 6px; padding: 8px 10px;">
          {to_ruby("陈天中很久没有……。他问李文这段时间……。李文说他最近去……，因为那家公司……。他觉得现在很多单位在……时，都很重视……，所以他想提前……，积累……。陈天中又问李文现在……。李文说他还在……，希望……。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 12px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">1. {to_ruby("固定格式“再也不/没……”")} Fixed Pattern "再也不/没……"</div>
        <div class="cr-desc">
          {to_ruby("固定格式“再也不”表示将来不会再发生某事，“再也没”表示从过去到现在一直没有再发生某事。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The fixed pattern "再也不" indicates that something will never happen again in the future, while "再也没" indicates that something has not happened again ever since then. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("期中考试后就再也没见过你了。")}<br>
          (2) {to_ruby("对不起，我以后再也不迟到了。")}<br>
          (3) {to_ruby("我出国以后就再也没给他打过电话。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 5px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.05;">
          <div>(1) A：{to_ruby("你和小王还有联系吗？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("毕业以后，")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(2) A：{to_ruby("你以后千万要注意保护好眼睛。")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("知道了，我以后")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(3) A：{to_ruby("你还常去太阳公园散步吗？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("搬家以后离公园太远了，")} <span class="blank" style="min-width: 180px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">052</div>
    </div>
    """

def page_053_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第15课</span> • <span>我去应聘了</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 12px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("在校园，陈天中和李文边走边聊。")}<br>
        <span style="font-size: 10.8px; color: #718096;">On campus, Chen Tianzhong and Li Wen chatted as they walked.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 15-3</div>
        <div class="listen-q">
          (1) {to_ruby("李文应聘时，第一步做的是什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("参加笔试")}</div>
            <div>B {to_ruby("参加面试")}</div>
            <div>C {to_ruby("在网上报名")}</div>
            <div>D {to_ruby("给负责人打电话")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("公司的笔试主要考什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("外语水平")}</div>
            <div>B {to_ruby("专业知识")}</div>
            <div>C {to_ruby("兴趣爱好")}</div>
            <div>D {to_ruby("对工作的想法")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.4;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("李文，你是怎么应聘的？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("我先在网上报名，填写个人信息，然后等公司通知我去参加笔试。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("笔试都考些什么？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("主要是一些专业知识。考完没多久，他们就让我去面试了。")}</div>
        </div>
        <div style="flex: 0.85; text-align: center;">
          <img src="{p67_photo_p}" style="width: 100%; max-height: 155px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("看来你笔试答得不错，那你面试得怎么样？")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("那天是由部门负责人来面试的，我有点儿紧张。他让我介绍了自己的学习经历、兴趣爱好和对工作的想法。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("听起来挺正式的。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("是啊，我觉得这次经历很有用。不论结果怎么样，对我以后找工作肯定有帮助。")}</div>
      </div>

      <div class="page-footer">053</div>
    </div>
    """

def page_054_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第15课 我去应聘了")}</div>
        <div class="hb-pinyin">Dì-15 Kè Wǒ Qù Yìngpìn Le</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 15-4")}</div>
        {fmt_vocab_table(v_p68, cols=2)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("李文面试的内容是什么？")}<br>
          (2) {to_ruby("李文觉得这次应聘经历怎么样？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">2. {to_ruby("介词“由”")} Preposition "由"</div>
        <div class="cr-desc">
          {to_ruby("本课的介词“由”用于引出动作的执行者。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The preposition "由" in this lesson is used to introduce the performer of an action. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("那天是由部门负责人来面试的，我有点儿紧张。")}<br>
          (2) {to_ruby("这个问题究竟由谁来负责解决？")}<br>
          (3) {to_ruby("这次活动是由他们公司来安排的。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.4px; margin-bottom: 4px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 2.0;">
          <div>(1) A：{to_ruby("这个工作是谁完成的？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B： <span class="blank" style="min-width: 220px;"></span>。</div>
          <div>(2) A：{to_ruby("这些节目是谁准备的？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B： <span class="blank" style="min-width: 220px;"></span>。</div>
          <div>(3) A：{to_ruby("这期交流活动是谁举办的？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B： <span class="blank" style="min-width: 220px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">054</div>
    </div>
    """

def page_055_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第15课</span> • <span>我去应聘了</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("课文 3 Text 3")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("在家里，李文收到了公司发来的短信。")}<br>
        <span style="font-size: 10.6px; color: #718096;">At home, Li Wen received a text message from the company.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 15-5</div>
        <div class="listen-q">
          (1) {to_ruby("李文收到的短信内容是什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("他通过面试了")}</div>
            <div>B {to_ruby("他周末得加班")}</div>
            <div>C {to_ruby("他明天要开始工作")}</div>
            <div>D {to_ruby("他下周工作任务多")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("李文做了什么准备？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("搬到了公司附近")}</div>
            <div>B {to_ruby("买了一个新手机")}</div>
            <div>C {to_ruby("买了一身新衣服")}</div>
            <div>D {to_ruby("去商场买礼物了")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body">
          <p class="prose-text">
            {to_ruby("一天下午，李文突然收到一条短信，说他通过了面试，让他下周一到公司实习。李文看到信息后，激动得把手机扔到床上，在屋子里跳了起来。")}
          </p>
          <p class="prose-text">
            {to_ruby("之后的几天，李文忙着做各种准备。为了给大家留个好印象，他去理发店把头发理了理，又去商店买了一身正式的衣服，还打算在镜子前把自我介绍练一练。")}
          </p>
          <p class="prose-text">
            {to_ruby("在他看来，这次实习是一个新的开始。他希望不仅能够运用专业知识完成任务，还能够积累更多经验，为将来找工作打下基础。")}
          </p>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 6px;">
            <img src="{p69_photo_p}" style="width: 100%; max-height: 145px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 3px;">{to_ruby("生词 New Words 15-6")}</div>
          {fmt_vocab_table(v_p69)}
        </div>
      </div>

      <div class="page-footer">055</div>
    </div>
    """

def page_056_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第15课 我去应聘了")}</div>
        <div class="hb-pinyin">Dì-15 Kè Wǒ Qù Yìngpìn Le</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("李文看到信息后做什么了？")}<br>
          (2) {to_ruby("李文是怎么看这次实习的？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.95; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 7px 10px;">
          {to_ruby("李文收到了一条短信，告诉他……，让他下周一……。他看到信息后，激动得……，在屋子里……。为了给大家……，他去理发店……，又去商店……，还打算在镜子前……。他觉得这次实习是……。他希望不仅能够……，还能够……，为将来找工作……。")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">3. {to_ruby("“把”字句“主语+把+宾语+动词（+一/了）+动词”")} "把" Sentence "Subject+把+Object+Verb(+一/了)+Verb"</div>
        <div class="cr-desc">
          {to_ruby("本“把”字句中，动词可以重叠成“VV”“V一V”或“V了V”的形式，表示动作进行的时间较短、程度较轻。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">In this "把" sentence, verbs can be reduplicated into forms such as "VV", "V一V", or "V了V", indicating that the action lasts for a relatively short duration and is performed with a mild degree of intensity. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("他去理发店把头发理了理。")}<br>
          (2) {to_ruby("你先把作业检查检查，然后再交给老师。")}<br>
          (3) {to_ruby("上课前，我把今天要学习的内容看了看。")}
        </div>
      </div>

      <div style="margin-top: 6px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.4px; margin-bottom: 4px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 2.0;">
          <div>(1) {to_ruby("我")} <span class="blank" style="min-width: 150px;"></span>，{to_ruby("也说出了自己的看法。（想）")}</div>
          <div>(2) {to_ruby("看到办公室有点儿脏，他打算")} <span class="blank" style="min-width: 150px;"></span>。（{to_ruby("扫")}）</div>
          <div>(3) {to_ruby("我建议你每次先")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("然后再开始写作业。（复习）")}</div>
        </div>
      </div>

      <div class="page-footer">056</div>
    </div>
    """

def page_057_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第15课</span> • <span>我去应聘了</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("实习的收获 The Benefits of an Internship")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 15-7</div>
        <div class="listen-q">
          (1) {to_ruby("根据课文，为什么很多大学生要去实习？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("想认识新朋友")}</div>
            <div>B {to_ruby("便于了解社会")}</div>
            <div>C {to_ruby("想减轻经济压力")}</div>
            <div>D {to_ruby("为了达到毕业要求")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("在实习中，学生们会有什么发现？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("工作比学习更简单")}</div>
            <div>B {to_ruby("书上的知识没有用")}</div>
            <div>C {to_ruby("学习时要注意细节")}</div>
            <div>D {to_ruby("有的问题要慢慢理解")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("在中国，很多大学生在毕业前都会去实习。实习的地方有公司、工厂，也有学校和医院。学生们通过实习，可以积累工作经验，熟悉工作内容和单位的管理规定，提前了解并适应社会。")}
          </p>
          <p class="prose-text">
            {to_ruby("在实习中，学生常常会发现，课堂上学到的知识和实际工作并不完全一样。例如：有些事情，在课本上学不如自己做一遍，因为只有在做的时候，才会发现有很多细节需要注意；还有一些问题，在书上找不到答案，只能通过日常工作慢慢理解。在这样的过程中，学生能够对学到的知识有更好的认识，也更清楚自己的职业发展方向。")}
          </p>
        </div>
        <div style="flex: 0.78; text-align: center;">
          <img src="{p71_photo_p}" style="width: 100%; max-height: 155px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 15-8")}</div>
        {fmt_vocab_table(v_p71, cols=2)}
      </div>

      <div class="page-footer">057</div>
    </div>
    """

def page_058_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第15课 我去应聘了")}</div>
        <div class="hb-pinyin">Dì-15 Kè Wǒ Qù Yìngpìn Le</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.72; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("通过实习，学生可以学到什么？")}<br>
          (2) {to_ruby("为什么说有些事情需要自己做一遍？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">4. {to_ruby("比较句“A不如B（+形容词）”")} Comparison Sentence "A不如B (+Adjective)"</div>
        <div class="cr-desc">
          {to_ruby("比较句“A不如B（+形容词）”表示A没有B好。如果句中有形容词，则表示A在某一方面的程度比B低。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The comparative structure "A不如B (+Adjective)" means that A is not as good as B. If there is an adjective in the sentence, it indicates that A possesses a lower degree of that specific quality than B. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("有些事情，在课本上学不如自己做一遍。")}<br>
          (2) {to_ruby("这家店不如那家店环境好。")}<br>
          (3) {to_ruby("我觉得坐公交不如坐地铁方便。")}
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 1.9;">
          <div>(1) {to_ruby("你多走走吧，坐车")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(2) {to_ruby("不知道怎么解决问题时，自己想")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(3) {to_ruby("我更愿意在家做饭，因为在外面吃饭")} <span class="blank" style="min-width: 180px;"></span>。</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("考虑")} &nbsp;&nbsp; B {to_ruby("笔试")} &nbsp;&nbsp; C {to_ruby("不论")} &nbsp;&nbsp; D {to_ruby("消息")} &nbsp;&nbsp; E {to_ruby("肯定")} &nbsp;&nbsp; F {to_ruby("负责人")}
        </div>
        <div class="fill-item">(1) {to_ruby("你这么努力，这次考试")} <span class="blank"></span> {to_ruby("能通过。")}</div>
        <div class="fill-item">(2) {to_ruby("您有什么问题，可以直接跟")} <span class="blank"></span> {to_ruby("联系。")}</div>
        <div class="fill-item">(3) <span class="blank"></span> {to_ruby("你同不同意，我都会按照计划去做。")}</div>
        <div class="fill-item">(4) {to_ruby("这件事比较重要，我需要再认真")} <span class="blank"></span> {to_ruby("一下。")}</div>
        <div class="fill-item">(5) {to_ruby("我们要先进行")} <span class="blank"></span>{to_ruby("，了解一下大家的专业能力。")}</div>
        <div class="fill-item">(6) {to_ruby("我已经等了好几天了，还是没有收到他的")} <span class="blank"></span>。</div>
      </div>

      <div class="page-footer">058</div>
    </div>
    """

def page_059_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第15课</span> • <span>我去应聘了</span>
      </div>

      <div class="ex-block">
        <div class="word-bank">
          A {to_ruby("能够")} &nbsp;&nbsp; B {to_ruby("理发")} &nbsp;&nbsp; C {to_ruby("答案")} &nbsp;&nbsp; D {to_ruby("工厂")} &nbsp;&nbsp; E {to_ruby("激动")} &nbsp;&nbsp; F {to_ruby("职业")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("你知道这道题的")} <span class="blank"></span> {to_ruby("吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("知道，我已经写在纸上了。")}</div>
        <div class="fill-item">(8) A：{to_ruby("听说你获得奖学金了？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，我")} <span class="blank"></span> {to_ruby("得昨天晚上都没睡好。")}</div>
        <div class="fill-item">(9) A：{to_ruby("你现在中文说得怎么样了？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我已经")} <span class="blank"></span> {to_ruby("和中国朋友进行简单交流了。")}</div>
        <div class="fill-item">(10) A：{to_ruby("下午我去")} <span class="blank"></span>{to_ruby("，你想跟我一起去吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好啊，我最近头发有点儿长了，正好下午有时间。")}</div>
        <div class="fill-item">(11) A：{to_ruby("你对自己的")} <span class="blank"></span> {to_ruby("发展有什么打算？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我希望先去大公司工作，积累一些经验，然后自己开一家公司。")}</div>
        <div class="fill-item">(12) A：{to_ruby("听说你哥哥换工作了，他现在在哪儿工作？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("他现在在一家")} <span class="blank"></span> {to_ruby("工作，主要负责检查产品的质量。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 6px;">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 4px 12px; font-size: 11.4px; line-height: 1.5;">
          A {to_ruby("面试结束后")} &nbsp;&nbsp; B {to_ruby("练习介绍自己的学习经历")} &nbsp;&nbsp; C {to_ruby("不仅让他了解了应聘的过程")} &nbsp;&nbsp; D {to_ruby("他在网上看到了几条招聘信息")}
        </div>
        <div style="font-size: 11.6px; line-height: 1.8; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("王明是一名大三学生，最近正在找实习机会。")} <span class="blank"></span>{to_ruby("，选了一家自己感兴趣的单位报名。为了顺利通过面试，他提前准备了很多内容，比如了解公司的情况，")} <span class="blank"></span>{to_ruby("。面试那天，他刚开始有点儿紧张，不过慢慢放松了一些。")} <span class="blank"></span>{to_ruby("，他觉得自己的表现没有那么好。虽然最后没有通过面试，但是他认为这次应聘的经历很有用，")} <span class="blank"></span>{to_ruby("，也让他在交流方面更有信心（xìnxīn, confidence）了。")}
        </div>
      </div>

      <div class="ex-block" style="margin-top: 6px;">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 4px 0;">
          <img src="{p73_photos_p}" style="width: 92%; max-height: 115px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="font-size: 12px; padding-left: 8px;">(1) {to_ruby("扔：")} <span class="blank" style="min-width: 360px;"></span></div>
      </div>

      <div class="page-footer">059</div>
    </div>
    """

def page_060_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第15课 我去应聘了")}</div>
        <div class="hb-pinyin">Dì-15 Kè Wǒ Qù Yìngpìn Le</div>
      </div>

      <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.0; margin-bottom: 12px;">
        <div>(2) {to_ruby("答案：")} <span class="blank" style="min-width: 360px;"></span></div>
        <div>(3) {to_ruby("激动：")} <span class="blank" style="min-width: 360px;"></span></div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 12px; line-height: 1.72; color: #374151; margin-bottom: 14px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("角色扮演 Role-Play")}</div>
        <div style="margin-bottom: 10px; padding-left: 8px;">
          {to_ruby("两人一组，一人扮演面试官，一人扮演应聘者，模拟面试的过程。面试官可以询问应聘者的学习经历，了解其能力和想法；应聘者可以介绍自己的基本情况，说明应聘的原因，并谈谈自己的优缺点。")}<br>
          <span style="color: #718096; font-size: 10.8px;">Work in pairs to simulate a job interview. One person plays the interviewer and the other plays the interviewee. The interviewer can ask the interviewee about their educational background to understand their abilities and aspirations. The interviewee can introduce themselves, explain their reasons for applying, and talk about their strengths and weaknesses.</span>
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("写作 Writing")}</div>
        <div style="padding-left: 8px;">
          {to_ruby("你的一个朋友要去一家国际公司应聘。请你根据上面表演的内容，给他/她写一份应聘建议清单，不少于140字。")}<br>
          <span style="color: #718096; font-size: 10.8px;">One of your friends is going to apply for a job at an international company. Please write a list of job application tips for him/her based on the role-play above. It should be at least 140 characters.</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语的彩蛋</span>
        <span>{to_ruby("小语的彩蛋 Xiaoyu's Bonus Content 15-1")}</span>
      </div>

      <div style="text-align: center; margin-top: 8px;">
        <img src="{p74_bonus_p}" style="width: 78%; max-height: 225px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        <div style="font-size: 12px; font-weight: bold; color: #1b5e20; margin-top: 6px;">
          {to_ruby("走出校园之前：中国大学生如何找工作")}
        </div>
        <div style="font-size: 11px; color: #718096;">
          Before Graduation: How Chinese University Students Find Their First Jobs
        </div>
      </div>

      <div class="page-footer">060</div>
    </div>
    """

def page_061_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第15课</span> • <span>我去应聘了</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.2px; line-height: 1.75; color: #2d3748; margin-bottom: 10px;">
        <p style="margin: 0 0 6px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于实习的话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11px; line-height: 1.45;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of internships? Please reflect on these questions and complete the table below:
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
              {to_ruby("能使用本课“单位、经历、部门、负责人”等词语，谈论实习的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “单位”, “经历”, “部门”, and “负责人”, to discuss the topic of internships.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“再也不/没……”“由”“主语+把+宾语+动词（+一/了）+动词”“A不如B（+形容词）”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “再也不/没……”, “由”, “Subject+把+Object+Verb(+一/了)+Verb”, and “A不如B (+Adjective)”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能交流应聘、面试等信息。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to discuss information about job applications and interviews.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能表达个人的求职经历。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to describe your job-hunting experiences.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">061</div>
    </div>
    """

def build_lesson_15():
    pages_html = [
        page_050_html(),
        page_051_html(),
        page_052_html(),
        page_053_html(),
        page_054_html(),
        page_055_html(),
        page_056_html(),
        page_057_html(),
        page_058_html(),
        page_059_html(),
        page_060_html(),
        page_061_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 15 (Pages 64 to 75)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_15_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_15_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 12 pages (Lesson 15)...")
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
            pix.save(os.path.join(WORK_DIR, f"lesson15_page_{i+1:02d}.png"))
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_15()
