# -*- coding: utf-8 -*-
"""
Merge all 10 lessons, front matter, and back matter into a single 137-page
master PDF with hierarchical bookmarks and metadata.
"""
import os
import pymupdf

OUT_DIR = r"D:\hsk_pinyin\out"
FINAL_PDF = os.path.join(OUT_DIR, "HSK4A_Full_Course_Pinyin.pdf")

parts = [
    ("Front Matter", os.path.join(OUT_DIR, "HSK4A_Front_Matter_Native.pdf"), 10),
    ("Lesson 1", os.path.join(OUT_DIR, "HSK4A_Lesson_01_Pinyin.pdf"), 11),
    ("Lesson 2", os.path.join(OUT_DIR, "HSK4A_Lesson_02_Pinyin.pdf"), 11),
    ("Lesson 3", os.path.join(OUT_DIR, "HSK4A_Lesson_03_Pinyin.pdf"), 12),
    ("Lesson 4", os.path.join(OUT_DIR, "HSK4A_Lesson_04_Pinyin.pdf"), 12),
    ("Lesson 5", os.path.join(OUT_DIR, "HSK4A_Lesson_05_Pinyin.pdf"), 12),
    ("Lesson 6", os.path.join(OUT_DIR, "HSK4A_Lesson_06_Pinyin.pdf"), 12),
    ("Lesson 7", os.path.join(OUT_DIR, "HSK4A_Lesson_07_Pinyin.pdf"), 12),
    ("Lesson 8", os.path.join(OUT_DIR, "HSK4A_Lesson_08_Pinyin.pdf"), 12),
    ("Lesson 9", os.path.join(OUT_DIR, "HSK4A_Lesson_09_Pinyin.pdf"), 12),
    ("Lesson 10", os.path.join(OUT_DIR, "HSK4A_Lesson_10_Pinyin.pdf"), 13),
    ("Back Matter", os.path.join(OUT_DIR, "HSK4A_Back_Matter_Native.pdf"), 8),
]

