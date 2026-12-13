# -*- coding: utf-8 -*-
"""
Generate a 5-page A4 Portrait vector PDF for HSK 4 Standard Course (Lessons 16-20)
vocabulary sheet with Hán tự + Pinyin + Vietnamese translation, matching
"New.Hsk4 tieu  chuan.tu vung bai 16-20.pdf" (198 words across Columns A-E).
"""
import html
import os
import shutil
import subprocess
import pymupdf

SRC_PDF = r"C:\Users\baom8\OneDrive\Máy tính\Tài liệu\New.Hsk4 tieu  chuan.tu vung bai 16-20.pdf"
SCRATCH_DIR = r"C:\Users\baom8\.gemini\antigravity\brain\4f2e8c16-6d30-4c35-915a-7cb23b563edb\scratch\hsk4_vocab_16_20"
OUT_FILENAME = "New.Hsk4_tieu_chuan_tu_vung_bai_16-20_Pinyin_Dich.pdf"
DEST_PATHS = [
    rf"C:\Users\baom8\OneDrive\Máy tính\Tài liệu\{OUT_FILENAME}",
    rf"C:\Users\baom8\OneDrive\Máy tính\{OUT_FILENAME}",
    rf"C:\Users\baom8\Downloads\{OUT_FILENAME}",
]

