# -*- coding: utf-8 -*-
"""
Generate complete 12-page PDF for HSK 4B - Lesson 14 (Pages 52 to 63 / Textbook 038 to 049)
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
    "合适才买": [("合", "hé"), ("适", "shì"), ("才", "cái"), ("买", "mǎi")],
    "合适": [("合", "hé"), ("适", "shì")],
    "适合": [("适", "shì"), ("合", "hé")],
    "王一飞": [("王", "wáng"), ("一", "yī"), ("飞", "fēi")],
    "王一雪": [("王", "wáng"), ("一", "yī"), ("雪", "xuě")],
    "徐前": [("徐", "xú"), ("前", "qián")],
    "吴红": [("吴", "wú"), ("红", "hóng")],
    "武汉长江大桥": [("武", "wǔ"), ("汉", "hàn"), ("长", "cháng"), ("江", "jiāng"), ("大", "dà"), ("桥", "qiáo")],
    "长江": [("长", "cháng"), ("江", "jiāng")],
    "全长": [("全", "quán"), ("长", "cháng")],
    "分为": [("分", "fēn"), ("为", "wéi")],
    "为什么": [("为", "wèi"), ("什", "shén"), ("么", "me")],
    "重新": [("重", "chóng"), ("新", "xīn")],
    "重发": [("重", "chóng"), ("发", "fā")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "重视": [("重", "zhòng"), ("视", "shì")],
    "究竟": [("究", "jiū"), ("竟", "jìng")],
    "抱歉": [("抱", "bào"), ("歉", "qiàn")],
    "暂时": [("暂", "zàn"), ("时", "shí")],
    "超过": [("超", "chāo"), ("过", "guò")],
    "盒子": [("盒", "hé"), ("子", "zi")],
    "样子": [("样", "yàng"), ("子", "zi")],
    "牌子": [("牌", "pái"), ("子", "zi")],
    "袜子": [("袜", "wà"), ("子", "zi")],
    "裤子": [("裤", "kù"), ("子", "zi")],
    "孩子": [("孩", "hái"), ("子", "zi")],
    "女孩子": [("女", "nǚ"), ("孩", "hái"), ("子", "zi")],
    "小孩子": [("小", "xiǎo"), ("孩", "hái"), ("子", "zi")],
    "剩下的": [("剩", "shèng"), ("下", "xia"), ("的", "de")],
    "东西": [("东", "dōng"), ("西", "xi")],
    "价钱": [("价", "jià"), ("钱", "qian")],
    "便宜": [("便", "pián"), ("宜", "yi")],
    "随便": [("随", "suí"), ("便", "biàn")],
    "方便": [("方", "fāng"), ("便", "biàn")],
    "商业": [("商", "shāng"), ("业", "yè")],
    "盲盒": [("盲", "máng"), ("盒", "hé")],
    "使得": [("使", "shǐ"), ("得", "de")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "还得": [("还", "hái"), ("得", "děi")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "着": [("着", "zhe")],
    "分着装": [("分", "fēn"), ("着", "zhe"), ("装", "zhuāng")],
    "闻着": [("闻", "wén"), ("着", "zhe")],
    "什么": [("什", "shén"), ("么", "me")],
    "怎么": [("怎", "zěn"), ("么", "me")],
    "这么": [("这", "zhè"), ("么", "me")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "看看": [("看", "kàn"), ("看", "kan")],
    "想想": [("想", "xiǎng"), ("想", "xiang")],
    "聊天儿": [("聊", "liáo"), ("天", "tiān"), ("儿", "r")],
    "角色": [("角", "jué"), ("色", "sè")],
    "扮演": [("扮", "bàn"), ("演", "yǎn")],
    "一切": [("一", "yí"), ("切", "qiè")],
    "一下": [("一", "yí"), ("下", "xià")],
    "一些": [("一", "yì"), ("些", "xiē")],
    "一个": [("一", "yí"), ("个", "gè")],
    "一件": [("一", "yí"), ("件", "jiàn")],
    "一位": [("一", "yí"), ("位", "wèi")],
    "一半": [("一", "yí"), ("半", "bàn")],
    "一种": [("一", "yì"), ("种", "zhǒng")],
    "一般": [("一", "yì"), ("般", "bān")],
    "一样": [("一", "yí"), ("样", "yàng")],
    "一双": [("一", "yì"), ("双", "shuāng")],
    "一直": [("一", "yì"), ("直", "zhí")],
    "一遍": [("一", "yí"), ("遍", "biàn")],
    "一条": [("一", "yì"), ("条", "tiáo")],
    "一定": [("一", "yí"), ("定", "dìng")],
    "一段时间": [("一", "yí"), ("段", "duàn"), ("时", "shí"), ("间", "jiān")],
    "打折": [("打", "dǎ"), ("折", "zhé")],
    "五折": [("五", "wǔ"), ("折", "zhé")],
    "只买对的": [("只", "zhǐ"), ("买", "mǎi"), ("对", "duì"), ("的", "de")],
    "只": [("只", "zhǐ")],
    "还": [("还", "hái")],
    "快乐": [("快", "kuài"), ("乐", "lè")],
    "爱好": [("爱", "ài"), ("好", "hào")],
    "好看": [("好", "hǎo"), ("看", "kàn")],
    "友好": [("友", "yǒu"), ("好", "hǎo")],
    "看好": [("看", "kàn"), ("好", "hǎo")],
    "好几个": [("好", "hǎo"), ("几", "jǐ"), ("个", "gè")],
    "好好": [("好", "hǎo"), ("好", "hǎo")],
    "和": [("和", "hé")],
    "都": [("都", "dōu")],
    "种": [("种", "zhǒng")],
    "长": [("长", "cháng")],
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

# Asset paths for Lesson 14
p52_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p52_photos.png")).replace("\\", "/")
p53_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p53_photo.png")).replace("\\", "/")
p55_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p55_photo.png")).replace("\\", "/")
p59_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p59_photo.png")).replace("\\", "/")
p62_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p62_photos.png")).replace("\\", "/")

# Exact Vocab lists from native scans
v_p53 = [
    ("①", "茶叶", "cháyè", "n.", "tea; tea leaves"),
    ("②", "究竟", "jiūjìng", "adv.", "exactly"),
    ("③", "分为", "fēnwéi", "v.", "divide into"),
    ("④", "抱歉", "bàoqiàn", "adj.", "sorry"),
    ("⑤", "暂时", "zànshí", "adj.", "temporary"),
    ("⑥", "满", "mǎn", "v./adj.", "reach a certain limit; full"),
    ("⑦", "两", "liǎng", "m.", "liang (a unit of weight, equal to 50 grams)"),
    ("⑧", "超过", "chāoguò", "v.", "outweigh; exceed"),
    ("⑨", "盒子", "hézi", "n.", "box"),
    ("⑩", "装", "zhuāng", "v.", "load; install"),
]

v_p56 = [
    ("⑪", "各位", "gèwèi", "pron.", "everyone"),
    ("⑫", "顾客", "gùkè", "n.", "customer"),
    ("⑬", "本", "běn", "pron.", "one's own"),
    ("⑭", "假日", "jiàrì", "n.", "holiday"),
    ("⑮", "低价", "dījià", "n.", "low price"),
    ("⑯", "促销", "cùxiāo", "v.", "promote sales"),
    ("⑰", "广播", "guǎngbō", "n./v.", "broadcast"),
    ("⑱", "减", "jiǎn", "v.", "reduce"),
    ("⑲", "广告", "guǎnggào", "n.", "advertisement"),
    ("⑳", "首先", "shǒuxiān", "adv.", "first"),
    ("㉑", "牌子", "páizi", "n.", "brand"),
    ("㉒", "降价", "jiàngjià", "v.", "reduce the price"),
    ("㉓", "样式", "yàngshì", "n.", "style"),
    ("㉔", "价钱", "jiàqian", "n.", "price"),
]

v_p57 = [
    ("㉕", "商业", "shāngyè", "n.", "business"),
    ("㉖", "商品", "shāngpǐn", "n.", "commodity"),
    ("㉗", "种类", "zhǒnglèi", "n.", "kind"),
    ("㉘", "盲盒", "mánghé", "n.", "blind box"),
    ("㉙", "缺", "quē", "v.", "be short of"),
    ("㉚", "许多", "xǔduō", "num.", "many; much"),
    ("㉛", "表示", "biǎoshì", "v.", "express"),
    ("㉜", "加上", "jiāshàng", "conj.", "moreover"),
    ("㉝", "态度", "tàidù", "n.", "manner"),
    ("㉞", "友好", "yǒuhǎo", "adj.", "friendly"),
    ("㉟", "使得", "shǐde", "v.", "make"),
]

v_p59 = [
    ("㊱", "者", "zhě", "part.", "-er; -ist"),
    ("㊲", "仔细", "zǐxì", "adj.", "careful"),
    ("㊳", "对于", "duìyú", "prep.", "in regard to"),
    ("㊴", "不光", "bùguāng", "conj./adv.", "not only; not the only one"),
    ("㊵", "外套", "wàitào", "n.", "coat"),
    ("㊶", "袜子", "wàzi", "n.", "socks"),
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

  .sum-table { width: 100%; border-collapse: collapse; font-size: 11.6px; margin-top: 10px; }
  .sum-table th { background: #e8f5e9; color: #1b5e20; border: 1px solid #c8e6c9; padding: 8px 6px; text-align: center; }
  .sum-table td { border: 1px solid #e0e0e0; padding: 8px 8px; vertical-align: middle; }
  .st-content { width: 55%; font-size: 11.6px; line-height: 1.52; }
  .st-opt { width: 15%; text-align: center; color: #4a5568; }
"""