def merge_pdf():
    merged_doc = pymupdf.open()

    total_expected = sum(p[2] for p in parts)
    print(f"Total expected pages: {total_expected}")

    current_page = 1
    for name, path, exp_count in parts:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing PDF component: {path}")
        doc = pymupdf.open(path)
        print(f"Adding {name}: {doc.page_count} pages (expected {exp_count})")
        assert doc.page_count == exp_count, f"Page count mismatch in {name}: got {doc.page_count}, expected {exp_count}"
        merged_doc.insert_pdf(doc)
        doc.close()

    print(f"Merged PDF total pages: {merged_doc.page_count}")
    assert merged_doc.page_count == 137, f"Expected 137 pages, got {merged_doc.page_count}"

    # Detailed bookmarks (TOC)
    # [level, title, page_number_1_based]
    toc = [
        [1, "封面 Cover", 1],
        [1, "致辞 Congratulatory Letter", 2],
        [1, "前言 Foreword", 3],
        [1, "使用说明 Instructions for Use", 4],
        [1, "内容梗概及主要人物 Content Summary & Characters", 6],
        [1, "目录 Table of Contents", 8],
        
        [1, "第1课 我们来中国学习了 We have come to China to study", 11],
        [2, "热身 Warm-Up", 11],
        [2, "课文1 Text 1", 12],
        [2, "课文2 Text 2", 14],
        [2, "课文3 Text 3", 16],
        [2, "课文4 Text 4", 18],
        [2, "综合练习 Comprehensive Exercises", 20],
        [2, "学习小结 Learning Summary", 21],
        
        [1, "第2课 租到了合适的房子 I have rented a suitable apartment", 22],
        [2, "热身 Warm-Up", 22],
        [2, "课文1 Text 1", 23],
        [2, "课文2 Text 2", 25],
        [2, "课文3 Text 3", 27],
        [2, "课文4 Text 4", 29],
        [2, "综合练习 Comprehensive Exercises", 31],
        [2, "学习小结 Learning Summary", 32],

        [1, "第3课 手机扫一下 Just scan with your phone", 33],
        [2, "热身 Warm-Up", 33],
        [2, "课文1 Text 1", 34],
        [2, "课文2 Text 2", 36],
        [2, "课文3 Text 3", 38],
        [2, "课文4 Text 4", 40],
        [2, "综合练习 Comprehensive Exercises", 42],
        [2, "学习小结 Learning Summary", 44],

        [1, "第4课 很高兴能帮到你 I'm glad I could help you", 45],
        [2, "热身 Warm-Up", 45],
        [2, "课文1 Text 1", 46],
        [2, "课文2 Text 2", 48],
        [2, "课文3 Text 3", 50],
        [2, "课文4 Text 4", 52],
        [2, "综合练习 Comprehensive Exercises", 54],
        [2, "学习小结 Learning Summary", 56],

        [1, "第5课 “不怕辣”和“怕不辣” 'Not afraid of spicy' vs. 'Afraid of not spicy'", 57],
        [2, "热身 Warm-Up", 57],
        [2, "课文1 Text 1", 58],
        [2, "课文2 Text 2", 60],
        [2, "课文3 Text 3", 62],
        [2, "课文4 Text 4", 64],
        [2, "综合练习 Comprehensive Exercises", 66],
        [2, "学习小结 Learning Summary", 68],

        [1, "第6课 我陪你去看病 I will go with you to see the doctor", 69],
        [2, "热身 Warm-Up", 69],
        [2, "课文1 Text 1", 70],
        [2, "课文2 Text 2", 72],
        [2, "课文3 Text 3", 74],
        [2, "课文4 Text 4", 76],
        [2, "综合练习 Comprehensive Exercises", 78],
        [2, "学习小结 Learning Summary", 80],

        [1, "第7课 在工作中学习 Learning on the job", 81],
        [2, "热身 Warm-Up", 81],
        [2, "课文1 Text 1", 82],
        [2, "课文2 Text 2", 84],
        [2, "课文3 Text 3", 86],
        [2, "课文4 Text 4", 88],
        [2, "综合练习 Comprehensive Exercises", 90],
        [2, "学习小结 Learning Summary", 92],

        [1, "第8课 该放松时就放松 Relax when it's time to relax", 93],
        [2, "热身 Warm-Up", 93],
        [2, "课文1 Text 1", 94],
        [2, "课文2 Text 2", 96],
        [2, "课文3 Text 3", 98],
        [2, "课文4 Text 4", 100],
        [2, "综合练习 Comprehensive Exercises", 102],
        [2, "学习小结 Learning Summary", 104],

        [1, "第9课 遇见你，刚刚好 Meeting you, just perfect", 105],
        [2, "热身 Warm-Up", 105],
        [2, "课文1 Text 1", 106],
        [2, "课文2 Text 2", 108],
        [2, "课文3 Text 3", 110],
        [2, "课文4 Text 4", 112],
        [2, "综合练习 Comprehensive Exercises", 114],
        [2, "学习小结 Learning Summary", 116],

        [1, "第10课 南方不懂北方的冷 Southerners just don't get the Northern cold", 117],
        [2, "热身 Warm-Up", 117],
        [2, "课文1 Text 1", 118],
        [2, "课文2 Text 2", 120],
        [2, "课文3 Text 3", 122],
        [2, "课文4 Text 4", 124],
        [2, "综合练习 Comprehensive Exercises", 126],
        [2, "学习小结 Learning Summary", 129],

        [1, "附录 Appendix", 130],
        [2, "词性对照表 Abbreviations of Parts of Speech", 130],
        [2, "词语表 Vocabulary", 131],
        [2, "专有名词表 Proper Nouns", 137],
    ]

    merged_doc.set_toc(toc)
    merged_doc.set_metadata({
        "title": "New HSK Course Textbook 4-1 (HSK 3.0) with Full Ruby Pinyin Annotations",
        "author": "Antigravity AI (CLEC / CTI & FLTRP)",
        "subject": "HSK Level 4A Chinese Coursebook with Ruby Pinyin",
        "keywords": "HSK 4A, Chinese, Pinyin, Ruby Text, HSK 3.0, New HSK Course",
        "creator": "Edge Headless & PyMuPDF (Antigravity Agentic Chinese Course Engine)",
    })

    print(f"Saving merged master PDF to {FINAL_PDF}...")
    merged_doc.save(FINAL_PDF, garbage=4, deflate=True)
    merged_doc.close()

    size_mb = os.path.getsize(FINAL_PDF) / (1024 * 1024)
    print(f"SUCCESS: Master PDF generated at {FINAL_PDF} ({size_mb:.2f} MB, 137 pages)")

if __name__ == "__main__":
    merge_pdf()
