# -*- coding: utf-8 -*-
"""
Generate complete 13-page PDF for HSK 4B - Lesson 13 (Pages 39 to 51 / Textbook 025 to 037)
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
    "美好的日子": [("美", "měi"), ("好", "hǎo"), ("的", "de"), ("日", "rì"), ("子", "zi")],
    "北京野生动物园": [("北", "běi"), ("京", "jīng"), ("野", "yě"), ("生", "shēng"), ("动", "dòng"), ("物", "wù"), ("园", "yuán")],
    "东北虎": [("东", "dōng"), ("北", "běi"), ("虎", "hǔ")],
    "中秋节": [("中", "zhōng"), ("秋", "qiū"), ("节", "jié")],
    "元宵节": [("元", "yuán"), ("宵", "xiāo"), ("节", "jié")],
    "端午节": [("端", "duān"), ("午", "wǔ"), ("节", "jié")],
    "六一儿童节": [("六", "liù"), ("一", "yī"), ("儿", "ér"), ("童", "tóng"), ("节", "jié")],
    "杨同乐": [("杨", "yáng"), ("同", "tóng"), ("乐", "lè")],
    "王一飞": [("王", "wáng"), ("一", "yī"), ("飞", "fēi")],
    "王一雪": [("王", "wáng"), ("一", "yī"), ("雪", "xuě")],
    "加拿大": [("加", "jiā"), ("拿", "ná"), ("大", "dà")],
    "快乐": [("快", "kuài"), ("乐", "lè")],
    "中秋": [("中", "zhōng"), ("秋", "qiū")],
    "除夕": [("除", "chú"), ("夕", "xī")],
    "春晚": [("春", "chūn"), ("晚", "wǎn")],
    "年夜饭": [("年", "nián"), ("夜", "yè"), ("饭", "fàn")],
    "来不了": [("来", "lái"), ("不", "bu"), ("了", "liǎo")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "地": [("地", "de")],
    "得": [("得", "de")],
    "着": [("着", "zhe")],
    "有着": [("有", "yǒu"), ("着", "zhe")],
    "闻着": [("闻", "wén"), ("着", "zhe")],
    "戴着": [("戴", "dài"), ("着", "zhe")],
    "什么": [("什", "shén"), ("么", "me")],
    "怎么": [("怎", "zěn"), ("么", "me")],
    "这么": [("这", "zhè"), ("么", "me")],
    "那么": [("那", "nà"), ("么", "me")],
    "我们": [("我", "wǒ"), ("们", "men")],
    "你们": [("你", "nǐ"), ("们", "men")],
    "他们": [("他", "tā"), ("们", "men")],
    "咱们": [("咱", "zán"), ("们", "men")],
    "人们": [("人", "rén"), ("们", "men")],
    "朋友们": [("朋", "péng"), ("友", "you"), ("们", "men")],
    "孩子们": [("孩", "hái"), ("子", "zi"), ("们", "men")],
    "葡萄": [("葡", "pú"), ("萄", "tao")],
    "月饼": [("月", "yuè"), ("饼", "bǐng")],
    "孩子": [("孩", "hái"), ("子", "zi")],
    "杯子": [("杯", "bēi"), ("子", "zi")],
    "桌子": [("桌", "zhuō"), ("子", "zi")],
    "饺子": [("饺", "jiǎo"), ("子", "zi")],
    "房子": [("房", "fáng"), ("子", "zi")],
    "儿子": [("儿", "ér"), ("子", "zi")],
    "西红柿": [("西", "xī"), ("红", "hóng"), ("柿", "shì")],
    "西红柿鸡蛋汤": [("西", "xī"), ("红", "hóng"), ("柿", "shì"), ("鸡", "jī"), ("蛋", "dàn"), ("汤", "tāng")],
    "不客气": [("不", "bú"), ("客", "kè"), ("气", "qi")],
    "一会儿": [("一", "yí"), ("会", "huì"), ("儿", "r")],
    "一块儿": [("一", "yí"), ("块", "kuài"), ("儿", "r")],
    "这儿": [("这", "zhè"), ("儿", "r")],
    "那儿": [("那", "nà"), ("儿", "r")],
    "一级": [("一", "yì"), ("级", "jí")],
    "一块": [("一", "yí"), ("块", "kuài")],
    "一直": [("一", "yì"), ("直", "zhí")],
    "一般": [("一", "yì"), ("般", "bān")],
    "一边": [("一", "yì"), ("边", "biān")],
    "一位": [("一", "yí"), ("位", "wèi")],
    "一座": [("一", "yí"), ("座", "zuò")],
    "一个": [("一", "yí"), ("个", "gè")],
    "一天": [("一", "yì"), ("天", "tiān")],
    "一年": [("一", "yì"), ("年", "nián")],
    "一次": [("一", "yí"), ("次", "cì")],
    "一些": [("一", "yì"), ("些", "xiē")],
    "一定": [("一", "yí"), ("定", "dìng")],
    "一起": [("一", "yì"), ("起", "qǐ")],
    "一到": [("一", "yí"), ("到", "dào")],
    "一桌子": [("一", "yì"), ("桌", "zhuō"), ("子", "zi")],
    "几千只": [("几", "jǐ"), ("千", "qiān"), ("只", "zhī")],
    "那只": [("那", "nà"), ("只", "zhī")],
    "这只": [("这", "zhè"), ("只", "zhī")],
    "只能": [("只", "zhǐ"), ("能", "néng")],
    "长": [("长", "cháng")],
    "长大": [("长", "zhǎng"), ("大", "dà")],
    "好长": [("好", "hǎo"), ("长", "cháng")],
    "为什么": [("为", "wèi"), ("什", "shén"), ("么", "me")],
    "作为": [("作", "zuò"), ("为", "wéi")],
    "因为": [("因", "yīn"), ("为", "wèi")],
    "是因为": [("是", "shì"), ("因", "yīn"), ("为", "wèi")],
    "重要": [("重", "zhòng"), ("要", "yào")],
    "节假日": [("节", "jié"), ("假", "jià"), ("日", "rì")],
    "假期": [("假", "jià"), ("期", "qī")],
    "左右": [("左", "zuǒ"), ("右", "yòu")],
    "大约": [("大", "dà"), ("约", "yuē")],
    "知道": [("知", "zhī"), ("道", "dào")],
    "街道": [("街", "jiē"), ("道", "dào")],
    "朋友": [("朋", "péng"), ("友", "you")],
    "便宜": [("便", "pián"), ("宜", "yi")],
    "地方": [("地", "dì"), ("方", "fang")],
    "哪里": [("哪", "nǎ"), ("里", "lǐ")],
    "那里": [("那", "nà"), ("里", "lǐ")],
    "这里": [("这", "zhè"), ("里", "lǐ")],
    "家里": [("家", "jiā"), ("里", "lǐ")],
    "热闹": [("热", "rè"), ("闹", "nao")],
    "喜欢": [("喜", "xǐ"), ("欢", "huan")],
    "看看": [("看", "kàn"), ("看", "kan")],
    "尝尝": [("尝", "cháng"), ("尝", "chang")],
    "说说": [("说", "shuō"), ("说", "shuo")],
    "陪陪": [("陪", "péi"), ("陪", "pei")],
    "试试": [("试", "shì"), ("试", "shi")],
    "角色": [("角", "jué"), ("色", "sè")],
    "都会": [("都", "dōu"), ("会", "huì")],
    "都在": [("都", "dōu"), ("在", "zài")],
    "都能": [("都", "dōu"), ("能", "néng")],
    "都是": [("都", "dōu"), ("是", "shì")],
    "都喜欢": [("都", "dōu"), ("喜", "xǐ"), ("欢", "huan")],
    "都": [("都", "dōu")],
    "很多": [("很", "hěn"), ("多", "duō")],
    "好多": [("好", "hǎo"), ("多", "duō")],
    "很多种": [("很", "hěn"), ("多", "duō"), ("种", "zhǒng")],
    "各种": [("各", "gè"), ("种", "zhǒng")],
    "这种": [("这", "zhè"), ("种", "zhǒng")],
    "打扫": [("打", "dǎ"), ("扫", "sǎo")],
    "收拾": [("收", "shōu"), ("拾", "shi")],
    "出去": [("出", "chū"), ("去", "qù")],
    "出来": [("出", "chū"), ("来", "lái")],
    "出现": [("出", "chū"), ("现", "xiàn")],
    "出差": [("出", "chū"), ("差", "chāi")],
    "发现": [("发", "fā"), ("现", "xiàn")],
    "还是": [("还", "hái"), ("是", "shì")],
    "还有": [("还", "hái"), ("有", "yǒu")],
    "还": [("还", "hái")],
    "觉得": [("觉", "jué"), ("得", "de")],
    "感觉": [("感", "gǎn"), ("觉", "jué")],
    "开心": [("开", "kāi"), ("心", "xīn")],
    "开玩笑": [("开", "kāi"), ("玩", "wán"), ("笑", "xiào")],
    "倒": [("倒", "dào")],
    "和": [("和", "hé")],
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

# Asset paths for Lesson 13
p39_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p39_photos.png")).replace("\\", "/")
p40_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p40_photo.png")).replace("\\", "/")
p43_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p43_photo.png")).replace("\\", "/")
p47_photo_p = os.path.abspath(os.path.join(CROPS_DIR, "p47_photo.png")).replace("\\", "/")
p50_photos_p = os.path.abspath(os.path.join(CROPS_DIR, "p50_photos.png")).replace("\\", "/")

# Exact Vocab lists from native scans
v_p41 = [
    ("①", "熊", "xióng", "n.", "bear"),
    ("②", "老虎", "lǎohǔ", "n.", "tiger"),
    ("③", "喊", "hǎn", "v.", "yell; call (a person)"),
    ("④", "级", "jí", "m.", "for grades, ranks, etc."),
    ("⑤", "树林", "shùlín", "n.", "woods"),
    ("⑥", "景区", "jǐngqū", "n.", "scenic spot"),
    ("⑦", "区", "qū", "n.", "area"),
    ("⑧", "美", "měi", "adj.", "beautiful"),
    ("⑨", "节假日", "jiéjiàrì", "n.", "festivals and holidays"),
    ("⑩", "千万", "qiānwàn", "adv.", "must"),
    ("⑪", "开玩笑", "kāi wánxiào", "", "treat casually; joke"),
]

v_p41_pn = [
    ("①", "东北虎", "Dōngběihǔ", "", "Siberian tiger"),
    ("②", "北京野生动物园", "Běijīng Yěshēng Dòngwùyuán", "", "Beijing Wildlife Park"),
]

v_p43 = [
    ("⑫", "月饼", "yuèbǐng", "n.", "moon cake"),
    ("⑬", "葡萄", "pútao", "n.", "grape"),
    ("⑭", "香", "xiāng", "adj.", "fragrant"),
    ("⑮", "街道", "jiēdào", "n.", "street"),
    ("⑯", "剧院", "jùyuàn", "n.", "theater"),
    ("⑰", "演出", "yǎnchū", "v.", "perform"),
    ("⑱", "赶", "gǎn", "v.", "happen to"),
    ("⑲", "巧", "qiǎo", "adj.", "opportune"),
]

v_p43_pn = [
    ("③", "中秋节", "Zhōngqiūjié", "", "Mid-Autumn Festival"),
    ("④", "加拿大", "Jiānádà", "", "Canada"),
]

v_p45 = [
    ("⑳", "之中", "zhīzhōng", "n.", "among"),
    ("㉑", "铁路", "tiělù", "n.", "railway"),
    ("㉒", "人员", "rényuán", "n.", "personnel"),
    ("㉓", "反向", "fǎnxiàng", "v.", "opposite direction"),
    ("㉔", "团圆", "tuányuán", "v.", "reunion"),
    ("㉕", "左右", "zuǒyòu", "n.", "about"),
    ("㉖", "大约", "dàyuē", "adv.", "approximately"),
    ("㉗", "烤", "kǎo", "v.", "roast"),
    ("㉘", "西红柿", "xīhóngshì", "n.", "tomato"),
    ("㉙", "出现", "chūxiàn", "v.", "appear"),
]

v_p47 = [
    ("㉚", "作为", "zuòwéi", "prep./v.", "as; regard as"),
    ("㉛", "传统", "chuántǒng", "adj./n.", "traditional; tradition"),
    ("㉜", "有着", "yǒuzhe", "v.", "have"),
    ("㉝", "意义", "yìyì", "n.", "significance"),
    ("㉞", "到来", "dàolái", "v.", "arrive"),
    ("㉟", "美食", "měishí", "n.", "delicacy"),
    ("㊱", "年夜饭", "niányèfàn", "n.", "Chinese New Year's Eve dinner"),
    ("㊲", "回忆", "huíyì", "v.", "call to mind"),
    ("㊳", "童年", "tóngnián", "n.", "childhood"),
    ("㊴", "记忆", "jìyì", "n.", "memory"),
    ("㊵", "已", "yǐ", "adv.", "already"),
    ("㊶", "中年", "zhōngnián", "n.", "middle age"),
    ("㊷", "仍然", "réngrán", "adv.", "still"),
    ("㊸", "兄弟", "xiōngdì", "n.", "brother(s)"),
]

v_p48_pn = [
    ("⑤", "元宵节", "Yuánxiāojié", "", "Lantern Festival"),
    ("⑥", "端午节", "Duānwǔjié", "", "Dragon Boat Festival"),
    ("⑦", "除夕", "Chúxī", "", "Spring Festival's Eve"),
    ("⑧", "春晚", "Chūnwǎn", "", "Spring Festival Gala"),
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
    font-size: 13.8px;
    line-height: 2.18;
    margin: 0 0.5px;
  }
  rt {
    font-size: 9px;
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
    margin: 10px 0 6px 0;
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
    padding: 7px 11px;
    margin-bottom: 10px;
    font-size: 12px;
  }
  .listen-header { font-weight: bold; color: #33691e; margin-bottom: 3px; }
  .listen-q { margin: 3px 0; }
  .listen-opts {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 3px;
    margin-left: 12px;
    color: #374151;
  }

  .text-container { display: flex; gap: 12px; margin-bottom: 8px; }
  .text-body { flex: 1.35; }
  .text-sidebar {
    flex: 0.95;
    background: #fdfbf7;
    border: 1px solid #f0e6d2;
    border-radius: 6px;
    padding: 8px 10px;
  }

  .dialogue-turn { margin-bottom: 6px; line-height: 2.05; font-size: 12.8px; }
  .d-role { font-weight: bold; color: #2e7d32; margin-right: 4px; display: inline-block; }

  .prose-text {
    line-height: 2.1;
    font-size: 12.8px;
    text-indent: 2em;
    margin-bottom: 6px;
  }

  .vocab-box {
    background: #fdfbf7;
    border: 1px solid #f0e6d2;
    border-radius: 6px;
    padding: 7px 11px;
    margin-bottom: 8px;
  }
  .vocab-table { width: 100%; border-collapse: collapse; font-size: 11.3px; line-height: 1.35; }
  .vocab-table td { padding: 2.5px 2px; vertical-align: top; }
  .v-num { width: 16px; color: #2e7d32; font-weight: bold; }
  .v-han { font-weight: bold; color: #1a202c; white-space: nowrap; }
  .v-py { color: #2e7d32; white-space: nowrap; padding-left: 4px !important; }
  .v-pos { color: #718096; font-style: italic; white-space: nowrap; }
  .v-eng { color: #4b5563; font-size: 10.6px; }
  .v-divider { width: 10px; border-left: 1px dashed #cbd5e0; }

  .classroom-card {
    background: #f9fbf9;
    border: 1px solid #d4ecd5;
    border-radius: 6px;
    padding: 9px 12px;
    margin-top: 8px;
    margin-bottom: 8px;
  }
  .cr-title { font-weight: bold; color: #1b5e20; font-size: 13.2px; margin-bottom: 4px; }
  .cr-desc { font-size: 11.6px; line-height: 1.48; color: #374151; margin-bottom: 5px; }
  .cr-example { font-size: 12.2px; line-height: 1.98; margin: 2px 0; padding-left: 10px; border-left: 2px solid #81c784; }

  .ex-block { margin-bottom: 8px; }
  .ex-num { font-weight: bold; color: #2e7d32; margin-bottom: 3px; font-size: 12.5px; }
  .word-bank {
    background: #f0fdf4;
    border: 1px dashed #86efac;
    padding: 5px 10px;
    border-radius: 6px;
    margin: 4px 0 6px 0;
    text-align: center;
    font-size: 12.2px;
    color: #166534;
  }
  .fill-item { margin: 4px 0; line-height: 1.9; font-size: 12.3px; }
  .blank {
    display: inline-block;
    border-bottom: 1px solid #1a202c;
    min-width: 65px;
    height: 16px;
    margin: 0 3px;
    vertical-align: bottom;
  }

  .sum-table { width: 100%; border-collapse: collapse; font-size: 11.6px; margin-top: 8px; }
  .sum-table th { background: #e8f5e9; color: #1b5e20; border: 1px solid #c8e6c9; padding: 7px 6px; text-align: center; }
  .sum-table td { border: 1px solid #e0e0e0; padding: 7px 8px; vertical-align: middle; }
  .st-content { width: 55%; font-size: 11.5px; line-height: 1.5; }
  .st-opt { width: 15%; text-align: center; color: #4a5568; }
"""