def page_038_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第14课 合适才买")}</div>
        <div class="hb-pinyin">Dì-14 Kè Héshì Cái Mǎi</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 14</div>
        <div class="lb-title-zh">{to_ruby("合适才买")}</div>
        <div class="lb-title-en">Buy only what fits</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流线下购物时打折、商品比较等相关信息。")}
          <span class="en">Be able to understand and discuss information related to discounts and product comparisons when shopping offline.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达购买意愿。")}
          <span class="en">Be able to express purchase intentions orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解中国人的消费观。")}
          <span class="en">Understand Chinese spending habits.</span>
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
          <img src="{p52_photos_p}" style="width: 92%; max-height: 195px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.2px; margin-top: 6px;">
          <span>A {to_ruby("盒子")} (hézi)</span>
          <span>B {to_ruby("茶叶")} (cháyè)</span>
          <span>C {to_ruby("降价")} (jiàngjià)</span>
          <span>D {to_ruby("外套")} (wàitào)</span>
          <span>E {to_ruby("装")} (zhuāng)</span>
          <span>F {to_ruby("抱歉")} (bàoqiàn)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.3px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("当你想买一个东西时，会不会等它降价的时候才买？")}</div>
          <div>(2) {to_ruby("买东西时，你觉得质量和价格哪个更重要？")}</div>
        </div>
      </div>

      <div class="page-footer">038</div>
    </div>
    """

def page_039_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第14课</span> • <span>合适才买</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 11.8px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("周六上午，安妮到茶叶店买茶叶。")}<br>
        <span style="font-size: 10.6px; color: #718096;">On Saturday morning, Annie went to a tea shop to buy some tea.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 14-1</div>
        <div class="listen-q">
          (1) {to_ruby("安妮想知道：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("红茶的价格")}</div>
            <div>B {to_ruby("绿茶的价格")}</div>
            <div>C {to_ruby("有没有红茶")}</div>
            <div>D {to_ruby("买哪种茶合适")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("安妮最后买了：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("半两绿茶")}</div>
            <div>B {to_ruby("五两绿茶")}</div>
            <div>C {to_ruby("六两绿茶")}</div>
            <div>D {to_ruby("一斤绿茶")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("售货员：")}</span>{to_ruby("您要什么茶？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("我先看看。这里茶叶这么多，究竟买哪种好呢？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("售货员：")}</span>{to_ruby("茶叶主要分为红茶、绿茶等，看您喜欢喝哪种。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("我想买一些自己喝，再买些送人。这种绿茶还有吗？")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("售货员：")}</span>{to_ruby("抱歉，暂时没有。如果自己喝，可以买这个绿茶，今天满二两送半两，超过半斤再送小礼物；如果送人，可以买个盒子装进去。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("嗯。那就先买六两这种绿茶吧，再买一个盒子。请帮我分着装，盒子里装半斤，剩下的用纸包一下就行。")}</div>
        </div>

        <div class="text-sidebar">
          <div style="text-align: center; margin-bottom: 5px;">
            <img src="{p53_photo_p}" style="width: 100%; max-height: 98px; object-fit: cover; border-radius: 4px;" />
          </div>
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 3px;">{to_ruby("生词 New Words 14-2")}</div>
          {fmt_vocab_table(v_p53)}
        </div>
      </div>

      <div class="page-footer">039</div>
    </div>
    """