LESSONS = [
    {
        "col": "A",
        "lesson_num": 16,
        "title_vi": "BÀI 16",
        "words": [
            (1, "本来", "běnlái", "vốn dĩ, ban đầu"),
            (2, "只好", "zhǐhǎo", "đành phải"),
            (3, "赶上", "gǎnshàng", "kịp, đuổi kịp"),
            (4, "旅行", "lǚxíng", "du lịch"),
            (5, "推迟", "tuīchí", "hoãn lại, lùi lại"),
            (6, "取消", "qǔxiāo", "hủy bỏ"),
            (7, "可惜", "kěxī", "đáng tiếc"),
            (8, "确实", "quèshí", "quả thực, đúng là"),
            (9, "等到", "děngdào", "đợi đến khi"),
            (10, "早晨", "zǎochén", "buổi sáng sớm"),
            (11, "忽然", "hūrán", "đột nhiên, bỗng nhiên"),
            (12, "增加", "zēngjiā", "tăng thêm"),
            (13, "调整", "tiáozhěng", "điều chỉnh"),
            (14, "错误", "cuòwù", "sai lầm, lỗi sai"),
            (15, "并且", "bìngqiě", "hơn nữa, đồng thời"),
            (16, "例子", "lìzi", "ví dụ"),
            (17, "关键", "guānjiàn", "then chốt, mấu chốt"),
            (18, "详细", "xiángxì", "chi tiết, tường tận"),
            (19, "时间表", "shíjiānbiǎo", "thời gian biểu, lịch trình"),
            (20, "把握", "bǎwò", "nắm chắc, nắm bắt"),
            (21, "相反", "xiāngfǎn", "ngược lại, trái lại"),
            (22, "部分", "bùfen", "bộ phận, một phần"),
            (23, "轻松", "qīngsōng", "nhẹ nhàng, thoải mái"),
            (24, "标准", "biāozhǔn", "tiêu chuẩn"),
            (25, "严格", "yángé", "nghiêm khắc, nghiêm ngặt"),
            (26, "取得", "qǔdé", "đạt được, giành được"),
            (27, "说不定", "shuōbudìng", "biết đâu, có thể"),
            (28, "灵活", "línghuó", "linh hoạt"),
            (29, "一切", "yíqiè", "tất cả, mọi thứ"),
            (30, "却", "què", "nhưng, lại"),
            (31, "不得不", "bùdébù", "đành phải, buộc phải"),
            (32, "约", "yuē", "hẹn, ước hẹn"),
            (33, "不便", "búbiàn", "bất tiện"),
            (34, "失望", "shīwàng", "thất vọng"),
            (35, "也许", "yěxǔ", "có lẽ, biết đâu"),
            (36, "逛", "guàng", "dạo, đi dạo"),
            (37, "有趣", "yǒuqù", "thú vị"),
            (38, "观看", "guānkàn", "xem, theo dõi"),
            (39, "不", "bù", "không"),
            (40, "无法", "wúfǎ", "không thể, không cách nào"),
            (41, "接受", "jiēshòu", "tiếp nhận, chấp nhận"),
        ],
    },
    {
        "col": "B",
        "lesson_num": 17,
        "title_vi": "BÀI 17",
        "words": [
            (1, "路过", "lùguò", "đi ngang qua"),
            (2, "趟", "tàng", "chuyến, lượt (lượng từ)"),
            (3, "健身房", "jiànshēnfáng", "phòng tập gym"),
            (4, "健身", "jiànshēn", "tập thể hình, rèn luyện sức khỏe"),
            (5, "体重", "tǐzhòng", "cân nặng, thể trọng"),
            (6, "会员", "huìyuán", "hội viên, thành viên"),
            (7, "饼干", "bǐnggān", "bánh quy"),
            (8, "酸奶", "suānnǎi", "sữa chua"),
            (9, "果汁", "guǒzhī", "nước ép trái cây"),
            (10, "教练", "jiàoliàn", "huấn luyện viên"),
            (11, "动作", "dòngzuò", "động tác"),
            (12, "科学", "kēxué", "khoa học"),
            (13, "受伤", "shòushāng", "bị thương"),
            (14, "操场", "cāochǎng", "sân vận động, sân tập"),
            (15, "其中", "qízhōng", "trong đó"),
            (16, "之", "zhī", "của; trong số (như 之一)"),
            (17, "火", "huǒ", "nổi tiếng, rất hot; lửa"),
            (18, "好处", "hǎochu", "lợi ích, ích lợi"),
            (19, "设备", "shèbèi", "thiết bị"),
            (20, "全身", "quánshēn", "toàn thân"),
            (21, "准确", "zhǔnquè", "chính xác"),
            (22, "仅仅", "jǐnjǐn", "chỉ, vẻn vẹn"),
            (23, "表扬", "biǎoyáng", "khen ngợi, biểu dương"),
            (24, "进步", "jìnbù", "tiến bộ"),
            (25, "鼓励", "gǔlì", "cổ vũ, khích lệ"),
            (26, "帅", "shuài", "đẹp trai, ngầu"),
            (27, "乒乓球", "pīngpāngqiú", "bóng bàn"),
            (28, "队", "duì", "đội, nhóm"),
            (29, "项", "xiàng", "hạng mục, môn (lượng từ)"),
            (30, "赢得", "yíngdé", "giành được, thắng được"),
            (31, "叫作", "jiàozuò", "gọi là, được gọi là"),
            (32, "梦", "mèng", "giấc mơ, mơ"),
            (33, "不断", "búduàn", "không ngừng, liên tục"),
            (34, "队员", "duìyuán", "thành viên đội, đội viên"),
            (35, "训练", "xùnliàn", "huấn luyện, tập luyện"),
            (36, "球队", "qiúduì", "đội bóng"),
            (37, "球迷", "qiúmí", "người hâm mộ bóng đá/bóng"),
            (38, "梦想", "mèngxiǎng", "ước mơ, hoài bão"),
            (39, "大赛", "dàsài", "giải đấu lớn"),
            (40, "赢", "yíng", "thắng"),
            (41, "连", "lián", "ngay cả, đến cả; liên tiếp"),
        ],
    },
    {
        "col": "C",
        "lesson_num": 18,
        "title_vi": "BÀI 18",
        "words": [
            (1, "猜", "cāi", "đoán"),
            (2, "共享单车", "gòngxiǎng dānchē", "xe đạp công cộng/chia sẻ"),
            (3, "出口", "chūkǒu", "lối ra; xuất khẩu"),
            (4, "推", "tuī", "đẩy"),
            (5, "二维码", "èrwéimǎ", "mã QR"),
            (6, "注册", "zhùcè", "đăng ký (tài khoản)"),
            (7, "费用", "fèiyòng", "chi phí, phí"),
            (8, "说明", "shuōmíng", "giải thích, hướng dẫn, chứng tỏ"),
            (9, "办事", "bànshì", "làm việc, xử lý công việc"),
            (10, "差点儿", "chàdiǎnr", "suýt nữa, thiếu chút nữa"),
            (11, "拍", "pāi", "chụp ảnh, quay phim; vỗ"),
            (12, "各个", "gègè", "các, từng"),
            (13, "小组", "xiǎozǔ", "nhóm nhỏ, tổ"),
            (14, "讨论", "tǎolùn", "thảo luận"),
            (15, "演", "yǎn", "diễn, biểu diễn"),
            (16, "厨师", "chúshī", "đầu bếp"),
            (17, "各地", "gèdì", "khắp nơi, các địa phương"),
            (18, "著名", "zhùmíng", "nổi tiếng"),
            (19, "小吃", "xiǎochī", "đồ ăn vặt, món ăn nhẹ"),
            (20, "互联网", "hùliánwǎng", "mạng Internet"),
            (21, "点赞", "diǎnzàn", "bấm thích, thả like"),
            (22, "AI眼镜", "AI yǎnjìng", "kính AI thông minh"),
            (23, "3D打印机", "3D dǎyìnjī", "máy in 3D"),
            (24, "上门", "shàngmén", "đến tận nhà/tận nơi"),
            (25, "到底", "dàodǐ", "rốt cuộc; đến cùng"),
            (26, "仅", "jǐn", "chỉ, vẻn vẹn"),
            (27, "多样", "duōyàng", "đa dạng"),
            (28, "推出", "tuīchū", "cho ra mắt, tung ra"),
            (29, "预约", "yùyuē", "đặt lịch trước, hẹn trước"),
            (30, "取", "qǔ", "lấy, nhận"),
            (31, "原因", "yuányīn", "nguyên nhân"),
            (32, "然而", "rán'ér", "tuy nhiên, thế nhưng"),
            (33, "不必", "búbì", "không cần thiết"),
            (34, "亲戚", "qīnqi", "họ hàng, người thân"),
            (35, "接", "jiē", "đón; nhận, nghe (điện thoại)"),
            (36, "提出", "tíchū", "đề xuất, đưa ra"),
            (37, "大大", "dàdà", "rất nhiều, vượt bậc"),
            (38, "现有", "xiànyǒu", "hiện có"),
        ],
    },
    {
        "col": "D",
        "lesson_num": 19,
        "title_vi": "BÀI 19",
        "words": [
            (1, "话剧", "huàjù", "kịch nói"),
            (2, "排", "pái", "diễn tập, dàn dựng; xếp hàng"),
            (3, "艺术", "yìshù", "nghệ thuật"),
            (4, "内心", "nèixīn", "nội tâm, trong lòng"),
            (5, "自信", "zìxìn", "tự tin"),
            (6, "少年", "shàonián", "thiếu niên"),
            (7, "歌手", "gēshǒu", "ca sĩ"),
            (8, "歌声", "gēshēng", "tiếng hát"),
            (9, "度假", "dùjià", "đi nghỉ dưỡng, nghỉ mát"),
            (10, "演员", "yǎnyuán", "diễn viên"),
            (11, "演唱", "yǎnchàng", "biểu diễn ca hát"),
            (12, "留下", "liúxià", "để lại, lưu lại"),
            (13, "青年", "qīngnián", "thanh niên"),
            (14, "观众", "guānzhòng", "khán giả"),
            (15, "功课", "gōngkè", "bài vở, bài học"),
            (16, "转发", "zhuǎnfā", "chuyển tiếp, chia sẻ lại"),
            (17, "入口", "rùkǒu", "lối vào"),
            (18, "指", "zhǐ", "chỉ, trỏ; chỉ về"),
            (19, "功夫", "gōngfu", "công phu, võ thuật; thời gian"),
            (20, "获奖", "huòjiǎng", "đoạt giải, nhận giải"),
            (21, "奖", "jiǎng", "giải thưởng, thưởng"),
            (22, "期待", "qīdài", "mong đợi, kỳ vọng"),
            (23, "鼓掌", "gǔzhǎng", "vỗ tay"),
            (24, "邀请", "yāoqǐng", "mời"),
            (25, "祝贺", "zhùhè", "chúc mừng"),
            (26, "点头", "diǎntóu", "gật đầu"),
            (27, "作品", "zuòpǐn", "tác phẩm"),
            (28, "作者", "zuòzhě", "tác giả"),
            (29, "世纪", "shìjì", "thế kỷ"),
            (30, "读者", "dúzhě", "độc giả, người đọc"),
            (31, "作家", "zuòjiā", "nhà văn"),
            (32, "版", "bǎn", "phiên bản, ấn bản"),
            (33, "文章", "wénzhāng", "bài văn, bài viết"),
            (34, "全部", "quánbù", "toàn bộ"),
            (35, "整理", "zhěnglǐ", "sắp xếp, chỉnh lý"),
            (36, "文字", "wénzì", "chữ viết, văn tự"),
            (37, "图片", "túpiàn", "hình ảnh, tranh ảnh"),
            (38, "报考", "bàokǎo", "đăng ký dự thi"),
            (39, "文学", "wénxué", "văn học"),
        ],
    },
    {
        "col": "E",
        "lesson_num": 20,
        "title_vi": "BÀI 20",
        "words": [
            (1, "堵车", "dǔchē", "tắc đường, kẹt xe"),
            (2, "乘", "chéng", "đi (tàu, xe, máy bay)"),
            (3, "难道", "nándào", "lẽ nào, chẳng lẽ"),
            (4, "无", "wú", "không có"),
            (5, "动车", "dòngchē", "tàu cao tốc (tàu động lực)"),
            (6, "列", "liè", "đoàn (lượng từ cho tàu hỏa); hàng, dãy"),
            (7, "晚餐", "wǎncān", "bữa tối"),
            (8, "夜", "yè", "đêm, ban đêm"),
            (9, "大巴", "dàbā", "xe buýt lớn, xe khách"),
            (10, "安检", "ānjiǎn", "kiểm tra an ninh"),
            (11, "登记", "dēngjì", "đăng ký"),
            (12, "小说", "xiǎoshuō", "tiểu thuyết"),
            (13, "航班", "hángbān", "chuyến bay"),
            (14, "值机", "zhíjī", "làm thủ tục lên máy bay / check-in"),
            (15, "旅客", "lǚkè", "hành khách, du khách"),
            (16, "牌", "pái", "thẻ, biển, bảng"),
            (17, "靠", "kào", "dựa vào; sát, gần"),
            (18, "窗户", "chuānghu", "cửa sổ"),
            (19, "转机", "zhuǎnjī", "chuyển máy bay, quá cảnh"),
            (20, "从中", "cóngzhōng", "từ trong đó"),
            (21, "总结", "zǒngjié", "tổng kết, đúc kết"),
            (22, "道路", "dàolù", "con đường"),
            (23, "特点", "tèdiǎn", "đặc điểm"),
            (24, "所有", "suǒyǒu", "tất cả, mọi"),
            (25, "意见", "yìjiàn", "ý kiến"),
            (26, "细", "xì", "tỉ mỉ, kỹ lưỡng; nhỏ, mảnh"),
            (27, "烦恼", "fánnǎo", "phiền não, lo âu"),
            (28, "百分之", "bǎifēnzhī", "phần trăm (%)"),
            (29, "节省", "jiéshěng", "tiết kiệm"),
            (30, "当", "dāng", "khi, lúc; làm"),
            (31, "红包", "hóngbāo", "lì xì, phong bao đỏ"),
            (32, "卷", "juàn", "cuốn, quyển (lượng từ sách); bài thi"),
            (33, "要是", "yàoshi", "nếu như"),
            (34, "少数", "shǎoshù", "thiểu số, số ít"),
            (35, "民族", "mínzú", "dân tộc"),
            (36, "导游", "dǎoyóu", "hướng dẫn viên du lịch"),
            (37, "解释", "jiěshì", "giải thích"),
            (38, "泼", "pō", "té, tạt (nước)"),
            (39, "流利", "liúlì", "lưu loát, trôi chảy"),
        ],
    },
]