def page_025_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="lesson-banner">
        <div class="lb-num">LESSON 13</div>
        <div class="lb-title-zh">{to_ruby("美好的日子")}</div>
        <div class="lb-title-en">Wonderful days</div>
      </div>

      <div class="objectives-card">
        <div class="obj-title">🎯 {to_ruby("目标 Objectives")}</div>
        <div class="obj-item">
          • {to_ruby("能够听懂并交流节日生活方面的话题。")}
          <span class="en">Be able to understand and discuss topics related to holiday life.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("能够口头或书面表达节日特点、节日活动等内容。")}
          <span class="en">Be able to describe the characteristics of festivals and related activities orally or in writing.</span>
        </div>
        <div class="obj-item">
          • {to_ruby("了解中国人特别重视传统节日背后的文化内涵。")}
          <span class="en">Understand the cultural significance of traditional Chinese festivals and why they are so highly valued.</span>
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
          <img src="{p39_photos_p}" style="width: 92%; max-height: 195px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="display: flex; justify-content: space-around; font-size: 12.2px; margin-top: 6px;">
          <span>A {to_ruby("兄弟")} (xiōngdì)</span>
          <span>B {to_ruby("老虎")} (lǎohǔ)</span>
          <span>C {to_ruby("树林")} (shùlín)</span>
          <span>D {to_ruby("葡萄")} (pútao)</span>
          <span>E {to_ruby("月饼")} (yuèbǐng)</span>
          <span>F {to_ruby("喊")} (hǎn)</span>
        </div>
      </div>

      <div class="warmup-box">
        <div class="warmup-sub">
          2. {to_ruby("两人一组，根据实际情况互相问答。")}
          <span class="warmup-sub-en">Work in pairs and ask each other questions based on real-life situations.</span>
        </div>
        <div style="font-size: 12.3px; line-height: 1.8; color: #2d3748; padding-left: 8px;">
          <div>(1) {to_ruby("你的国家有哪些重要节日？这些节日到来时人们会吃什么美食？")}</div>
          <div>(2) {to_ruby("你和兄弟姐妹或者好朋友节假日在一起时都会做些什么？")}</div>
        </div>
      </div>

      <div class="page-footer">025</div>
    </div>
    """

def page_026_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第13课</span> • <span>美好的日子</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 1</span>
        <span>{to_ruby("课文 1 Text 1")}</span>
      </div>

      <div style="font-size: 12px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("六一儿童节，刘明、王一雪带刘小明到北京野生动物园看动物，他们先坐车进入猛兽区。")}<br>
        <span style="font-size: 10.8px; color: #718096;">On Children's Day, Liu Ming and Wang Yixue took Liu Xiaoming to Beijing Wildlife Park to see the animals. They first took the safari vehicle into the predator area.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 13-1</div>
        <div class="listen-q">
          (1) {to_ruby("王一雪提醒小明：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("别害怕")}</div>
            <div>B {to_ruby("不要吃东西")}</div>
            <div>C {to_ruby("看看熊和老虎")}</div>
            <div>D {to_ruby("不要总是大喊")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("刘明觉得景区怎么样？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("游客很多")}</div>
            <div>B {to_ruby("门票便宜")}</div>
            <div>C {to_ruby("又大又美")}</div>
            <div>D {to_ruby("饭馆很多")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("刘小明：")}</span>{to_ruby("爸爸、妈妈，快看，熊和老虎都在这儿呢！")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("小明，注意安全，不要一直大喊！")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("刘明：")}</span>{to_ruby("你们看，那个叫东北虎，是国家一级保护动物。那边树林里还有很多动物呢。")}
          </div>
          <div class="dialogue-turn">
            <span class="d-role">{to_ruby("刘小明：")}</span>{to_ruby("咱们都能看到吧？")}
          </div>
        </div>
        <div style="flex: 0.9; text-align: center;">
          <img src="{p40_photo_p}" style="width: 100%; max-height: 215px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-top: 2px;">
        <div class="dialogue-turn">
          <span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("对。景区的车每到一个动物区都会停一会儿，让人们能近距离看看这些动物。")}
        </div>
        <div class="dialogue-turn">
          <span class="d-role">{to_ruby("刘明：")}</span>{to_ruby("真不错，这景区真大、真美！我知道北京野生动物园很大，可怎么也没想到这么大！")}
        </div>
        <div class="dialogue-turn">
          <span class="d-role">{to_ruby("王一雪：")}</span>{to_ruby("这里有几千只动物呢，能不大吗？现在是节假日，人多。小明，一会儿千万别跑丢了，我可不是开玩笑呢。")}
        </div>
      </div>

      <div class="page-footer">026</div>
    </div>
    """