def page_040_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第14课 合适才买")}</div>
        <div class="hb-pinyin">Dì-14 Kè Héshì Cái Mǎi</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("安妮为什么要买茶叶？")}<br>
          (2) {to_ruby("关于买茶叶送人，售货员有什么建议？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.98; font-size: 12.2px; background: #f8fafc; border-radius: 6px; padding: 8px 10px;">
          {to_ruby("安妮到茶叶店买茶叶，售货员问她……。她不知道究竟买……，售货员向她介绍了不同的茶叶。安妮想买一些茶……，再……。但她想买的一种绿茶……。售货员向她介绍说，自己喝的话，可以……，今天……，超过半斤再送……；送人的话，可以买个……。安妮最后买了……，盒子里……，……用纸包起来了。")}
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 12px;">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">1. {to_ruby("语气副词“究竟”")} Adverb of Mood "究竟"</div>
        <div class="cr-desc">
          {to_ruby("语气副词“究竟”用在问句中，表示追究。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The adverb of mood "究竟" is used in questions to press for the truth or a definite answer. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("这里茶叶这么多，究竟买哪种好呢？")}<br>
          (2) {to_ruby("我一直没找到他，他究竟去哪里了呢？")}<br>
          (3) {to_ruby("究竟是对还是错？我现在也不清楚。")}
        </div>
      </div>

      <div style="margin-top: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 5px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.05;">
          <div>(1) A：{to_ruby("这件衣服她究竟")} <span class="blank" style="min-width: 150px;"></span>？</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("她说她很喜欢。")}</div>
          <div>(2) A：{to_ruby("你")} <span class="blank" style="min-width: 180px;"></span>？</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("我快写完了，请再等两天。")}</div>
          <div>(3) A： <span class="blank" style="min-width: 220px;"></span>？</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("我还没决定，我再想想吧。")}</div>
        </div>
      </div>

      <div class="page-footer">040</div>
    </div>
    """

def page_041_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第14课</span> • <span>合适才买</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 12px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("周日下午，王一雪想买运动鞋，王一飞陪她去商场。")}<br>
        <span style="font-size: 10.8px; color: #718096;">On Sunday afternoon, Wang Yixue wanted to buy some sneakers, so Wang Yifei went with her to the mall.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 14-3</div>
        <div class="listen-q">
          (1) {to_ruby("商场做的运动鞋促销活动是：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("打一折")}</div>
            <div>B {to_ruby("打五折")}</div>
            <div>C {to_ruby("打七折")}</div>
            <div>D {to_ruby("打八五折")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("关于运动鞋，王一飞更重视什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("价格高不高")}</div>
            <div>B {to_ruby("质量好不好")}</div>
            <div>C {to_ruby("降价没降价")}</div>
            <div>D {to_ruby("好看不好看")}</div>
          </div>
        </div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.35;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("广播员：")}</span>{to_ruby("各位顾客，本商场正在举办运动鞋假日低价促销活动，全场五折。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("一飞，广播里说价格减了一半呢，咱们过去看看？")}</div>
        </div>
        <div style="flex: 0.9; text-align: center;">
          <img src="{p55_photo_p}" style="width: 100%; max-height: 150px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一飞：")}</span>{to_ruby("好的。不过咱们也不能只听广告说什么，还得看质量。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("对，首先看样子喜不喜欢，然后再看质量怎么样、价格合适不合适。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("售货员：")}</span>{to_ruby("二位看看喜欢哪双？这个牌子质量很好，今天又降价，一双减300块。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("嗯，我知道这个牌子。一飞，你喜欢吗？你看，这个鞋的样式很新，价钱也不高。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一飞：")}</span>{to_ruby("你喜欢就买吧。我再看看别的。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("好的。请给我拿一双37号的吧。")}</div>
      </div>

      <div class="page-footer">041</div>
    </div>
    """

def page_042_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第14课 合适才买")}</div>
        <div class="hb-pinyin">Dì-14 Kè Héshì Cái Mǎi</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 14-4")}</div>
        {fmt_vocab_table(v_p56, cols=2)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.72; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("听了广播后，王一雪为什么要过去看看？")}<br>
          (2) {to_ruby("王一雪是怎么决定买那双运动鞋的？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">2. {to_ruby("承接复句“首先……，然后/其次……”")} Successive Complex Sentence "首先……，然后/其次……"</div>
        <div class="cr-desc">
          {to_ruby("承接复句“首先……，然后/其次（qícì, then）……”表示先后顺序或主次之分。例如：")}<br>
          <span style="font-size: 10.6px; color: #718096;">The successive complex sentence "首先……，然后/其次……" expresses a sequence of actions or events or a distinction between the primary and the secondary. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("首先看样子喜不喜欢，然后再看质量怎么样、价格合适不合适。")}<br>
          (2) {to_ruby("遇到问题，首先想想问题为什么出现，然后再积极想办法解决。")}<br>
          (3) {to_ruby("请大家首先读一遍课文，然后根据课文完成课后练习。")}
        </div>
      </div>

      <div>
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 3px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 11.8px; line-height: 1.9;">
          <div>(1) A：{to_ruby("请说说你们的计划。")} &nbsp; B：{to_ruby("我们的计划是，首先去做市场调查，")} <span class="blank" style="min-width: 140px;"></span>。</div>
          <div>(2) A：{to_ruby("你们寒假是怎么安排的？")} &nbsp; B： <span class="blank" style="min-width: 110px;"></span>；{to_ruby("其次，")} <span class="blank" style="min-width: 110px;"></span>。</div>
          <div>(3) A：{to_ruby("能谈谈你为什么觉得自己适合这份工作吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的。首先我的专业是儿童教育，")} <span class="blank" style="min-width: 160px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">042</div>
    </div>
    """

def page_043_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第14课</span> • <span>合适才买</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("适合，就受欢迎 The Right Fit Brings Popularity")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 14-5</div>
        <div class="listen-q">
          (1) {to_ruby("徐前店里卖的东西：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("不是很多")}</div>
            <div>B {to_ruby("都很便宜")}</div>
            <div>C {to_ruby("种类很多")}</div>
            <div>D {to_ruby("只有游戏机")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("来徐前店里的顾客主要是：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("小孩子")}</div>
            <div>B {to_ruby("年轻人")}</div>
            <div>C {to_ruby("中年人")}</div>
            <div>D {to_ruby("老年人")}</div>
          </div>
        </div>
      </div>

      <div style="margin: 8px 0 12px 0;">
        <p class="prose-text">
          {to_ruby("李文的朋友徐前在商业区开了家小店，专门卖年轻人喜欢的东西。他的店里商品种类不少，既有几十年前的老游戏机，也有最近流行的盲盒等等，很吸引年轻人。")}
        </p>
        <p class="prose-text">
          {to_ruby("徐前说，自己就是年轻人，知道年轻人喜欢什么。他也常和来店里的年轻顾客聊天儿，了解他们的兴趣爱好。前段时间刚进的盲盒很快就卖到了缺货。许多年轻人表示，在徐前的店里能感受到快乐。小店虽然小，但东西适合年轻人，加上店员态度友好，使得小店的生意越来越好。李文觉得自己的朋友真会做生意。")}
        </p>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 4px;">{to_ruby("生词 New Words 14-6")}</div>
        {fmt_vocab_table(v_p57, cols=2)}
      </div>

      <div class="page-footer">043</div>
    </div>
    """

def page_044_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第14课 合适才买")}</div>
        <div class="hb-pinyin">Dì-14 Kè Héshì Cái Mǎi</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("年轻人为什么喜欢徐前店里的东西？")}<br>
          (2) {to_ruby("徐前店里的生意做得怎么样？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.95; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 7px 10px;">
          {to_ruby("李文的朋友徐前在商业区……，专门卖……。他的店里商品……，既有几十年前的……，也有……等等，很吸引年轻人。")}<br>
          {to_ruby("徐前说，自己……，知道年轻人……。他也常和来店里的……，了解……。前段时间刚进的盲盒很快就……。许多年轻人表示，在徐前的店里能……。小店虽然小，但东西……，加上店员……，使得小店的生意……。李文觉得自己的朋友……。")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">3. {to_ruby("连词“加上”")} Conjunction "加上"</div>
        <div class="cr-desc">
          {to_ruby("连词“加上”承接上句，表示进一步，下句会有结果。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The conjunction "加上" builds upon the previous clause to introduce an additional factor, and the following clause presents a result. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("小店虽然小，但东西适合年轻人，加上店员态度友好，使得小店的生意越来越好。")}<br>
          (2) {to_ruby("虽然这里是郊区，但周围交通很方便，加上房租便宜，所以很多年轻人都在这里租房子。")}<br>
          (3) {to_ruby("他很聪明，加上一直非常努力，所以最后考上了理想的大学。")}
        </div>
      </div>

      <div style="margin-top: 6px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 4px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.0;">
          <div>(1) {to_ruby("这些茶叶闻着很香，")} <span class="blank" style="min-width: 150px;"></span>，{to_ruby("我一下就买了两斤。（促销）")}</div>
          <div>(2) {to_ruby("这个话剧（huàjù, drama）很有名，")} <span class="blank" style="min-width: 140px;"></span>，{to_ruby("来剧院看演出的观众")} <span class="blank" style="min-width: 110px;"></span>。（{to_ruby("超过")}）</div>
          <div>(3) {to_ruby("这位售货员很专业，")} <span class="blank" style="min-width: 150px;"></span>，{to_ruby("很快就卖出去了好几个手机。（态度）")}</div>
        </div>
      </div>

      <div class="page-footer">044</div>
    </div>
    """

def page_045_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第14课</span> • <span>合适才买</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("合适的才是最好的 What Fits Is Best")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 14-7</div>
        <div class="listen-q">
          (1) {to_ruby("冷静购物者买东西时会怎么做？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("想买就买")}</div>
            <div>B {to_ruby("喜欢就买")}</div>
            <div>C {to_ruby("需要才买")}</div>
            <div>D {to_ruby("很少买东西")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("买东西时王一飞会怎么做？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("只看广告")}</div>
            <div>B {to_ruby("问售货员")}</div>
            <div>C {to_ruby("比较一下就买")}</div>
            <div>D {to_ruby("仔细比较后才买")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("关于购物，你是一位冷静购物者，还是不冷静购物者？一般来说，冷静购物者往往是真正需要一件东西时才买。购买时，还会从质量、价格等各方面仔细比较。不冷静购物者看见一个东西时，只要感觉喜欢就买，不管需要不需要，结果常常买完就后悔，买的东西也成了“垃圾”，还不环保。王一飞说，她从来不随便买东西。对于想买的东西，她不光看质量，还看价格。无论是一件外套，还是一条裤子，甚至一双袜子，都是仔细比较后才决定买不买。")}
          </p>
          <p class="prose-text">
            {to_ruby("其实，不仅是买东西，人生的很多事情都一样，选择合适的才是最好的。")}
          </p>
        </div>
        <div style="flex: 0.78; text-align: center;">
          <img src="{p59_photo_p}" style="width: 100%; max-height: 155px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 14-8")}</div>
        {fmt_vocab_table(v_p59, cols=1)}
      </div>

      <div class="page-footer">045</div>
    </div>
    """

def page_046_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第14课 合适才买")}</div>
        <div class="hb-pinyin">Dì-14 Kè Héshì Cái Mǎi</div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("冷静购物者和不冷静购物者最大的不同是什么？")}<br>
          (2) {to_ruby("王一飞是冷静购物者吗？为什么？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">4. {to_ruby("介词“对于”")} Preposition "对于"</div>
        <div class="cr-desc">
          {to_ruby("介词“对于”引出动作行为涉及的人、事、物等具体对象。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The preposition "对于" is used to introduce the specific targets of an action, such as the people, matters, and objects involved. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("对于想买的东西，她不光看质量，还看价格。")}<br>
          (2) {to_ruby("对于他的做法，大家都很支持。")}<br>
          (3) {to_ruby("对于你们提的这个建议，我们一定好好研究。")}
        </div>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.3px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 1.95;">
          <div>(1) {to_ruby("对于这份工作，")} <span class="blank" style="min-width: 240px;"></span>。</div>
          <div>(2) <span class="blank" style="min-width: 220px;"></span>，{to_ruby("你们觉得怎么样？")}</div>
          <div>(3) <span class="blank" style="min-width: 140px;"></span> {to_ruby("购物，你是想")} <span class="blank" style="min-width: 100px;"></span> {to_ruby("还是")} <span class="blank" style="min-width: 100px;"></span>？</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("暂时")} &nbsp;&nbsp; B {to_ruby("表示")} &nbsp;&nbsp; C {to_ruby("减")} &nbsp;&nbsp; D {to_ruby("态度")} &nbsp;&nbsp; E {to_ruby("两")} &nbsp;&nbsp; F {to_ruby("缺")}
        </div>
        <div class="fill-item">(1) {to_ruby("这家饭馆不仅菜好吃，服务员服务")} <span class="blank"></span> {to_ruby("也特别好，所以我们经常来。")}</div>
        <div class="fill-item">(2) {to_ruby("茶叶一次不用买太多，买六")} <span class="blank"></span> {to_ruby("就够喝一段时间了。")}</div>
        <div class="fill-item">(3) {to_ruby("马上到景区了，大家准备下车，不需要的东西可以")} <span class="blank"></span> {to_ruby("放在车上。")}</div>
        <div class="fill-item">(4) {to_ruby("网上商店正在做活动，除了直接降价外，还有满100")} <span class="blank"></span> {to_ruby("30的活动，挺值的。")}</div>
        <div class="fill-item">(5) {to_ruby("我要买的那个手机现在")} <span class="blank"></span> {to_ruby("货，过几天再去看看来没来货。")}</div>
      </div>

      <div class="page-footer">046</div>
    </div>
    """

def page_047_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第14课</span> • <span>合适才买</span>
      </div>

      <div class="ex-block">
        <div class="fill-item">(6) {to_ruby("高医生")} <span class="blank"></span> {to_ruby("病人过几天如果没什么问题就可以出院了。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 6px;">
        <div class="word-bank">
          A {to_ruby("许多")} &nbsp;&nbsp; B {to_ruby("者")} &nbsp;&nbsp; C {to_ruby("不光")} &nbsp;&nbsp; D {to_ruby("分为")} &nbsp;&nbsp; E {to_ruby("友好")} &nbsp;&nbsp; F {to_ruby("顾客")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("您的学生学习都很好！")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是的，他们")} <span class="blank"></span> {to_ruby("学习成绩优秀，还经常帮助别人。")}</div>
        <div class="fill-item">(8) A：{to_ruby("这家店人真多！")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("嗯，他们的商品种类多、价格合适，服务还特别好，所以很多")} <span class="blank"></span> {to_ruby("都喜欢来这里买东西。")}</div>
        <div class="fill-item">(9) A：{to_ruby("您能简单介绍一下武汉长江大桥（Wǔhàn Chángjiāng Dàqiáo, Wuhan Yangtze River Bridge）吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("这座桥全长1670米，")} <span class="blank"></span> {to_ruby("上下两层，是长江上的第一座大桥。")}</div>
        <div class="fill-item">(10) A：{to_ruby("这个动物园虽然比较远，但动物特别多，有")} <span class="blank"></span> {to_ruby("我以前没见过的动物。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是吗？有机会我也去看看。")}</div>
        <div class="fill-item">(11) A：{to_ruby("你这次去那儿玩感觉怎么样？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("挺不错的，那里的人都很热情、")} <span class="blank"></span>，{to_ruby("也给了我们很多帮助。")}</div>
        <div class="fill-item">(12) A：{to_ruby("电子邮件发出后，我才发现会议时间写错了。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("那你快给参会")} <span class="blank"></span> {to_ruby("重新发邮件，向他们道歉，并告诉他们正确（zhèngquè, correct）的时间。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 8px;">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 5px 12px; font-size: 11.5px; line-height: 1.55;">
          A {to_ruby("对于买衣服这件事")} &nbsp;&nbsp; B {to_ruby("但现在她更喜欢在网上买")} &nbsp;&nbsp; C {to_ruby("她都会仔细看商品介绍")} &nbsp;&nbsp; D {to_ruby("既不浪费钱")}
        </div>
        <div style="font-size: 11.8px; line-height: 1.85; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 6px 10px;">
          {to_ruby("吴红在一家公司上班，工资挺高的。和许多女孩子一样，她喜欢买衣服。")} <span class="blank"></span>{to_ruby("，她的想法是：不需要的就不买，只买对的，不买贵的。以前，吴红喜欢去商场买衣服，")} <span class="blank"></span>{to_ruby("。网上的选择多，每次看到喜欢的，")} <span class="blank"></span>{to_ruby("，看颜色、大小、样子是不是自己满意的，都看好了才付钱。这样买东西，")} <span class="blank"></span>{to_ruby("，又能买到自己喜欢的。每次穿上新衣服，她都挺开心的。")}
        </div>
      </div>

      <div class="page-footer">047</div>
    </div>
    """

def page_048_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第14课 合适才买")}</div>
        <div class="hb-pinyin">Dì-14 Kè Héshì Cái Mǎi</div>
      </div>

      <div class="ex-block">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 6px 0;">
          <img src="{p62_photos_p}" style="width: 95%; max-height: 150px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="padding-left: 10px; line-height: 2.05; font-size: 12.5px; margin-bottom: 10px;">
          <div>(1) {to_ruby("商品：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(2) {to_ruby("仔细：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(3) {to_ruby("友好：")} <span class="blank" style="min-width: 360px;"></span></div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 10px;">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 12px; line-height: 1.7; color: #374151; margin-bottom: 12px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("角色扮演 Role-Play")}</div>
        <div style="margin-bottom: 8px; padding-left: 8px;">
          {to_ruby("两人一组，一人扮演顾客，一人扮演售货员。顾客想买一个手机，售货员向顾客做介绍，最后顾客觉得合适，买下了这个手机。")}<br>
          <span style="color: #718096; font-size: 10.8px;">Work in pairs. One person plays the customer and the other plays the salesperson. The customer wants to buy a mobile phone, so the salesperson recommends a few models. Finally, the customer finds the perfect fit and buys it.</span>
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("写作 Writing")}</div>
        <div style="padding-left: 8px;">
          {to_ruby("你平时一般怎么购物？请根据你去超市或商场买东西的经历，写一篇短文，不少于140字。")}<br>
          <span style="color: #718096; font-size: 10.8px;">How do you usually shop? Please write a short passage based on your experience shopping at a supermarket or mall. It should be at least 140 characters.</span>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.2px; line-height: 1.75; color: #2d3748;">
        {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于购物、消费的话题，你能表达了吗？请想一想，填写下边的表格：")}
      </div>

      <div class="page-footer">048</div>
    </div>
    """

def page_049_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第14课</span> • <span>合适才买</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 11.5px; line-height: 1.55; color: #718096; margin-bottom: 12px;">
        How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of shopping and consumption? Please reflect on these questions and complete the table below:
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
              {to_ruby("能使用本课“顾客、促销、减、牌子、降价、商品”等词语，谈论购物、消费方面的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “顾客”, “促销”, “减”, “牌子”, “降价”, and “商品”, to discuss the topic of shopping and consumption.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“究竟”“首先……，然后/其次……”“加上”“对于”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “究竟”, “首先……，然后/其次……”, “加上”, and “对于”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能根据自己或别人的经历，讲述“合适的才是最好的”故事，表达自己的看法。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to share stories from your own or others' experiences to show that “what fits is best”, and express your views.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">049</div>
    </div>
    """

def build_lesson_14():
    pages_html = [
        page_038_html(),
        page_039_html(),
        page_040_html(),
        page_041_html(),
        page_042_html(),
        page_043_html(),
        page_044_html(),
        page_045_html(),
        page_046_html(),
        page_047_html(),
        page_048_html(),
        page_049_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 14 (Pages 52 to 63)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_14_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_14_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 12 pages (Lesson 14)...")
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
            pix.save(os.path.join(WORK_DIR, f"lesson14_page_{i+1:02d}.png"))
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_14()
