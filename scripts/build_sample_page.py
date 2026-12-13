# -*- coding: utf-8 -*-
"""Generate trial test PDF for Page 12 (HSK 4A Text 1) with Ruby Pinyin."""
import os
import re
import subprocess
import pymupdf
import pypinyin

WORK_DIR = r"D:\hsk_pinyin\work"
OUT_DIR = r"D:\hsk_pinyin\out"
CROPS_DIR = r"D:\hsk_pinyin\work\crops"
os.makedirs(OUT_DIR, exist_ok=True)

# Custom overrides for special words or polyphones to ensure 100% textbook accuracy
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
    "角色": [("角", "jué"), ("色", "sè")],
    "了": [("了", "le")],
    "的": [("的", "de")],
    "给": [("给", "gěi")],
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

# Pre-convert vocabulary
vocab_items = [
    ("①", "签证", "qiānzhèng", "n.", "visa"),
    ("②", "入学", "rùxué", "v.", "enter a school/college"),
    ("③", "通知", "tōngzhī", "v./n.", "notify (sb of sth); notice"),
    ("④", "证件", "zhèngjiàn", "n.", "papers"),
    ("⑤", "材料", "cáiliào", "n.", "reference material; material"),
    ("⑥", "证", "zhèng", "n.", "certificate"),
    ("⑦", "任何", "rènhé", "pron.", "any"),
]

vocab_rows_html = ""
for num, han, py, pos, eng in vocab_items:
    vocab_rows_html += f"""
    <tr>
        <td class="v-num">{num}</td>
        <td class="v-han">{han}</td>
        <td class="v-py">{py}</td>
        <td class="v-pos">{pos}</td>
        <td class="v-eng">{eng}</td>
    </tr>
    """

# Dialogues
d1_spk = "老师"
d1_txt = "你们好，欢迎来到中国留学！请把护照、签证和入学通知书给我。"

d2_spk = "白家月"
d2_txt = "好的。这是我们的证件和材料。"

d_inter = "(几分钟后。)"

d3_spk = "老师"
d3_txt = "办好了，这是你们的学生证，下周一开始上课。先试听两周，然后在这选课。"

d4_spk = "白家月、陈天中"
d4_txt = "谢谢老师。"

d5_spk = "老师"
d5_txt = "不客气，你们以后有任何问题都可以来找我。"

# Exercise 1 & 2
ex1_title = "听对话，选择正确答案。"
ex1_en = "Listen to the dialogue and choose the correct answer. 🔊 1-1"

q1_txt = "(1) 老师给白家月什么了？ (   )"
q1_opts = [("A", "护照"), ("B", "签证"), ("C", "学生证"), ("D", "入学通知书")]

q2_txt = "(2) 他们什么时候开始上课？ (   )"
q2_opts = [("A", "今天"), ("B", "明天"), ("C", "下周一"), ("D", "两周后")]

def render_options(opts):
    items = []
    for letter, word in opts:
        items.append(f'<span class="opt-item"><span class="opt-letter">{letter}</span> {to_ruby(word)}</span>')
    return "".join(items)

# Bottom exercises
bot_ex1_zh = "分角色朗读对话。"
bot_ex1_en = "Role-play the dialogue."

bot_ex2_zh = "根据课文内容回答问题。"
bot_ex2_en = "Answer the questions according to the text."

bq1 = "(1) 他们要给老师什么证件和材料？"
bq2 = "(2) 他们在哪儿选课？"

setting_zh = "在学院办公室，白家月和陈天中在办理入学手续。"
setting_en = "At the college office, Bai Jiayue and Chen Tianzhong were going through the enrollment procedures."