def page_027_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.2px; margin-bottom: 4px;">{to_ruby("生词 New Words 13-2")}</div>
        {fmt_vocab_table(v_p41, cols=1)}
        <div style="margin-top: 5px; padding-top: 4px; border-top: 1px dashed #e2e8f0;">
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.5px; margin-bottom: 2px;">{to_ruby("专有名词 Proper Nouns")}</div>
          {fmt_vocab_table(v_p41_pn, cols=1)}
        </div>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("小明在北京野生动物园里先看到了什么动物？")}<br>
          (2) {to_ruby("北京野生动物园有多少只动物？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.98; font-size: 12.2px; background: #f8fafc; border-radius: 6px; padding: 8px 10px;">
          {to_ruby("六一儿童（értóng, children）节，刘明、王一雪带儿子刘小明到北京野生动物园游玩。在动物园里，小明兴奋地喊着：“爸爸、妈妈，快看，……！”王一雪让他注意安全，……。刘明说，他们看到的老虎叫……，是国家……。刘明还说，那边树林里……。小明很想看到那些动物，王一雪告诉他，景区的车……都会停一会儿，让人们能近距离……。北京野生动物园很大，刘明说他怎么也没……。王一雪说，这里有……呢。同时，王一雪也提醒小明，节假日人多，千万……。")}
        </div>
      </div>

      <div class="page-footer">027</div>
    </div>
    """

def page_028_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第13课</span> • <span>美好的日子</span>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">1. {to_ruby("固定格式“怎么都/也+不/没……”")} Fixed Pattern "怎么都/也+不/没……"</div>
        <div class="cr-desc">
          {to_ruby("固定格式“怎么都/也+不/没……”表示想尽办法也达不到某个结果，有时也用来表示吃惊、没想到。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The fixed pattern "怎么都/也+不/没……" indicates that one cannot achieve a certain result no matter how hard one tries. Sometimes it is also used to express surprise and disbelief. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("我知道北京野生动物园很大，可怎么也没想到这么大！")}<br>
          (2) {to_ruby("她在包里找了半天，怎么都没找到，真奇怪。")}<br>
          (3) {to_ruby("我们想看那只熊猫，在动物园等了两个多小时，可是它怎么都不出来。")}
        </div>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 4px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 1.95;">
          <div>(1) A：{to_ruby("我一直想买这种茶，去店里买了几次，")} <span class="blank" style="min-width: 140px;"></span>。</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("最近天热，买这种茶的人太多了。")}</div>
          <div>(2) A：{to_ruby("我想了半天，")} <span class="blank" style="min-width: 160px;"></span>。</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("你们好长时间没见了，突然想不起来他叫什么也能理解。")}</div>
          <div>(3) A：{to_ruby("这道题太难了，我做了好久，")} <span class="blank" style="min-width: 150px;"></span>。</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("是吗？我来试试，看能不能做出来。")}</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 2</span>
        <span>{to_ruby("课文 2 Text 2")}</span>
      </div>

      <div style="font-size: 12px; color: #4a5568; margin-bottom: 6px; font-style: italic;">
        {to_ruby("在王一飞家，王一飞夫妇邀请白家月、安妮和陈天中过中秋节。")}<br>
        <span style="font-size: 10.8px; color: #718096;">At Wang Yifei's home, she and her husband were hosting Bai Jiayue, Annie, and Chen Tianzhong for the Mid-Autumn Festival.</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听对话，选择正确答案。")} Listen to the dialogue and choose the correct answer. 13-3</div>
        <div class="listen-q">
          (1) {to_ruby("王一飞和杨同乐准备了什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("月饼、葡萄和苹果")}</div>
            <div>B {to_ruby("葡萄、西瓜和苹果")}</div>
            <div>C {to_ruby("月饼、苹果、西瓜和茶")}</div>
            <div>D {to_ruby("月饼、葡萄、西瓜和茶")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("李文为什么没来？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("在学校学习")}</div>
            <div>B {to_ruby("去买水果了")}</div>
            <div>C {to_ruby("要给爷爷过生日")}</div>
            <div>D {to_ruby("和同事一起过节")}</div>
          </div>
        </div>
      </div>

      <div class="page-footer">028</div>
    </div>
    """

def page_029_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="text-container" style="margin-bottom: 4px;">
        <div class="text-body" style="flex: 1.45;">
          <div class="dialogue-turn"><span class="d-role">{to_ruby("王一飞：")}</span>{to_ruby("来，大家快吃月饼，这儿还有葡萄、西瓜。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("这是今年的新茶，你们也尝尝。")}</div>
          <div class="dialogue-turn"><span class="d-role">{to_ruby("陈天中：")}</span>{to_ruby("好的。这茶闻着真香！")}</div>
        </div>
        <div style="flex: 0.85; text-align: center;">
          <img src="{p43_photo_p}" style="width: 100%; max-height: 120px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("我还是第一次在中国过中秋节呢。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("安妮：")}</span>{to_ruby("我在加拿大时和中国朋友一起过过中秋节。我记得那天，外面的街道、剧院有很多演出活动。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("王一飞：")}</span>{to_ruby("在中国，每年中秋节都会举办很多活动，而且这几年一年比一年热闹。对了，家月，今天是李文爷爷的生日，李文来不了了，你就多吃一块月饼吧。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("白家月：")}</span>{to_ruby("谢谢，那我就不客气了。")}</div>
        <div class="dialogue-turn"><span class="d-role">{to_ruby("杨同乐：")}</span>{to_ruby("中秋节和生日赶在了一块儿，真巧、真好！中秋节多陪陪家人也是应该的。")}</div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 13-4")}</div>
        {fmt_vocab_table(v_p43, cols=1)}
        <div style="margin-top: 4px; padding-top: 3px; border-top: 1px dashed #e2e8f0;">
          <div style="font-weight: bold; color: #2e7d32; font-size: 11.3px; margin-bottom: 2px;">{to_ruby("专有名词 Proper Nouns")}</div>
          {fmt_vocab_table(v_p43_pn, cols=1)}
        </div>
      </div>

      <div class="page-footer">029</div>
    </div>
    """

def page_030_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第13课</span> • <span>美好的日子</span>
      </div>

      <div style="font-size: 12.5px; line-height: 1.85; margin-bottom: 12px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("分角色朗读对话。")} Role-play the dialogue.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("白家月以前在中国过过中秋节吗？")}<br>
          (2) {to_ruby("在加拿大，安妮和中国朋友过中秋节时那里有什么活动？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">2. {to_ruby("固定格式“一+量词+比+一+量词”")} Fixed Pattern "一+Measure Word+比+一+Measure Word"</div>
        <div class="cr-desc">
          {to_ruby("固定格式“一+量词+比+一+量词”表示比较。两个或多个事物进行比较，强调后一个比前一个程度更深。常和形容词搭配，构成“一+量词+比+一+量词+形容词”结构。例如：")}<br>
          <span style="font-size: 11px; color: #718096;">The fixed pattern "一+Measure Word+比+一+Measure Word" is used for comparison. It compares two or more things, emphasizing that each subsequent one displays a higher degree of a quality than the previous one. It often collocates with adjectives to form the structure "一+Measure Word+比+一+Measure Word+Adjective". For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("在中国，每年中秋节都会举办很多活动，而且这几年一年比一年热闹。")}<br>
          (2) {to_ruby("夏天快到了，天气也一天比一天热。")}<br>
          (3) {to_ruby("这家店里的杯子一个比一个漂亮，我都不知道选哪个了。")}
        </div>
      </div>

      <div style="margin-top: 10px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.8px; margin-bottom: 6px;">■ {to_ruby("完成对话。")} Complete the dialogues.</div>
        <div style="padding-left: 8px; font-size: 12.5px; line-height: 2.15;">
          <div>(1) A：{to_ruby("这儿的衣服怎么样？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("很不错，可以说，")} <span class="blank" style="min-width: 150px;"></span> {to_ruby("漂亮。")}</div>
          <div>(2) A：{to_ruby("你那里的天气怎么样？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("现在进入冬天了，")} <span class="blank" style="min-width: 180px;"></span>。</div>
          <div>(3) A：{to_ruby("他们中文学得怎么样？")}</div>
          <div style="padding-left: 24px; color: #4a5568;">B：{to_ruby("不错，感觉")} <span class="blank" style="min-width: 190px;"></span>。</div>
        </div>
      </div>

      <div class="page-footer">030</div>
    </div>
    """

def page_031_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 3</span>
        <span>{to_ruby("中秋节的“反向团圆” The Mid-Autumn “Reverse Reunion”")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">🎧 {to_ruby("听课文，选择正确答案。")} Listen to the text and choose the correct answer. 13-5</div>
        <div class="listen-q">
          (1) {to_ruby("周力不能回家过中秋节，是因为：")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("不想回家")}</div>
            <div>B {to_ruby("工作需要")}</div>
            <div>C {to_ruby("没买到车票")}</div>
            <div>D {to_ruby("想去外地过节")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("中秋节这天，周力的父母为儿子做了什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("买月饼")}</div>
            <div>B {to_ruby("打扫卫生")}</div>
            <div>C {to_ruby("买了一件上衣")}</div>
            <div>D {to_ruby("做了一桌饭菜")}</div>
          </div>
        </div>
      </div>

      <div style="margin: 8px 0 10px 0;">
        <p class="prose-text">
          {to_ruby("中秋节时中国人一般都会回家过节。但是有些人由于工作需要，不能回家，只能一个人留在工作的地方过节。周力就是这些人中的一位。他是一名铁路工作人员，今年中秋假期，要负责铁路安全检查。")}
        </p>
        <p class="prose-text">
          {to_ruby("周力的父母知道儿子这次不能回家后，就决定来一次“反向团圆”。早上五点左右他们就坐上了高铁，大约七点就来到了儿子工作的城市。在儿子家，他们做了一桌儿子爱吃的饭菜，有烤肉、烤鱼、饺子等等，还有西红柿鸡蛋汤。周力下班回家，看到一桌子饭菜和突然出现的父母，他感觉特别幸福。")}
        </p>
        <p class="prose-text">
          {to_ruby("这个中秋节，地点变了，但爱没变。")}
        </p>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 13-6")}</div>
        {fmt_vocab_table(v_p45, cols=2)}
      </div>

      <div class="page-footer">031</div>
    </div>
    """

def page_032_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第13课</span> • <span>美好的日子</span>
      </div>

      <div style="font-size: 12.2px; line-height: 1.75; margin-bottom: 10px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748; margin-bottom: 5px;">
          (1) {to_ruby("“反向团圆”是什么意思？")}<br>
          (2) {to_ruby("周力为什么感觉特别幸福？")}
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 3px;">■ {to_ruby("根据给出的提示复述课文。")} Retell the text using the provided prompts.</div>
        <div style="color: #4a5568; line-height: 1.92; font-size: 12px; background: #f8fafc; border-radius: 6px; padding: 7px 10px;">
          {to_ruby("中秋节时中国人一般都……。但是有些人由于……，不能回家，只能一个人……过节。周力就是……。他是……，今年中秋假期，要负责……。")}<br>
          {to_ruby("周力的父母知道周力……后，就决定来一次……。早上五点左右他们就……，大约七点就来到了……。在儿子家，他们做了一桌……，有……等等，还有……。周力下班回家，看到……，他感觉特别幸福。这个中秋节，地点……，但……。")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">3. {to_ruby("用“大约”“左右”表示概数")} Expressing Approximations Using "大约" and "左右"</div>
        <div class="cr-desc">
          {to_ruby("“大约”“左右”表示大概、不确定，有多种用法，本课用在时间词语前边或后边，表示时间上的概数。“大约”用在时间词语前边，“左右”用在时间词语后边。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The words "大约" and "左右" indicate approximation or uncertainty and have multiple usages. In this lesson, they are used before or after time words to indicate an approximate time. "大约" is placed before the time word, while "左右" is placed after it. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("早上五点左右他们就坐上了高铁，大约七点就来到了儿子工作的城市。")}<br>
          (2) {to_ruby("我中午十二点左右到你们学校，和大家一起去食堂吃饭。")}<br>
          (3) {to_ruby("昨天飞机晚点，我晚上大约十点半才到家。")}
        </div>
      </div>

      <div style="margin-top: 6px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.5px; margin-bottom: 4px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12.2px; line-height: 2.0;">
          <div>(1) {to_ruby("咱们")} <span class="blank" style="min-width: 150px;"></span> {to_ruby("门口见吧，然后一起进去看演出。（剧院）")}</div>
          <div>(2) {to_ruby("这只老虎")} <span class="blank" style="min-width: 220px;"></span>。（{to_ruby("出现")}）</div>
          <div>(3) {to_ruby("我们明天晚上")} <span class="blank" style="min-width: 140px;"></span>， <span class="blank" style="min-width: 150px;"></span>。（{to_ruby("千万")}）</div>
        </div>
      </div>

      <div class="page-footer">032</div>
    </div>
    """

def page_033_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">课文 4</span>
        <span>{to_ruby("节日的美好记忆 Wonderful Memories of Festivals")}</span>
      </div>

      <div class="listen-box">
        <div class="listen-header">⏱️ {to_ruby("快速阅读短文，选择正确答案。")} Read the passage quickly and choose the correct answer. 13-7</div>
        <div class="listen-q">
          (1) {to_ruby("下列哪个节日没有提到？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("春节")}</div>
            <div>B {to_ruby("元宵节")}</div>
            <div>C {to_ruby("端午节")}</div>
            <div>D {to_ruby("六一儿童节")}</div>
          </div>
        </div>
        <div class="listen-q">
          (2) {to_ruby("根据课文，春节到来时，人们会做什么？")}（ &nbsp;&nbsp; ）
          <div class="listen-opts">
            <div>A {to_ruby("准备美食")}</div>
            <div>B {to_ruby("外出看花")}</div>
            <div>C {to_ruby("出去旅游")}</div>
            <div>D {to_ruby("照顾孩子")}</div>
          </div>
        </div>
      </div>

      <div class="text-container">
        <div class="text-body" style="flex: 1.4;">
          <p class="prose-text">
            {to_ruby("中国有很多节日，比如春节、元宵节、端午节、中秋节等。")}
          </p>
          <p class="prose-text">
            {to_ruby("作为一年里最重要的传统节日，春节对中国人来说有着特别的意义。春节到来时，人们不管在哪里，都想回家过年。春节前也最忙，既要收拾房子、打扫卫生，又要准备各种美食。除夕这天晚上，一家人一边吃年夜饭，一边看春晚。零点一到，大家互相祝新年快乐，到处都是幸福的笑声。")}
          </p>
          <p class="prose-text">
            {to_ruby("每当回忆起童年，我最美好的记忆很多也发生在过年时。虽然现在已人到中年，离开了家，但是春节仍然是我最喜欢的节日，过年时也更想父母、兄弟姐妹。")}
          </p>
        </div>
        <div style="flex: 0.75; text-align: center;">
          <img src="{p47_photo_p}" style="width: 100%; max-height: 150px; object-fit: cover; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12px; margin-bottom: 3px;">{to_ruby("生词 New Words 13-8")}</div>
        {fmt_vocab_table(v_p47, cols=2)}
      </div>

      <div class="page-footer">033</div>
    </div>
    """

def page_034_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第13课</span> • <span>美好的日子</span>
      </div>

      <div class="vocab-box">
        <div style="font-weight: bold; color: #2e7d32; font-size: 11.8px; margin-bottom: 2px;">{to_ruby("专有名词 Proper Nouns")}</div>
        {fmt_vocab_table(v_p48_pn, cols=1)}
      </div>

      <div style="font-size: 12.2px; line-height: 1.7; margin-bottom: 6px;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("大声朗读课文。")} Read the text aloud.</div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 2px;">■ {to_ruby("根据课文内容回答问题。")} Answer the questions according to the text.</div>
        <div style="padding-left: 12px; color: #2d3748;">
          (1) {to_ruby("为什么说春节对中国人来说有着特别的意义？")}<br>
          (2) {to_ruby("春节为什么一直是他最喜欢的节日？")}
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">小语讲堂</span>
        <span>{to_ruby("小语讲堂 Xiaoyu's Classroom")}</span>
      </div>

      <div class="classroom-card">
        <div class="cr-title">4. {to_ruby("介词“作为”")} Preposition "作为"</div>
        <div class="cr-desc">
          {to_ruby("介词“作为”表明人的某种身份或事物的某种性质，它不能单独做句子成分，必须和后边的词组合。例如：")}<br>
          <span style="font-size: 10.8px; color: #718096;">The preposition "作为" indicates a person's identity or the nature of something. It cannot stand alone as a sentence element and must be combined with the words that follow it. For example:</span>
        </div>
        <div class="cr-example">
          (1) {to_ruby("作为一年里最重要的传统节日，春节对中国人来说有着特别的意义。")}<br>
          (2) {to_ruby("作为新产品，这个手机不仅样子好看，价格也不高。")}<br>
          (3) {to_ruby("作为好朋友，我们一直互相关心、互相帮助。")}
        </div>
      </div>

      <div style="margin-bottom: 8px;">
        <div style="font-weight: bold; color: #2e7d32; font-size: 12.3px; margin-bottom: 3px;">■ {to_ruby("完成句子。")} Complete the sentences.</div>
        <div style="padding-left: 8px; font-size: 12px; line-height: 1.9;">
          <div>(1) {to_ruby("作为父母，")} <span class="blank" style="min-width: 240px;"></span>。</div>
          <div>(2) <span class="blank" style="min-width: 180px;"></span>，{to_ruby("我必须请你尝尝北京烤鸭。")}</div>
          <div>(3) <span class="blank" style="min-width: 180px;"></span>，{to_ruby("我支持你的决定。")}</div>
        </div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">综合练习</span>
        <span>{to_ruby("综合练习 Comprehensive Exercises")}</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">1. {to_ruby("选词填空。")} Choose the proper words to fill in the blanks.</div>
        <div class="word-bank">
          A {to_ruby("仍然")} &nbsp;&nbsp; B {to_ruby("已")} &nbsp;&nbsp; C {to_ruby("香")} &nbsp;&nbsp; D {to_ruby("之中")} &nbsp;&nbsp; E {to_ruby("有着")} &nbsp;&nbsp; F {to_ruby("出现")}
        </div>
        <div class="fill-item">(1) {to_ruby("西安也是一座")} <span class="blank"></span> {to_ruby("三千多年历史的城市，欢迎您参观游玩。")}</div>
      </div>

      <div class="page-footer">034</div>
    </div>
    """

def page_035_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="ex-block">
        <div class="fill-item">(2) {to_ruby("他")} <span class="blank"></span> {to_ruby("在中国生活二十年了，生活习惯和我们没什么不同。")}</div>
        <div class="fill-item">(3) {to_ruby("有妈妈细心照顾，孩子们每天都生活在幸福")} <span class="blank"></span>。</div>
        <div class="fill-item">(4) {to_ruby("妈妈终于")} <span class="blank"></span> {to_ruby("在车站出口，孩子们开心极了。")}</div>
        <div class="fill-item">(5) {to_ruby("虽然遇到了很大困难，他")} <span class="blank"></span> {to_ruby("坚持下来了。")}</div>
        <div class="fill-item">(6) {to_ruby("这是什么咖啡？闻起来真")} <span class="blank"></span>！</div>
      </div>

      <div class="ex-block" style="margin-top: 6px;">
        <div class="word-bank">
          A {to_ruby("到来")} &nbsp;&nbsp; B {to_ruby("老虎")} &nbsp;&nbsp; C {to_ruby("喊")} &nbsp;&nbsp; D {to_ruby("回忆")} &nbsp;&nbsp; E {to_ruby("千万")} &nbsp;&nbsp; F {to_ruby("巧")}
        </div>
        <div class="fill-item">(7) A：{to_ruby("你去的那家动物园有")} <span class="blank"></span> {to_ruby("吗？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("有，还有熊、大熊猫等好多种动物呢。")}</div>
        <div class="fill-item">(8) A：{to_ruby("虽然离开家已四十年，但我还会经常")} <span class="blank"></span> {to_ruby("起小时候在家时的生活。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我也是，年龄越大越想家。")}</div>
        <div class="fill-item">(9) A：{to_ruby("明天的活动你们一定要来，")} <span class="blank"></span> {to_ruby("别忘了。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("好的，放心吧，我们会来的。")}</div>
        <div class="fill-item">(10) A：{to_ruby("我刚才")} <span class="blank"></span> {to_ruby("了你几遍，你都没看我。")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("对不起，我戴着耳机呢，没听见。")}</div>
        <div class="fill-item">(11) A：{to_ruby("没想到咱们在机场遇见了，真是太")} <span class="blank"></span> {to_ruby("了。我去北京，你呢？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("是啊，我也去北京出差。")}</div>
        <div class="fill-item">(12) A：{to_ruby("小雨，你的生日快到了。生日")} <span class="blank"></span> {to_ruby("时，你想要什么礼物？")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B：{to_ruby("我想要一个大蛋糕。")}</div>
      </div>

      <div class="ex-block" style="margin-top: 8px;">
        <div class="ex-num">2. {to_ruby("选择合适的内容完成短文。")} Choose the appropriate options to complete the passage.</div>
        <div class="word-bank" style="text-align: left; padding: 5px 12px; font-size: 11.8px; line-height: 1.55;">
          A {to_ruby("兄弟姐妹都离开了家")} &nbsp;&nbsp; B {to_ruby("很难见面")} &nbsp;&nbsp; C {to_ruby("小时候喜欢过节")} &nbsp;&nbsp; D {to_ruby("一家人聚在一起")}
        </div>
        <div style="font-size: 12px; line-height: 1.88; color: #2d3748; background: #fafafa; border: 1px solid #e2e8f0; border-radius: 6px; padding: 7px 10px;">
          {to_ruby("冬冬从小到大都喜欢过节，特别是春节和元宵节。")} <span class="blank"></span>{to_ruby("是因为可以吃到很多好吃的。长大后，")} <span class="blank"></span>{to_ruby("，去外地上大学、工作。平时大家很忙，")} <span class="blank"></span>{to_ruby("，但一到重要节日，在外地的兄弟姐妹就都回来了，和父母一起过节，")} <span class="blank"></span>{to_ruby("，特别热闹，也特别开心。")}
        </div>
      </div>

      <div class="page-footer">035</div>
    </div>
    """

def page_036_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar-alt">
        <span>第13课</span> • <span>美好的日子</span>
      </div>

      <div class="ex-block">
        <div class="ex-num">3. {to_ruby("看图，用词语造句。")} Look at the pictures and write sentences using the given words.</div>
        <div style="text-align: center; margin: 8px 0;">
          <img src="{p50_photos_p}" style="width: 95%; max-height: 165px; object-fit: contain; border-radius: 6px; border: 1px solid #e0e0e0;" />
        </div>
        <div style="padding-left: 10px; line-height: 2.1; font-size: 12.5px; margin-bottom: 14px;">
          <div>(1) {to_ruby("剧院：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(2) {to_ruby("景区：")} <span class="blank" style="min-width: 360px;"></span></div>
          <div>(3) {to_ruby("节假日：")} <span class="blank" style="min-width: 350px;"></span></div>
        </div>
      </div>

      <div class="sec-heading" style="margin-top: 12px;">
        <span class="sec-badge">任务活动</span>
        <span>{to_ruby("任务活动 Task-Based Activities")}</span>
      </div>

      <div style="font-size: 12.3px; line-height: 1.75; color: #374151;">
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("小组讨论 Group Discussion")}</div>
        <div style="margin-bottom: 12px; padding-left: 8px;">
          {to_ruby("三至四人一组，每人介绍一个你最喜欢的节日，说说为什么喜欢，过节时你都会做什么，等等。讨论后，每人再向大家介绍小组中另一位同学最喜欢的节日。")}<br>
          <span style="color: #718096; font-size: 11px;">Work in groups of three or four. Each person shares their favorite festival, explaining why they like it, what they do during the festival, and so on. After the discussion, each person introduces another group member's favorite festival to the class.</span>
        </div>
        <div style="font-weight: bold; color: #2e7d32; margin-bottom: 4px;">■ {to_ruby("写作 Writing")}</div>
        <div style="padding-left: 8px;">
          {to_ruby("在你的国家，你最喜欢过什么节？请写一篇短文，说说过节时发生的故事，不少于140字。")}<br>
          <span style="color: #718096; font-size: 11px;">Which festival in your country do you like to celebrate the most? Please write a short passage sharing a story from your experience during the festival. It should be at least 140 characters.</span>
        </div>
      </div>

      <div class="page-footer">036</div>
    </div>
    """

def page_037_html():
    return f"""
    <div class="page-sheet">
      <div class="header-bar">
        <div class="hb-title">{to_ruby("第13课 美好的日子")}</div>
        <div class="hb-pinyin">Dì-13 Kè Měihǎo de Rìzi</div>
      </div>

      <div class="sec-heading">
        <span class="sec-badge">学习小结</span>
        <span>{to_ruby("学习小结 Learning Summary")}</span>
      </div>

      <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; font-size: 12.2px; line-height: 1.75; color: #2d3748; margin-bottom: 10px;">
        <p style="margin: 0 0 6px 0;">
          {to_ruby("本课你学得怎么样？记住了多少词汇？“小语讲堂”里的语言点你会用了吗？关于美好的日子这一话题，你能表达了吗？请想一想，填写下边的表格：")}
        </p>
        <p style="margin: 0; color: #718096; font-size: 11px; line-height: 1.45;">
          How much did you learn in this lesson? How many words do you remember? Can you apply the language points in “Xiaoyu's Classroom”? Can you communicate effectively on the topic of wonderful days? Please reflect on these questions and complete the table below:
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
              {to_ruby("能使用本课“景区、节假日、剧院、中秋节、美食、回忆”等词语，谈论关于美好日子的话题。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to use key vocabulary from this lesson, such as “景区”, “节假日”, “剧院”, “中秋节”, “美食”, and “回忆”, to discuss the topic of wonderful days.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能理解并运用“怎么都/也+不/没……”“一+量词+比+一+量词”“大约”“左右”“作为”等语言点。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to understand and apply language points such as “怎么都/也+不/没……”, “一+Measure Word+比+一+Measure Word”, “大约”, “左右”, and “作为”.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
          <tr>
            <td class="st-content">
              {to_ruby("能介绍一些节日以及节日里发生的有趣的故事。")}<br>
              <span style="font-size: 10.5px; color: #6b7280;">Be able to introduce some festivals and share interesting stories that take place during them.</span>
            </td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
            <td class="st-opt">⬜</td>
          </tr>
        </tbody>
      </table>

      <div class="page-footer">037</div>
    </div>
    """

def build_lesson_13():
    pages_html = [
        page_025_html(),
        page_026_html(),
        page_027_html(),
        page_028_html(),
        page_029_html(),
        page_030_html(),
        page_031_html(),
        page_032_html(),
        page_033_html(),
        page_034_html(),
        page_035_html(),
        page_036_html(),
        page_037_html(),
    ]
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>HSK 4B - Lesson 13 (Pages 39 to 51)</title>
  <style>
{css_shared}
  </style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>"""

    html_file = os.path.join(WORK_DIR, "lesson_13_all.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved full HTML: {html_file}")

    out_pdf = os.path.join(OUT_DIR, "HSK4B_Lesson_13_Pinyin.pdf")
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    print(f"Running Edge print-to-pdf for 13 pages (Lesson 13)...")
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
            pix.save(os.path.join(WORK_DIR, f"lesson13_page_{i+1:02d}.png"))
        doc.close()
    else:
        print("ERROR: Output PDF was not created!")

if __name__ == "__main__":
    build_lesson_13()
