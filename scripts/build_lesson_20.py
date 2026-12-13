# -*- coding: utf-8 -*-
"""
Generate complete 13-page PDF for HSK 4B - Lesson 20 (Pages 125 to 137 / Textbook 111 to 123)
with full typography Ruby Pinyin annotations and 100% exact 1-to-1 textbook page alignment.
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
    "看不完也读不完": [("看", "kàn"), ("不", "bu"), ("完", "wán"), ("也", "yě"), ("读", "dú"), ("不", "bu"), ("完", "wán")],
    "看也看不完": [("看", "kàn"), ("也", "yě"), ("看", "kàn"), ("不", "bu"), ("完", "wán")],
    "读也读不完": [("读", "dú"), ("也", "yě"), ("读", "dú"), ("不", "bu"), ("完", "wán")],
    "读万卷书": [("读", "dú"), ("万", "wàn"), ("卷", "juàn"), ("书", "shū")],
    "行万里路": [("行", "xíng"), ("万", "wàn"), ("里", "lǐ"), ("路", "lù")],
    "老舍": [("老", "lǎo"), ("舍", "shě")],
    "杭州": [("杭", "háng"), ("州", "zhōu")],
    "西湖": [("西", "xī"), ("湖", "hú")],
    "苏州": [("苏", "sū"), ("州", "zhōu")],
    "苏州园林": [("苏", "sū"), ("州", "zhōu"), ("园", "yuán"), ("林", "lín")],
    "西双版纳": [("西", "xī"), ("双", "shuāng"), ("版", "bǎn"), ("纳", "nà")],
    "唐诗": [("唐", "táng"), ("诗", "shī")],
    "唐装": [("唐", "táng"), ("装", "zhuāng")],
    "泼水节": [("泼", "pō"), ("水", "shuǐ"), ("节", "jié")],
    "中华文明": [("中", "zhōng"), ("华", "huá"), ("文", "wén"), ("明", "míng")],
    "万里长城": [("万", "wàn"), ("里", "lǐ"), ("长", "cháng"), ("城", "chéng")],
    "良渚古城遗址": [("良", "liáng"), ("渚", "zhǔ"), ("古", "gǔ"), ("城", "chéng"), ("遗", "yí"), ("址", "zhǐ")],
    "咱们得去": [("咱", "zán"), ("们", "men"), ("得", "děi"), ("去", "qù")],
    "得好好": [("得", "děi"), ("好", "hǎo"), ("好", "hǎo")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "说得真": [("说", "shuō"), ("得", "de"), ("真", "zhēn")],
    "流利地说": [("流", "liú"), ("利", "lì"), ("地", "de"), ("说", "shuō")],
    "目的地": [("目", "mù"), ("的", "dì"), ("地", "dì")],
    "节省": [("节", "jié"), ("省", "shěng")],
    "就当是": [("就", "jiù"), ("当", "dàng"), ("是", "shì")],
    "便宜": [("便", "pián"), ("宜", "yi")],
    "百分之": [("百", "bǎi"), ("分", "fēn"), ("之", "zhī")],
    "干点儿": [("干", "gàn"), ("点", "diǎn"), ("儿", "r")],
    "早点儿": [("早", "zǎo"), ("点", "diǎn"), ("儿", "r")],
    "差点儿": [("差", "chà"), ("点", "diǎn"), ("儿", "r")],
    "点儿": [("点", "diǎn"), ("儿", "r")],
    "这儿": [("这", "zhè"), ("儿", "r")],
    "哪儿": [("哪", "nǎ"), ("儿", "r")],
    "少": [("少", "shǎo")],
    "少数": [("少", "shǎo"), ("数", "shù")],
    "重新": [("重", "chóng"), ("新", "xīn")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "窗户": [("窗", "chuāng"), ("户", "hu")],
    "烦恼": [("烦", "fán"), ("恼", "nǎo")],
    "红包": [("红", "hóng"), ("包", "bāo")],
    "转机": [("转", "zhuǎn"), ("机", "jī")],
    "排队": [("排", "pái"), ("队", "duì")],
    "导游": [("导", "dǎo"), ("游", "yóu")],
    "大巴": [("大", "dà"), ("巴", "bā")],
    "动车": [("动", "dòng"), ("车", "chē")],
    "车速": [("车", "chē"), ("速", "sù")],
    "堵车": [("堵", "dǔ"), ("车", "chē")],
    "安检": [("安", "ān"), ("检", "jiǎn")],
    "登机": [("登", "dēng"), ("机", "jī")],
    "值机": [("值", "zhí"), ("机", "jī")],
    "难道": [("难", "nán"), ("道", "dào")],
    "只能": [("只", "zhǐ"), ("能", "néng")],
    "只通过": [("只", "zhǐ"), ("通", "tōng"), ("过", "guò")],
    "只穿": [("只", "zhǐ"), ("穿", "chuān")],
    "不只是": [("不", "bù"), ("只", "zhǐ"), ("是", "shì")],
    "长": [("长", "cháng")],
    "不长": [("不", "bù"), ("长", "cháng")],
    "好计划": [("好", "hǎo"), ("计", "jì"), ("划", "huà")],
    "好几遍": [("好", "hǎo"), ("几", "jǐ"), ("遍", "biàn")],
    "好": [("好", "hǎo")],
    "还": [("还", "hái")],
    "都": [("都", "dōu")],
    "和": [("和", "hé")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "着": [("着", "zhe")],
    "等着": [("等", "děng"), ("着", "zhe")],
    "站着": [("站", "zhàn"), ("着", "zhe")],
    "什么": [("什", "shén"), ("么", "me")],
    "怎么": [("怎", "zěn"), ("么", "me")],
    "这么": [("这", "zhè"), ("么", "me")],
    "他们": [("他", "tā"), ("们", "men")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "人们": [("人", "rén"), ("们", "men")],
    "旅游": [("旅", "lǚ"), ("游", "yóu")],
    "旅客": [("旅", "lǚ"), ("客", "kè")],
    "一趟": [("一", "yí"), ("趟", "tàng")],
    "一直": [("一", "yì"), ("直", "zhí")],
    "一般": [("一", "yì"), ("般", "bān")],
    "一半": [("一", "yí"), ("半", "bàn")],
    "一本": [("一", "yì"), ("本", "běn")],
    "一件": [("一", "yí"), ("件", "jiàn")],
    "一杯": [("一", "yì"), ("杯", "bēi")],
    "一列": [("一", "yí"), ("列", "liè")],
    "一万": [("一", "yí"), ("万", "wàn")],
    "一人": [("一", "yì"), ("人", "rén")],
    "一样": [("一", "yí"), ("样", "yàng")],
    "一个": [("一", "yí"), ("个", "gè")],
    "一天": [("一", "yì"), ("天", "tiān")],
    "一直": [("一", "yì"), ("直", "zhí")],
    "说说话": [("说", "shuō"), ("说", "shuo"), ("话", "huà")],
    "玩玩": [("玩", "wán"), ("玩", "wan")],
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

# Asset paths for Lesson 20
p125_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p125_photos.png")).replace("\\", "/")
p126_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p126_photo.png")).replace("\\", "/")
p129_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p129_photo.png")).replace("\\", "/")
p131_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p131_photo.png")).replace("\\", "/")
p133_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p133_photo.png")).replace("\\", "/")
p136_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p136_photos.png")).replace("\\", "/")
p136_bonus_p = os.path.abspath(os.path.join(CROPS_DIR, "p136_bonus.png")).replace("\\", "/")

# Exact Vocab lists matching textbook pages
v_p127 = [
    ("①", "堵车", "dǔchē", "v.", "be in a traffic jam"),
    ("②", "乘", "chéng", "v.", "ride; take"),
    ("③", "难道", "nándào", "adv.", "used to reinforce a rhetorical question or show a conjecture"),
    ("④", "无", "wú", "v.", "not have"),
    ("⑤", "动车", "dòngchē", "n.", "bullet train"),
    ("⑥", "车速", "chēsù", "n.", "speed of a vehicle"),
    ("⑦", "列", "liè", "m.", "used of a line/row of things"),
    ("⑧", "晚餐", "wǎncān", "n.", "dinner"),
    ("⑨", "夜", "yè", "n./m.", "night"),
    ("⑩", "大巴", "dàbā", "n.", "bus"),
]

v_p127_pn = [
    ("①", "杭州", "Hángzhōu", "", "Hangzhou"),
    ("②", "西湖", "Xī Hú", "", "West Lake"),
    ("③", "苏州", "Sūzhōu", "", "Suzhou"),
    ("④", "苏州园林", "Sūzhōu Yuánlín", "", "Gardens of Suzhou"),
]

v_p129 = [
    ("⑪", "安检", "ānjiǎn", "v.", "do a security check"),
    ("⑫", "登机", "dēngjī", "v.", "board a plane"),
    ("⑬", "小说", "xiǎoshuō", "n.", "novel"),
    ("⑭", "航班", "hángbān", "n.", "scheduled flight"),
    ("⑮", "值机", "zhíjī", "v.", "check in"),
    ("⑯", "旅客", "lǚkè", "n.", "traveler"),
    ("⑰", "牌", "pái", "n.", "board"),
    ("⑱", "靠", "kào", "v.", "stand by the side of; lean against"),
    ("⑲", "窗户", "chuānghu", "n.", "window"),
    ("⑳", "转机", "zhuǎnjī", "v.", "transfer (to another plane)"),
]

v_p129_pn = [
    ("⑤", "老舍", "Lǎoshě", "", "Laoshe"),
    ("⑥", "唐诗", "Tángshī", "", "Tang poetry"),
    ("⑦", "泼水节", "Pōshuǐjié", "", "Water-Splashing Festival"),
    ("⑧", "西双版纳", "Xīshuāngbǎnnà", "", "Xishuangbanna"),
]

v_p131 = [
    ("㉑", "从中", "cóngzhōng", "adv.", "out of"),
    ("㉒", "总结", "zǒngjié", "v.", "sum up"),
    ("㉓", "道路", "dàolù", "n.", "road"),
    ("㉔", "特点", "tèdiǎn", "n.", "characteristic"),
    ("㉕", "所有", "suǒyǒu", "adj.", "all"),
    ("㉖", "意见", "yìjiàn", "n.", "differing opinion; opinion"),
    ("㉗", "细", "xì", "adj.", "in great detail; thin"),
    ("㉘", "烦恼", "fánnǎo", "adj.", "annoyed"),
    ("㉙", "百分之", "bǎi fēn zhī", "", "percent"),
    ("㉚", "节省", "jiéshěng", "v.", "save"),
    ("㉛", "当", "dàng", "v.", "take for"),
    ("㉜", "红包", "hóngbāo", "n.", "red envelope"),
]

v_p134 = [
    ("㉝", "卷", "juàn", "m.", "volume"),
    ("㉞", "里", "lǐ", "m.", "li (a unit of length)"),
    ("㉟", "要是", "yàoshi", "conj.", "if"),
    ("㊱", "少数", "shǎoshù", "n.", "minority"),
    ("㊲", "民族", "mínzú", "n.", "ethnic group"),
    ("㊳", "导游", "dǎoyóu", "n./v.", "tour guide; conduct a sightseeing tour"),
    ("㊴", "解释", "jiěshì", "v.", "explain"),
    ("㊵", "泼", "pō", "v.", "splash"),
    ("㊶", "流利", "liúlì", "adj.", "fluent"),
]

v_p134_pn = [
    ("⑨", "唐装", "Tángzhuāng", "", "Tang suit (a type of traditional Chinese garment)"),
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

  .dialogue-turn { margin-bottom: 4.5px; line-height: 2.0; font-size: 12.4px; }
  .d-role { font-weight: bold; color: #2e7d32; margin-right: 4px; display: inline-block; }

  .prose-text {
    line-height: 2.04;
    font-size: 12.5px;
    text-indent: 2em;
    margin-bottom: 4px;
  }

  .vocab-box {
    background: #fdfbf7;
    border: 1px solid #f0e6d2;
    border-radius: 6px;
    padding: 6px 10px;
    margin-bottom: 8px;
  }
  .vocab-table { width: 100%; border-collapse: collapse; font-size: 10.6px; line-height: 1.26; }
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

  .ex-block { margin-bottom: 7px; }
  .ex-num { font-weight: bold; color: #2e7d32; margin-bottom: 3px; font-size: 12.2px; }
  .word-bank {
    background: #f0fdf4;
    border: 1px dashed #86efac;
    padding: 4px 10px;
    border-radius: 6px;
    margin: 3px 0 5px 0;
    text-align: center;
    font-size: 11.8px;
    color: #166534;
  }
  .fill-item { margin: 3px 0; line-height: 1.8; font-size: 11.6px; }
  .blank {
    display: inline-block;
    border-bottom: 1px solid #1a202c;
    min-width: 58px;
    height: 15px;
    margin: 0 3px;
    vertical-align: bottom;
  }

  .sum-table { width: 100%; border-collapse: collapse; font-size: 11.5px; margin-top: 10px; }
  .sum-table th { background: #e8f5e9; color: #1b5e20; border: 1px solid #c8e6c9; padding: 8px 6px; text-align: center; }
  .sum-table td { border: 1px solid #e0e0e0; padding: 8px 8px; vertical-align: middle; }
  .st-content { width: 55%; font-size: 11.5px; line-height: 1.5; }
  .st-opt { width: 15%; text-align: center; color: #4a5568; }
"""