CSS = """
@page {
  size: A4 portrait;
  margin: 10mm 11mm 10mm 11mm;
}
* {
  box-sizing: border-box;
}
body {
  margin: 0;
  padding: 0;
  font-family: "Segoe UI", "Microsoft YaHei", "Noto Sans SC", sans-serif;
  color: #1a202c;
  background: #ffffff;
}
.page-sheet {
  page-break-after: always;
  height: 277mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.page-sheet:last-child {
  page-break-after: avoid;
}
.banner {
  background: linear-gradient(135deg, #1b5e20, #2e7d32, #388e3c);
  color: #ffffff;
  border-radius: 7px;
  padding: 10px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}
.banner-title {
  font-size: 16px;
  font-weight: 700;
  letter-spacing: 0.3px;
}
.banner-sub {
  font-size: 11.5px;
  opacity: 0.92;
  background: rgba(255, 255, 255, 0.16);
  padding: 3px 10px;
  border-radius: 999px;
  font-weight: 600;
}
.cols {
  display: flex;
  gap: 10px;
  flex: 1;
  align-items: flex-start;
}
.col-half {
  flex: 1;
  min-width: 0;
}
table.vocab-tbl {
  width: 100%;
  border-collapse: collapse;
  border: 1px solid #cbd5e1;
  table-layout: fixed;
}
table.vocab-tbl thead th {
  background: #e8f5e9;
  color: #1b5e20;
  font-size: 10.5px;
  font-weight: 700;
  padding: 5px 5px;
  border-bottom: 1.5px solid #81c784;
  border-right: 1px solid #cbd5e1;
  text-align: left;
}
table.vocab-tbl thead th:last-child {
  border-right: none;
}
table.vocab-tbl thead th.th-num {
  text-align: center;
  width: 28px;
}
table.vocab-tbl thead th.th-hz {
  width: 70px;
}
table.vocab-tbl thead th.th-py {
  width: 78px;
}
table.vocab-tbl tbody tr:nth-child(even) {
  background: #f8fafc;
}
table.vocab-tbl tbody td {
  padding: 4.5px 5px;
  border-bottom: 1px solid #e2e8f0;
  border-right: 1px solid #e2e8f0;
  vertical-align: middle;
  line-height: 1.28;
  word-wrap: break-word;
}
table.vocab-tbl tbody td:last-child {
  border-right: none;
}
td.c-num {
  text-align: center;
  font-size: 10px;
  color: #64748b;
  font-weight: 600;
  white-space: nowrap;
}
td.c-hz {
  font-size: 12.6px;
  font-weight: 700;
  color: #1a202c;
  white-space: nowrap;
}
td.c-py {
  font-size: 10.6px;
  font-weight: 600;
  color: #144b82;
}
td.c-vi {
  font-size: 10.8px;
  color: #2d3748;
}
.footer {
  margin-top: 8px;
  padding-top: 5px;
  border-top: 1px solid #e2e8f0;
  display: flex;
  justify-content: space-between;
  font-size: 10px;
  color: #64748b;
}
"""