photo_path = os.path.abspath(os.path.join(CROPS_DIR, "p12_photo.png")).replace("\\", "/")

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>HSK 4A - Page 002 (Ruby Pinyin Edition)</title>
<style>
  @page {{
    size: 210mm 297mm; /* Standard A4 */
    margin: 10mm 15mm 8mm 15mm;
  }}
  * {{
    box-sizing: border-box;
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
    color: #1a202c;
    margin: 0;
    padding: 0;
    font-size: 13.5px;
    line-height: 1.5;
    background: #ffffff;
  }}

  /* High quality Ruby typography */
  ruby {{
    ruby-align: center;
    ruby-position: over;
    font-size: 14.5px;
    line-height: 2.25;
    margin: 0 0.5px;
  }}
  rt {{
    font-size: 9.5px;
    font-weight: 500;
    color: #4a5568;
    line-height: 1;
    user-select: none;
    letter-spacing: -0.2px;
  }}

  /* Header Bar */
  .header-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-left: 3.5px solid #2e7d32;
    padding-left: 9px;
    margin-bottom: 12px;
  }}
  .header-title-zh {{
    font-size: 14px;
    font-weight: 700;
    color: #111827;
    letter-spacing: 0.5px;
  }}
  .header-title-en {{
    font-size: 11px;
    color: #6b7280;
    font-weight: 500;
  }}

  /* Lesson ribbon */
  .lesson-ribbon {{
    display: inline-flex;
    align-items: center;
    background: #558b2f;
    color: white;
    border-radius: 4px;
    overflow: hidden;
    margin-bottom: 9px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.12);
  }}
  .lesson-ribbon .zh {{
    background: #33691e;
    padding: 3px 14px;
    font-size: 15.5px;
    font-weight: 700;
    letter-spacing: 1px;
  }}
  .lesson-ribbon .en {{
    padding: 3px 12px;
    font-size: 12.5px;
    font-weight: 600;
    background: #558b2f;
  }}

  /* Setting box */
  .setting-box {{
    display: flex;
    align-items: flex-start;
    gap: 7px;
    margin-bottom: 9px;
    font-size: 13px;
    background: #fbfbfb;
    padding: 4px 8px;
    border-radius: 5px;
    border-left: 2.5px solid #eab308;
  }}
  .setting-icon {{
    font-size: 13px;
    line-height: 1.4;
  }}
  .setting-text {{
    color: #2d3748;
  }}
  .setting-en {{
    color: #718096;
    font-style: italic;
    font-size: 11.5px;
    margin-left: 4px;
  }}

  /* Exercise indicator square */
  .sq-indicator {{
    display: inline-block;
    width: 9px;
    height: 9px;
    background-color: #558b2f;
    margin-right: 6px;
    vertical-align: 1px;
    border-radius: 1px;
  }}

  /* Exercise Question Block */
  .ex-block {{
    margin-bottom: 10px;
  }}
  .ex-prompt {{
    font-weight: 700;
    margin-bottom: 4px;
    font-size: 13.5px;
  }}
  .ex-prompt-en {{
    font-weight: 400;
    color: #6b7280;
    font-size: 11.5px;
    margin-left: 4px;
  }}
  .ex-questions {{
    margin-left: 16px;
  }}
  .ex-q-row {{
    margin-bottom: 2px;
    font-size: 13.5px;
  }}
  .option-grid {{
    display: flex;
    gap: 28px;
    margin-left: 15px;
    margin-bottom: 6px;
    font-size: 13px;
  }}
  .opt-letter {{
    font-weight: 700;
    color: #1f2937;
    margin-right: 4px;
  }}

  /* Main 2-Column Content */
  .content-grid {{
    display: flex;
    gap: 15px;
    margin-bottom: 10px;
  }}
  .dialogue-col {{
    flex: 1.18;
    display: flex;
    flex-direction: column;
    gap: 7px;
  }}
  .vocab-col {{
    flex: 0.92;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }}

  /* Speech bubbles */
  .speech-row {{
    display: flex;
    align-items: flex-start;
    gap: 8px;
  }}
  .speaker-badge {{
    min-width: 48px;
    font-size: 11px;
    font-weight: 700;
    color: #374151;
    text-align: center;
    padding: 3px 5px;
    background: #f1f5f9;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    margin-top: 6px;
    box-shadow: 0 1px 1px rgba(0,0,0,0.04);
  }}
  .speaker-badge-wide {{
    min-width: 78px;
    padding: 3px 4px;
    font-size: 10.5px;
  }}
  .speech-bubble {{
    flex: 1;
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    border-radius: 9px;
    padding: 6px 11px;
    position: relative;
    font-size: 13.2px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.04);
  }}
  .speech-bubble::before {{
    content: '';
    position: absolute;
    left: -7px;
    top: 12px;
    width: 0;
    height: 0;
    border-top: 5px solid transparent;
    border-bottom: 5px solid transparent;
    border-right: 7px solid #cbd5e1;
  }}
  .speech-bubble::after {{
    content: '';
    position: absolute;
    left: -5px;
    top: 12px;
    width: 0;
    height: 0;
    border-top: 5px solid transparent;
    border-bottom: 5px solid transparent;
    border-right: 6px solid #ffffff;
  }}
  .speech-interlude {{
    text-align: center;
    font-size: 12px;
    color: #64748b;
    font-style: italic;
    margin: 2px 0;
  }}

  /* Vocabulary Card */
  .vocab-card {{
    background: #f0fdf4;
    border: 1.2px solid #86efac;
    border-radius: 8px;
    padding: 7px 10px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.03);
  }}
  .vocab-header {{
    font-size: 13.5px;
    font-weight: 700;
    color: #166534;
    margin-bottom: 5px;
    padding-bottom: 4px;
    border-bottom: 1.5px solid #bbf7d0;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .vocab-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
  }}
  .vocab-table tr {{
    border-bottom: 1px dashed #dcfce7;
  }}
  .vocab-table tr:last-child {{
    border-bottom: none;
  }}
  .vocab-table td {{
    padding: 3.5px 2px;
    vertical-align: middle;
  }}
  .v-num {{
    width: 16px;
    color: #15803d;
    font-weight: 700;
  }}
  .v-han {{
    font-size: 13.5px;
    font-weight: 600;
    color: #111827;
    white-space: nowrap;
    padding-right: 6px;
  }}
  .v-py {{
    color: #15803d;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-weight: 600;
    white-space: nowrap;
    padding-right: 6px;
  }}
  .v-pos {{
    color: #6b7280;
    font-style: italic;
    font-size: 11px;
    padding: 0 3px;
  }}
  .v-eng {{
    color: #374151;
    font-size: 11.5px;
  }}

  /* Photo box */
  .photo-box {{
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid #e2e8f0;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
  }}
  .photo-box img {{
    width: 100%;
    display: block;
    object-fit: cover;
  }}

  /* Bottom Exercise Section */
  .bottom-section {{
    border-top: 1.5px dashed #cbd5e1;
    padding-top: 9px;
    margin-top: 3px;
  }}
  .bot-ex-row {{
    margin-bottom: 4px;
    font-size: 13px;
  }}
  .bot-q-list {{
    margin-left: 20px;
    font-size: 13px;
    color: #1f2937;
  }}

  /* Footer */
  .footer {{
    position: fixed;
    bottom: 5mm;
    left: 15mm;
    display: flex;
    align-items: center;
  }}
  .page-num-pill {{
    background: #558b2f;
    color: white;
    font-weight: 700;
    font-size: 11px;
    padding: 2px 11px;
    border-radius: 12px;
    letter-spacing: 1px;
  }}