def page_111_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 20</div>
        <div class="lb-title-zh">{to_ruby("看不完也读不完")}</div>
        <div class="lb-title-en">So much to see, so much to read</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流关于读书与旅行的话题。")}
          <span class="en">Be able to understand and discuss topics related to reading and travel.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达某一景点的特色。")}
          <span class="en">Be able to describe the characteristics of a scenic spot orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解如何在中国旅行，体验中国文化。")}
          <span class="en">Understand how to travel in China and experience Chinese culture.</span>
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
          <img src="{p125_photos_p}" style="width: 92%; max-height: 195px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.2px; margin-top: 6px;">
          <span>A {to_ruby("道路")} (dàolù)</span>
          <span>B {to_ruby("堵车")} (dǔchē)</span>
          <span>C {to_ruby("导游")} (dǎoyóu)</span>
          <span>D {to_ruby("安检")} (ānjiǎn)</span>
          <span>E {to_ruby("航班")} (hángbān)</span>
          <span>F {to_ruby("窗户")} (chuānghu)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.3px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你喜欢旅行吗？如果喜欢，你喜欢去看自然景色还是去历史文化景点？")}</div>
          <div>(2) {to_ruby("旅行时，你一般会坐火车还是坐飞机？为什么？")}</div>
        </div>
      </div>

      <div class="page-footer">111</div>
    </div>
    """

def page_112_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第20课</span> • <span>看不完也读不完</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 12px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("白家月、安妮和陈天中坐动车去杭州、苏州游玩。")}<br>
        <span style="font-size: 10.8px; color: #718096;">Bai Jiayue, Annie, and Chen Tianzhong took a bullet train to visit Hangzhou and Suzhou.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 20-1</div>
        <div class="listen-q">
          (1) {to_ruby("如果安妮没有坐上车，白家月有什么建议？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("明天再去")}</div>
            <div>B {to_ruby("改坐飞机")}</div>
            <div>C {to_ruby("坐下一趟车")}</div>
            <div>D {to_ruby("买张无座票")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("安妮为什么建议下车后就去西湖？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("西湖离得近")}</div>
            <div>B {to_ruby("去西湖方便")}</div>
            <div>C {to_ruby("西湖不要门票")}</div>
            <div>D {to_ruby("晚上西湖更好看")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.2;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("终于上车了，刚刚路上堵车，差点儿晚了。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("没关系，晚了就改乘下一趟。天中，你坐哪儿？看你一直不坐下，我还在想，难道你买的是无座票吗？")}</div>
        </div>
        <div style="flex: 1.05; text-align: center; display: flex; align-items: center;">
          <img src="{p126_photo_p}" style="width: 100%; max-height: 205px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("我的座位就在前边，我想先站这儿跟你们说说话。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("动车车速也挺快啊！对了，这列车晚上七点多到杭州，咱们在车上吃晚餐，到站后就先去西湖吧，夜里的西湖更美。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("好！后天我们坐大巴去苏州，看苏州园林。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("嗯。中国太大了！真是看也看不完啊。")}</div>
      </div>

      <div class="page-footer">112</div>
    </div>
    """