def build_table_html(rows):
    body_rows = []
    for num, hanzi, py, vi in rows:
        body_rows.append(
            f"<tr>"
            f'<td class="c-num">{num}</td>'
            f'<td class="c-hz">{html.escape(hanzi)}</td>'
            f'<td class="c-py">{html.escape(py)}</td>'
            f'<td class="c-vi">{html.escape(vi)}</td>'
            f"</tr>"
        )
    return (
        '<table class="vocab-tbl">'
        "<thead><tr>"
        '<th class="th-num">#</th>'
        '<th class="th-hz">Từ mới</th>'
        '<th class="th-py">Pinyin</th>'
        "<th>Nghĩa tiếng Việt</th>"
        "</tr></thead>"
        f'<tbody>{"".join(body_rows)}</tbody>'
        "</table>"
    )


def build_html():
    pages_html = []
    total_pages = len(LESSONS)
    for idx, lesson in enumerate(LESSONS, 1):
        words = lesson["words"]
        left_rows = words[:21]
        right_rows = words[21:]
        page_html = f"""
        <div class="page-sheet">
          <div>
            <div class="banner">
              <div class="banner-title">NEW HSK 4 TIÊU CHUẨN — TỪ VỰNG {lesson['title_vi']}</div>
              <div class="banner-sub">Cột {lesson['col']} · {len(words)} từ</div>
            </div>
            <div class="cols">
              <div class="col-half">{build_table_html(left_rows)}</div>
              <div class="col-half">{build_table_html(right_rows)}</div>
            </div>
          </div>
          <div class="footer">
            <span>Trang {idx} / {total_pages}</span>
            <span>NEW HSK 4 Tiêu chuẩn (Bài 16–20) — Pinyin &amp; Dịch nghĩa tiếng Việt</span>
          </div>
        </div>
        """
        pages_html.append(page_html)

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>NEW HSK 4 Tiêu Chuẩn — Từ vựng Bài 16–20 (Pinyin &amp; Dịch)</title>
  <style>{CSS}</style>