</style>
</head>
<body>

  <!-- Top Header -->
  <div class="header-bar">
    <div>
      <div class="header-title-zh">新HSK教程 4上</div>
      <div class="header-title-en">New HSK Course 4A</div>
    </div>
  </div>

  <!-- Lesson Ribbon -->
  <div class="lesson-ribbon">
    <div class="zh">课文 1</div>
    <div class="en">Text 1</div>
  </div>

  <!-- Setting hint -->
  <div class="setting-box">
    <span class="setting-icon">💡</span>
    <div class="setting-text">
      {to_ruby(setting_zh)}
      <span class="setting-en">{setting_en}</span>
    </div>
  </div>

  <!-- Listen exercise -->
  <div class="ex-block">
    <div class="ex-prompt">
      <span class="sq-indicator"></span>{to_ruby(ex1_title)}
      <span class="ex-prompt-en">{ex1_en}</span>
    </div>
    <div class="ex-questions">
      <div class="ex-q-row">{to_ruby(q1_txt)}</div>
      <div class="option-grid">{render_options(q1_opts)}</div>
      <div class="ex-q-row">{to_ruby(q2_txt)}</div>
      <div class="option-grid">{render_options(q2_opts)}</div>
    </div>
  </div>

  <!-- 2-Column Content: Left Dialogue, Right Vocab + Photo -->
  <div class="content-grid">
    <!-- Dialogue column -->
    <div class="dialogue-col">
      <div class="speech-row">
        <div class="speaker-badge">{d1_spk}</div>
        <div class="speech-bubble">{to_ruby(d1_txt)}</div>
      </div>

      <div class="speech-row">
        <div class="speaker-badge">{d2_spk}</div>
        <div class="speech-bubble">{to_ruby(d2_txt)}</div>
      </div>

      <div class="speech-interlude">{to_ruby(d_inter)}</div>

      <div class="speech-row">
        <div class="speaker-badge">{d3_spk}</div>
        <div class="speech-bubble">{to_ruby(d3_txt)}</div>
      </div>

      <div class="speech-row">
        <div class="speaker-badge speaker-badge-wide">{d4_spk}</div>
        <div class="speech-bubble">{to_ruby(d4_txt)}</div>
      </div>

      <div class="speech-row">
        <div class="speaker-badge">{d5_spk}</div>
        <div class="speech-bubble">{to_ruby(d5_txt)}</div>
      </div>
    </div>

    <!-- Vocab + Photo column -->
    <div class="vocab-col">
      <div class="vocab-card">
        <div class="vocab-header">
          <span>生词 New Words</span>
          <span style="font-size: 11px; font-weight: 500; color: #166534;">🔊 1-2</span>
        </div>
        <table class="vocab-table">
          {vocab_rows_html}
        </table>
      </div>

      <div class="photo-box">
        <img src="file:///{photo_path}" alt="Classroom registration">
      </div>
    </div>
  </div>

  <!-- Bottom section: Role play + Answer questions -->
  <div class="bottom-section">
    <div class="bot-ex-row">
      <span class="sq-indicator"></span>{to_ruby(bot_ex1_zh)}
      <span class="ex-prompt-en">{bot_ex1_en}</span>
    </div>

    <div class="bot-ex-row">
      <span class="sq-indicator"></span>{to_ruby(bot_ex2_zh)}
      <span class="ex-prompt-en">{bot_ex2_en}</span>
    </div>

    <div class="bot-q-list">
      <div>{to_ruby(bq1)}</div>
      <div>{to_ruby(bq2)}</div>
    </div>
  </div>

  <!-- Page Footer -->
  <div class="footer">
    <div class="page-num-pill">002</div>
  </div>

</body>
</html>
"""

html_path = os.path.join(WORK_DIR, "page_012_preview.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated HTML: {html_path}")

# Render to PDF using Edge headless
pdf_path = os.path.join(OUT_DIR, "trial_page_012.pdf")
edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
cmd = [
    edge_exe,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    f"file:///{html_path.replace(os.sep, '/')}"
]
print("Running Edge print-to-pdf...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Edge return code:", res.returncode)

if os.path.exists(pdf_path):
    print(f"Success! PDF created at: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
    # Render preview image
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    pix = page.get_pixmap(dpi=200)
    img_preview = os.path.join(OUT_DIR, "trial_page_012_preview.png")
    pix.save(img_preview)
    print(f"Rendered preview image: {img_preview}")
else:
    print("PDF generation failed.")