def page_113_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 20-2")}</div>
        {fmt_vocab_table(v_p127, cols=1)}
        <div style="margin-top: 4px; padding-top: 3px; border-top: 1px dashed #e2e8f0;">
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.4px; margin-bottom: 2px;">{to_ruby("专有名词 Proper Nouns")}</div>
          {fmt_vocab_table(v_p127_pn, cols=2)}
        </div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("上车后，陈天中为什么没有直接坐到自己的座位上？")}<br>
          (2) {to_ruby("安妮都有哪些安排？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.95; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 7px 10px;">
          {to_ruby("安妮、白家月和陈天中坐动车去旅行。由于路上堵车，安妮……。白家月说，晚了……。接着，白家月问陈天中……，难道买的是……吗？陈天中说他的座位……，他想先站着跟大家……。安妮说这列车……到……，建议在车上……，到站后就……，夜里的……。陈天中说，后天坐大巴……，……。白家月说，中国……，真是……。")}
        </div>
      </div>

      <div class="page-footer">113</div>
    </div>
    """

def page_114_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第20课</span> • <span>看不完也读不完</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">1. {to_ruby("语气副词“难道”")} Adverb of Mood "难道"</div>
        <div class="cr-desc">
          {to_ruby("语气副词“难道”可表示揣测的语气，也可用在反问句“难道……吗？”中，强化否定或肯定的语气。如果是肯定形式，表达的是否定；如果是否定形式，表达的则是肯定。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The adverb of mood "难道" can express speculation, or be used in the rhetorical question pattern "难道……吗？" to strengthen an affirmative or negative tone. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("难道你买的是无座票吗？")}<br>
          (2) {to_ruby("车快开了他还没到，难道他不去了？")}<br>
          (3) {to_ruby("难道我们不应该保护环境吗？")}
        </div>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.4px; margin-bottom: 4px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 1.98;">
          <div>(1) A：{to_ruby("你应该向她道歉。")} &nbsp;&nbsp; B：{to_ruby("为什么要道歉？")} <span class="blank" style="min-width: 150px;"></span>？</div>
          <div>(2) A：{to_ruby("这个东西不是你的。")} &nbsp;&nbsp; B： <span class="blank" style="min-width: 140px;"></span>？{to_ruby("它就是我的。")}</div>
          <div>(3) A：{to_ruby("他为什么不在？")} &nbsp;&nbsp; B：{to_ruby("对，")} <span class="blank" style="min-width: 180px;"></span>？</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 5px; font-style: italic;">
        {to_ruby("在机场，李文和白家月、安妮、陈天中安检后准备登机去西双版纳，他们先在西安转机。")}<br>
        <span style="font-size: 10.6px; color: #718096;">At the airport, after going through security, Li Wen, Bai Jiayue, Annie, and Chen Tianzhong were preparing to board their flight to Xishuangbanna, with a layover in Xi'an.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 20-3</div>
        <div class="listen-q">
          (1) {to_ruby("安检完后，白家月、陈天中和安妮都在干什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("看书")}</div>
            <div>B {to_ruby("买东西")}</div>
            <div>C {to_ruby("看电影")}</div>
            <div>D {to_ruby("听中文歌")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("他们这次去西双版纳要做什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("吃美食")}</div>
            <div>B {to_ruby("听演唱会")}</div>
            <div>C {to_ruby("参加比赛")}</div>
            <div>D {to_ruby("感受泼水节")}</div>
          </div>
        </div>
      </div>

      <div class="page-footer">114</div>
    </div>
    """

def page_115_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="text-container" style="margin-bottom: 2px;">
        <div class="text-body" style="flex: 1.02;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("安检完就等着登机了。你们在看什么？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("我在读老舍的小说。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("我读的是一本中国历史书。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("我读唐诗呢。几千年的中国文化，真是读也读不完。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("谁说不是呢？不过，现在咱们得去排队，航班的值机员在叫大家登机呢——")}</div>
          <div class="dialogue-turn" style="color: #4a5568; font-style: italic;">
            <span class="d-role">（{to_ruby("值机员的话")}）</span>{to_ruby("去西安的旅客开始登机，请拿好登机牌按顺序排队。")}
          </div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("终于上来了，我的座位靠窗户。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("我在最外边。这么多人，是不是跟咱们一样，都是去感受泼水节的啊？")}</div>
        </div>

        <div class="text-sidebar" style="flex: 1.15;">
          <div style="text-align: center; margin-bottom: 5px;">
            <img src="{p129_photo_p}" style="width: 100%; max-height: 120px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.4px; margin-bottom: 2px;">{to_ruby("生词 New Words 20-4")}</div>
          {fmt_vocab_table(v_p129)}
          <div style="margin-top: 3px; padding-top: 3px; border-top: 1px dashed #e2e8f0;">
            <div style="font-weight: bold; color: #2e7d32; font-size: 10.8px; margin-bottom: 1px;">{to_ruby("专有名词 Proper Nouns")}</div>
            {fmt_vocab_table(v_p129_pn)}
          </div>
        </div>
      </div>

      <div style="margin-top: 2px;">
        <div class="dialogue-turn"><span class="d-role">{to_ruby("李文：")}</span>{to_ruby("应该不是。很多人的目的地是西安，你别忘了，咱们是在西安转机，然后再飞西双版纳。")}</div>
      </div>

      <div class="page-footer">115</div>
    </div>
    """

def page_116_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第20课</span> • <span>看不完也读不完</span>
      </div>

      <div style="font-size: 12px; line-height: 1.72; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("安妮为什么觉得中国文化读也读不完？")}<br>
          (2) {to_ruby("李文他们的目的地是西安吗？为什么？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">2. {to_ruby("反问句：由疑问代词构成的反问句")} Rhetorical Questions with Interrogative Pronouns</div>
        <div class="cr-desc">
          {to_ruby("由疑问代词“谁、什么、怎么、哪里、为什么”等构成的反问句，有强化语气的作用。如果是肯定形式，表达的是否定义；如果是否定形式，表达的则是肯定义。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">Rhetorical questions formed with interrogative pronouns such as “谁”, “什么”, “怎么”, “哪里”, and “为什么” strengthen the tone. An affirmative form conveys a negative meaning, while a negative form conveys an affirmative meaning. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("谁说不是呢？")}<br>
          (2) {to_ruby("这里离苏州这么近，我们为什么不去苏州玩玩呢？")}<br>
          (3) {to_ruby("我们连手机都没有，怎么能查到这些信息啊？")}
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.9;">
          <div>(1) A：{to_ruby("你看看，是不是出错了？")} &nbsp;&nbsp; B：{to_ruby("我已经检查好几遍了，")} <span class="blank" style="min-width: 140px;"></span>？</div>
          <div>(2) A：{to_ruby("你头发也不长，别理发了。")} &nbsp;&nbsp; B： <span class="blank" style="min-width: 180px;"></span>？</div>
          <div>(3) A： <span class="blank" style="min-width: 150px;"></span>？{to_ruby("这片树林里有熊，你们不能去！")} &nbsp; B：{to_ruby("没关系，我们会非常小心的。")}</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("旅行经验谈 Travel Experiences")}</span>
      </div>

      <div class="listen-box" style="margin-bottom: 4px;">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 20-5</div>
        <div class="listen-q">
          (1) {to_ruby("白家月、安妮和陈天中想通过旅行：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("放松心情")}</div>
            <div>B {to_ruby("交到朋友")}</div>
            <div>C {to_ruby("了解中国")}</div>
            <div>D {to_ruby("积累知识")}</div>
          </div>
        </div>
      </div>

      <div class="page-footer">116</div>
    </div>
    """

def page_117_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="listen-box" style="margin-bottom: 6px;">
        <div class="listen-q">
          (2) {to_ruby("白家月、安妮和陈天中的旅行经验首先是：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("提前订好酒店")}</div>
            <div>B {to_ruby("做好旅行计划")}</div>
            <div>C {to_ruby("提前订好门票")}</div>
            <div>D {to_ruby("仔细检查行李")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 2px;">
        <div class="text-body" style="flex: 1.45;">
          <p class="prose-text">
            {to_ruby("来中国留学后，白家月、安妮和陈天中常外出旅行，从中了解中国。他们还总结出几点旅行经验：")}
          </p>
          <p class="prose-text">
            {to_ruby("第一，好计划是成功的一半。旅行前，要了解目的地天气、道路交通特点等，安排好每天的活动，保证所有人对计划都没意见。准备越细，烦恼越少。")}
          </p>
        </div>
        <div style="flex: 0.78; text-align: center;">
          <img src="{p131_photo_p}" style="width: 100%; max-height: 115px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-bottom: 6px;">
        <p class="prose-text">
          {to_ruby("第二，节假日早点儿订机票、酒店和各种门票，否则很难订到。")}
        </p>
        <p class="prose-text">
          {to_ruby("第三，转机会比直飞更便宜。此次去西双版纳，在西安转机，机票价格比直飞便宜了百分之四十多。虽然有些累，但累就累点儿吧，花更少的钱去看更多的地方，很值得，节省下来的钱就当是给自己的大“红包”了。")}
        </p>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 2px;">{to_ruby("生词 New Words 20-6")}</div>
        {fmt_vocab_table(v_p131, cols=2)}
      </div>

      <div class="page-footer">117</div>
    </div>
    """

def page_118_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第20课</span> • <span>看不完也读不完</span>
      </div>

      <div style="font-size: 12px; line-height: 1.72; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 4px;">
          (1) {to_ruby("为什么节假日要早点儿订机票？")}<br>
          (2) {to_ruby("为什么他们觉得转机虽然累，但值得？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.88; font-size: 11.8px; background: #f8fafc; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("来中国留学后，白家月、安妮和陈天中常……，从中……。他们还总结出几点……：第一，好计划是……。旅行前，要了解目的地天气、……等，安排好……，保证所有人对计划……。准备越细，……。第二，节假日早点儿……、酒店和各种门票，否则……。第三，转机会……更便宜。此次去……，在……，机票价格比直飞便宜了……。虽然有些累，但……，花更少的钱去……，很值得，节省下来的钱就当是……。")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">3. {to_ruby("固定格式“×就×（点儿）吧”")} Fixed Pattern "×就×（点儿）吧"</div>
        <div class="cr-desc">
          {to_ruby("固定格式“×就×（点儿）吧”表示妥协、让步，意思是差不多就可以了。常用在口语中。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The fixed pattern "×就×（点儿）吧" indicates compromise or concession, meaning that one reluctantly accepts the situation as it is. It is commonly used in spoken Chinese. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("累就累点儿吧，花更少的钱去看更多的地方，很值得。")}<br>
          (2) {to_ruby("我租的房子离公司有些远，我想，远就远吧，至少房租便宜。")}<br>
          (3) {to_ruby("慢就慢点儿吧，安全最重要。")}
        </div>
      </div>

      <div>
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.92;">
          <div>(1) {to_ruby("别着急，下班时间路上车多，")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("至少能")} <span class="blank" style="min-width: 100px;"></span>。（{to_ruby("堵车")}）</div>
          <div>(2) <span class="blank" style="min-width: 150px;"></span> {to_ruby("都要在这周末前完成，")} <span class="blank" style="min-width: 120px;"></span> {to_ruby("换来下个星期的休假。（所有）")}</div>
          <div>(3) {to_ruby("他对这件事")} <span class="blank" style="min-width: 130px;"></span>，{to_ruby("我们觉得这是大家共同的决定，")} <span class="blank" style="min-width: 110px;"></span>。（{to_ruby("意见")}）</div>
        </div>
      </div>

      <div class="page-footer">118</div>
    </div>
    """

def page_119_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("读万卷书，行万里路 Reading Broadens the Mind; Traveling Expands One's Horizons")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 20-7</div>
        <div class="listen-q">
          (1) {to_ruby("“读万卷书，行万里路”的意思是：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("既学习也运动")}</div>
            <div>B {to_ruby("边看书边走路")}</div>
            <div>C {to_ruby("读一万本书，走一万里路")}</div>
            <div>D {to_ruby("既读书学习，也外出看世界")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("根据课文，旅行除了能看自然景色外，还能：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("吃美食")}</div>
            <div>B {to_ruby("认识朋友")}</div>
            <div>C {to_ruby("了解历史文化")}</div>
            <div>D {to_ruby("了解旅行过程")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.38;">
          <p class="prose-text">
            {to_ruby("王一飞常对她的学生说：“读万卷书，行万里路。你们要是想多了解中国，就不能只通过读书，还要多出门旅行，否则只能认识课本里的中国。”")}
          </p>
        </div>
        <div style="flex: 0.85; text-align: center;">
          <img src="{p133_photo_p}" style="width: 100%; max-height: 145px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <p class="prose-text">
          {to_ruby("旅行，不仅能看到自然美景，还能近距离感受不同的历史文化。比如，白家月等人想了解少数民族泼水节，就去了西双版纳。泼水节上，导游向他们解释说，被泼的水越多，新的一年就会越健康、幸福。安妮喜欢唐诗，就来到了西安，在那里遇到身穿唐装的“对诗人”，对诗人说上句，游客就能流利地说出下句。安妮觉得在西安，唐诗活了。")}
        </p>
        <p class="prose-text">
          {to_ruby("虽然已经去了很多地方，但是白家月他们觉得还不够。他们也认为，美丽中国，不只是在书中，更是在脚下。")}
        </p>
      </div>

      <div style="background: #f0fdf4; border: 1px dashed #86efac; border-radius: 6px; padding: 7px 11px; font-size: 11.4px; color: #2d3748; line-height: 1.55;">
        💡 <strong style="color: #1b5e20;">{to_ruby("小语助力 Xiaoyu's Tip：")}</strong>
        {to_ruby("“对诗”是指一人吟诵诗句，其他人进行应对，一般在两人或多人之间进行。互相对诗的人就叫“对诗人”。")}<br>
        <span style="color: #718096; font-size: 10.4px;">“Poetry matching” refers to a literary activity where one person recites a line of poetry and others respond with corresponding verses, usually involving two or more people. Those who engage in this activity are known as “poetry matchers”.</span>
      </div>

      <div class="page-footer">119</div>
    </div>
    """

def page_120_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第20课</span> • <span>看不完也读不完</span>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 2px;">{to_ruby("生词 New Words 20-8")}</div>
        {fmt_vocab_table(v_p134, cols=2)}
        <div style="margin-top: 3px; padding-top: 3px; border-top: 1px dashed #e2e8f0;">
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.2px; margin-bottom: 1px;">{to_ruby("专有名词 Proper Noun")}</div>
          {fmt_vocab_table(v_p134_pn, cols=1)}
        </div>
      </div>

      <div style="font-size: 12px; line-height: 1.68; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("安妮在西安遇见了什么人？有什么感受？")}<br>
          (2) {to_ruby("外出旅行后，白家月他们有什么感受？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">4. {to_ruby("假设复句“要是……，（就）……，否则……”")} Hypothetical Complex Sentence "要是……，（就）……，否则……"</div>
        <div class="cr-desc">
          {to_ruby("“要是……，（就）……，否则……”是由假设与后果构成的复句。“要是……，（就）……”表示假设在某种条件或情况下，应该会采取的行动或产生的后果；“否则”表示如果不这样，就导致某种后果。例如：")}<br>
          <span style="font-size: 10.4px; color: #718096;">The structure "要是……，（就）……，否则……" combines a hypothetical situation and its consequences. "要是……，（就）……" describes the action or consequence under a specific condition, while "否则" indicates the outcome if that condition is not met. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("你们要是想多了解中国，就不能只通过读书，还要多出门旅行，否则只能认识课本里的中国。")}<br>
          (2) {to_ruby("要是出去的话，咱们就爬山，否则我哪儿都不去。")}<br>
          (3) {to_ruby("要是你同意的话，这个计划就通过，否则可能需要重新讨论。")}
        </div>
      </div>

      <div>
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 2px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 11.6px; line-height: 1.85;">
          <div>(1) {to_ruby("要是路上堵车，你们就改乘地铁，否则")} <span class="blank" style="min-width: 150px;"></span>。</div>
          <div>(2) {to_ruby("要是")} <span class="blank" style="min-width: 150px;"></span>，{to_ruby("否则就在家学习。")}</div>
          <div>(3) <span class="blank" style="min-width: 130px;"></span>，{to_ruby("你们就关上窗户，否则")} <span class="blank" style="min-width: 120px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">120</div>
    </div>
    """

def page_121_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("总结")} &nbsp;&nbsp; B {to_ruby("百分之")} &nbsp;&nbsp; C {to_ruby("登机")} &nbsp;&nbsp; D {to_ruby("烦恼")} &nbsp;&nbsp; E {to_ruby("特点")} &nbsp;&nbsp; F {to_ruby("列")}
        </div>
        <div class="fill-item">(1) {to_ruby("我们还没有看清楚，一")} <span class="blank"></span> {to_ruby("火车就快速开了过去。")}</div>
        <div class="fill-item">(2) {to_ruby("四点开始")} <span class="blank"></span>{to_ruby("，我们准备下午两点到机场。")}</div>
        <div class="fill-item">(3) {to_ruby("经过努力，我们完成了一个大项目，得好好")} <span class="blank"></span> {to_ruby("下经验。")}</div>
        <div class="fill-item">(4) {to_ruby("我心情不好的时候，就会干点儿自己喜欢的事情，比如听音乐，这样能让我暂时忘记")} <span class="blank"></span>。</div>
        <div class="fill-item">(5) {to_ruby("由于有")} <span class="blank"></span> {to_ruby("八十五的人支持，这项建议终于通过了。")}</div>
        <div class="fill-item">(6) {to_ruby("这个手机的")} <span class="blank"></span> {to_ruby("是拍照好看，很适合年轻人。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 4px;">
        <div class="word-bank">
          A {to_ruby("旅客")} &nbsp;&nbsp; B {to_ruby("流利")} &nbsp;&nbsp; C {to_ruby("意见")} &nbsp;&nbsp; D {to_ruby("难道")} &nbsp;&nbsp; E {to_ruby("转机")} &nbsp;&nbsp; F {to_ruby("解释")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("您好，您对我们的服务有什么")} <span class="blank"></span> {to_ruby("吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("没有，挺好的，服务员很热情。")}</div>
        <div class="fill-item">(8) A：{to_ruby("这次出国旅行，你们也要")} <span class="blank"></span> {to_ruby("吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("不，这次旅行时间紧张，我们要直接飞过去。")}</div>
        <div class="fill-item">(9) A：{to_ruby("这位")} <span class="blank"></span>{to_ruby("，请问您有什么需要？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我想要一杯水。")}</div>
        <div class="fill-item">(10) A：{to_ruby("这个问题你都")} <span class="blank"></span> {to_ruby("清楚了，我们完全理解，会支持你们的。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("感谢你们的理解与支持！")}</div>
        <div class="fill-item">(11) A：{to_ruby("这么冷的天，你只穿了一件衬衫，")} <span class="blank"></span> {to_ruby("不怕感冒吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我刚锻炼完，现在不觉得冷。")}</div>
        <div class="fill-item">(12) A：{to_ruby("你中文说得真")} <span class="blank"></span>{to_ruby("！学了多久了？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("谢谢，我已经学了四年了。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 4px;">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 4px 10px; font-size: 11px; line-height: 1.45;">
          A {to_ruby("我就出去旅行")} &nbsp;&nbsp; B {to_ruby("为了更好地了解自己国家的历史")} &nbsp;&nbsp; C {to_ruby("当时给我留下了很深的印象")} &nbsp;&nbsp; D {to_ruby("让我看见了更大的世界")}
        </div>
        <div style="font-size: 11.2px; line-height: 1.75; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 5px 9px;">
          {to_ruby("我小时候就喜欢看历史方面的书。有一天上课时，老师说中华文明（Zhōnghuá wénmíng, Chinese civilization）有五千多年的历史，")} <span class="blank"></span>{to_ruby("。直到后来，学校开了历史课，老师从古代（gǔdài, ancient times）讲到现在的中国，我才真正感受到中国历史之长。")} <span class="blank"></span>{to_ruby("，我希望自己也能够“读万")}
        </div>
      </div>

      <div class="page-footer">121</div>
    </div>
    """

def page_122_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第20课</span> • <span>看不完也读不完</span>
      </div>

      <div style="font-size: 11.5px; line-height: 1.78; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 5px 10px; margin-bottom: 6px;">
        {to_ruby("卷书，行万里路”。于是，放假时，")} <span class="blank"></span>{to_ruby("，参观万里长城、故宫等历史文化景点。读书和旅行，")} <span class="blank"></span>{to_ruby("。将来我也想去其他国家看看，了解更多国家的历史文化。")}
      </div>

      <div class="ex-block">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 4px 0;">
          <img src="{p136_photos_p}" style="width: 94%; max-height: 115px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="padding-left: 10px; line-height: 1.85; font-size: 11.8px; margin-bottom: 6px;">
          <div>(1) {to_ruby("旅客：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(2) {to_ruby("红包：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(3) {to_ruby("大巴：")} <span class="blank" style="min-width: 360px;"></span></div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 11.4px; line-height: 1.58; color: #374151; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("小组讨论 Group Discussion")}</div>
        <div style="margin-bottom: 4px; padding-left: 8px;">
          {to_ruby("三至四人一组，互相介绍外出旅行时，哪个地方给自己留下的印象最深，为什么？讨论后，由一人向大家介绍。")}
          <span style="color: #718096; font-size: 10.3px;">Work in groups of three or four. Share your most memorable travel destinations and explain why. Then have one representative present it to the class.</span>
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("写作 Writing")}</div>
        <div style="padding-left: 8px;">
          {to_ruby("远距离旅行一般都要做详细计划。请根据旅行经验，写一个小贴士，提醒旅行者应该特别注意哪些问题，不少于140字。")}
          <span style="color: #718096; font-size: 10.3px;">Long-distance travel usually requires detailed planning. Write a short list of tips to remind travelers what issues they should be aware of (at least 140 characters).</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语的彩蛋</span>
        <span>{to_ruby("小语的彩蛋 Xiaoyu's Bonus Content 20-1")}</span>
      </div>

      <div style="text-align: center; margin-top: 3px;">
        <img src="{p136_bonus_p}" style="width: 66%; max-height: 150px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        <div style="font-size: 11.4px; font-weight: bold; color: #1b5e20; margin-top: 2px;">
          {to_ruby("良渚古城遗址")} Archaeological Ruins of Liangzhu City
        </div>
      </div>

      <div class="page-footer">122</div>
    </div>
    """

def page_123_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第20课 看不完也读不完")}</div>
        <div class="hb-pinyin">Dì-20 Kè Kàn Bu Wán Yě Dú Bu Wán</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.2px; line-height: 1.75; color: #2d3748; margin-bottom: 10px;">
        <p style="margin: 0 0 6px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于读书与旅行的话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11px; line-height: 1.45;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of reading and travel? Please reflect on these questions and complete the table below:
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
              {to_ruby("能使用本课“乘、大巴、安检、航班、旅客、转机、节省、导游”等词语，谈论读书与旅行的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “乘”, “大巴”, “安检”, “航班”, “旅客”, “转机”, “节省”, and “导游”, to discuss the topic of reading and travel.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“难道”、由疑问代词构成的反问句、“×就×（点儿）吧”、“要是……，（就）……，否则……”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “难道”, rhetorical questions with interrogative pronouns, “×就×（点儿）吧”, and “要是……，（就）……，否则……”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能表达“读万卷书，行万里路”的观点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to express your views on the idea that traveling is just as important as reading.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">123</div>
    </div>
    """

def build_lesson_20():
    pages_html = [
        page_111_html(),
        page_112_html(),
        page_113_html(),
        page_114_html(),
        page_115_html(),
        page_116_html(),
        page_117_html(),
        page_118_html(),
        page_119_html(),
        page_120_html(),
        page_121_html(),
        page_122_html(),
        page_123_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 20 (Pages 125 to 137)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_20_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_20_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 13 pages (Lesson 20)...")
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
        print(f"PDF Page Count: {doc.page_count} (Expected: 13)")
        assert doc.page_count == 13, f"Expected 13 pages, got {doc.page_count}"
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=150)
            pix.save(os.path.join(WORK_DIR, f"lesson20_page_{i+1:02d}.png"))
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_20()