</head>
<body>
  {''.join(pages_html)}
</body>
</html>"""


def verify_source_coverage(out_pdf_path):
    # Extract all non-header/non-number tokens from original PDF
    src_doc = pymupdf.open(SRC_PDF)
    src_words = []
    for pno in range(src_doc.page_count):
        for x0, y0, x1, y1, w, *_ in src_doc[pno].get_text("words"):
            if w in {"NEW.HSK4", "BÀI", "16-20", "A", "B", "C", "D", "E"}:
                continue
            if w.isdigit():
                continue
            src_words.append(w)
    src_doc.close()

    dataset_words = [w[1] for les in LESSONS for w in les["words"]]
    assert len(dataset_words) == 198, f"Expected 198 dataset words, got {len(dataset_words)}"
    assert len(src_words) == len(dataset_words), (
        f"Source word count {len(src_words)} != dataset count {len(dataset_words)}"
    )
    missing_from_dataset = [w for w in src_words if w not in dataset_words]
    assert not missing_from_dataset, f"Missing words vs source: {missing_from_dataset}"

    out_doc = pymupdf.open(out_pdf_path)
    assert out_doc.page_count == 5, f"Expected 5 pages, got {out_doc.page_count}"
    out_text = "".join(page.get_text("text") for page in out_doc)
    out_compact = "".join(out_text.split())
    missing_from_pdf = [w for w in src_words if w not in out_compact]
    assert not missing_from_pdf, f"Missing words in output PDF text: {missing_from_pdf}"

    # Render all 5 pages at 150 DPI
    for i, page in enumerate(out_doc, 1):
        pix = page.get_pixmap(dpi=150)
        pix.save(os.path.join(SCRATCH_DIR, f"out_page_{i:02d}.png"))
    out_doc.close()
    print(f"Verified 5 pages, {len(dataset_words)} words matched 100% against source PDF.")


def main():
    os.makedirs(SCRATCH_DIR, exist_ok=True)
    html_path = os.path.join(SCRATCH_DIR, "vocab_16_20_pinyin_vi.html")
    tmp_pdf = os.path.join(SCRATCH_DIR, OUT_FILENAME)

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(build_html())

    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={tmp_pdf}",
        html_path,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not os.path.exists(tmp_pdf):
        raise RuntimeError(f"Edge render failed (rc={res.returncode}): {res.stderr}")

    verify_source_coverage(tmp_pdf)

    sizes = []
    for dest in DEST_PATHS:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy2(tmp_pdf, dest)
        sz = os.path.getsize(dest)
        assert sz > 0, f"Zero-byte file at {dest}"
        sizes.append(sz)
        print(f"Saved: {dest} ({sz} bytes)")

    assert len(set(sizes)) == 1, f"Size mismatch across destinations: {sizes}"


if __name__ == "__main__":
    main()
