# -*- coding: utf-8 -*-
"""
Merge all 10 lessons (Lessons 11-20), front matter, and back matter into a single
146-page master PDF with high-accuracy typography Ruby Pinyin, full vector pages,
and complete hierarchical bookmarks (TOC).
"""
import os
import pymupdf

OUT_DIR = r"D:\Antigravitypj\hsk_pinyin\out"
FINAL_PDF = os.path.join(OUT_DIR, "HSK4B_Full_Course_Pinyin.pdf")

parts = [
    ("Front Matter", os.path.join(OUT_DIR, "HSK4B_Front_Matter_Native.pdf"), 14),
    ("Lesson 11", os.path.join(OUT_DIR, "HSK4B_Lesson_11_Pinyin.pdf"), 12),
    ("Lesson 12", os.path.join(OUT_DIR, "HSK4B_Lesson_12_Pinyin.pdf"), 12),
    ("Lesson 13", os.path.join(OUT_DIR, "HSK4B_Lesson_13_Pinyin.pdf"), 13),
    ("Lesson 14", os.path.join(OUT_DIR, "HSK4B_Lesson_14_Pinyin.pdf"), 12),
    ("Lesson 15", os.path.join(OUT_DIR, "HSK4B_Lesson_15_Pinyin.pdf"), 12),
    ("Lesson 16", os.path.join(OUT_DIR, "HSK4B_Lesson_16_Pinyin.pdf"), 12),
    ("Lesson 17", os.path.join(OUT_DIR, "HSK4B_Lesson_17_Pinyin.pdf"), 12),
    ("Lesson 18", os.path.join(OUT_DIR, "HSK4B_Lesson_18_Pinyin.pdf"), 13),
    ("Lesson 19", os.path.join(OUT_DIR, "HSK4B_Lesson_19_Pinyin.pdf"), 12),
    ("Lesson 20", os.path.join(OUT_DIR, "HSK4B_Lesson_20_Pinyin.pdf"), 13),
    ("Back Matter", os.path.join(OUT_DIR, "HSK4B_Back_Matter_Native.pdf"), 9),
]

def merge_pdf():
    merged_doc = pymupdf.open()

    total_expected = sum(p[2] for p in parts)
    print(f"Total expected pages: {total_expected}")

    for name, path, exp_count in parts:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing PDF component: {path}")
        doc = pymupdf.open(path)
        print(f"Adding {name}: {doc.page_count} pages (expected {exp_count})")
        assert doc.page_count == exp_count, f"Page count mismatch in {name}: got {doc.page_count}, expected {exp_count}"
        merged_doc.insert_pdf(doc)
        doc.close()

    print(f"Merged PDF total pages: {merged_doc.page_count}")
    assert merged_doc.page_count == 146, f"Expected 146 pages, got {merged_doc.page_count}"

    # Detailed bookmarks (TOC)
    # Format: [level, title, page_number_1_based]
    toc = [
        [1, "封面 Cover", 1],
        [1, "编委会 Editorial Board", 2],
        [1, "致辞 Congratulatory Letter", 3],
        [1, "前言 Foreword", 4],
        [1, "使用说明 Instructions for Use", 5],
        [1, "内容梗概及主要人物 Content Summary & Main Characters", 8],
        [1, "目录 Table of Contents", 12],
        
        [1, "第11课 活到老学到老 One is never too old to learn", 15],
        [2, "热身 Warm-Up", 15],
        [2, "课文1 Text 1", 16],
        [2, "课文2 Text 2", 18],
        [2, "课文3 Text 3", 20],
        [2, "课文4 Text 4", 22],
        [2, "综合练习 Comprehensive Exercises", 24],
        [2, "学习小结 Learning Summary", 26],
        
        [1, "第12课 幸福的家庭 Happy families", 27],
        [2, "热身 Warm-Up", 27],
        [2, "课文1 Text 1", 28],
        [2, "课文2 Text 2", 30],
        [2, "课文3 Text 3", 32],
        [2, "课文4 Text 4", 34],
        [2, "综合练习 Comprehensive Exercises", 36],
        [2, "学习小结 Learning Summary", 38],

        [1, "第13课 美好的日子 Wonderful days", 39],
        [2, "热身 Warm-Up", 39],
        [2, "课文1 Text 1", 40],
        [2, "课文2 Text 2", 42],
        [2, "课文3 Text 3", 44],
        [2, "课文4 Text 4", 46],
        [2, "综合练习 Comprehensive Exercises", 48],
        [2, "任务活动 Task-Based Activities", 50],
        [2, "文化拓展与学习小结 Bonus Content & Learning Summary", 51],

        [1, "第14课 合适才买 Buy only what fits", 52],
        [2, "热身 Warm-Up", 52],
        [2, "课文1 Text 1", 53],
        [2, "课文2 Text 2", 55],
        [2, "课文3 Text 3", 57],
        [2, "课文4 Text 4", 59],
        [2, "综合练习 Comprehensive Exercises", 61],
        [2, "学习小结 Learning Summary", 63],

        [1, "第15课 我去应聘了 I went for a job interview", 64],
        [2, "热身 Warm-Up", 64],
        [2, "课文1 Text 1", 65],
        [2, "课文2 Text 2", 67],
        [2, "课文3 Text 3", 69],
        [2, "课文4 Text 4", 71],
        [2, "综合练习 Comprehensive Exercises", 73],
        [2, "学习小结 Learning Summary", 75],

        [1, "第16课 计划赶不上变化 Plans can't keep up with changes", 76],
        [2, "热身 Warm-Up", 76],
        [2, "课文1 Text 1", 77],
        [2, "课文2 Text 2", 79],
        [2, "课文3 Text 3", 81],
        [2, "课文4 Text 4", 83],
        [2, "综合练习 Comprehensive Exercises", 85],
        [2, "学习小结 Learning Summary", 87],

        [1, "第17课 运动让我更健康 Exercise makes me healthier", 88],
        [2, "热身 Warm-Up", 88],
        [2, "课文1 Text 1", 89],
        [2, "课文2 Text 2", 91],
        [2, "课文3 Text 3", 93],
        [2, "课文4 Text 4", 95],
        [2, "综合练习 Comprehensive Exercises", 97],
        [2, "学习小结 Learning Summary", 99],

        [1, "第18课 科技改变生活 Technology changes life", 100],
        [2, "热身 Warm-Up", 100],
        [2, "课文1 Text 1", 101],
        [2, "课文2 Text 2", 103],
        [2, "课文3 Text 3", 105],
        [2, "课文4 Text 4", 107],
        [2, "综合练习 Comprehensive Exercises", 109],
        [2, "任务活动 Task-Based Activities", 110],
        [2, "小语的彩蛋 Xiaoyu's Bonus Content", 111],
        [2, "学习小结 Learning Summary", 112],

        [1, "第19课 他们都很棒 They were all fantastic", 113],
        [2, "热身 Warm-Up", 113],
        [2, "课文1 Text 1", 114],
        [2, "课文2 Text 2", 116],
        [2, "课文3 Text 3", 118],
        [2, "课文4 Text 4", 120],
        [2, "综合练习 Comprehensive Exercises", 122],
        [2, "任务活动 Task-Based Activities", 123],
        [2, "学习小结 Learning Summary", 124],

        [1, "第20课 看不完也读不完 So much to see, so much to read", 125],
        [2, "热身 Warm-Up", 125],
        [2, "课文1 Text 1", 126],
        [2, "课文2 Text 2", 128],
        [2, "课文3 Text 3", 130],
        [2, "课文4 Text 4", 132],
        [2, "综合练习 Comprehensive Exercises", 134],
        [2, "任务活动 Task-Based Activities", 136],
        [2, "学习小结 Learning Summary", 137],

        [1, "附录 Appendix", 138],
        [2, "词性对照表 Abbreviations of Parts of Speech", 138],
        [2, "词语表 Vocabulary List", 139],
        [2, "专有名词表 Proper Nouns", 146],
    ]

    merged_doc.set_toc(toc)

    # Document metadata
    meta = {
        "title": "新HSK教程4下 (New HSK Course 4B) - 拼音全文注音版",
        "author": "北京语言大学出版社 / Antigravity Pinyin Project",
        "subject": "HSK 4B Complete Textbook with Ruby Pinyin and High-Fidelity Vector Typography",
        "keywords": "HSK, HSK 4B, Chinese Pinyin, Ruby Annotations, Peking Opera, Modern China, Chinese Course",
        "creator": "Antigravity Autonomous Agent (Google DeepMind)",
        "producer": "PyMuPDF & Microsoft Edge Headless Engine"
    }
    merged_doc.set_metadata(meta)

    print("Saving master consolidated PDF...")
    merged_doc.save(FINAL_PDF, garbage=4, deflate=True)
    merged_doc.close()

    size_mb = os.path.getsize(FINAL_PDF) / (1024 * 1024)
    print(f"SUCCESS! Master PDF created at: {FINAL_PDF} ({size_mb:.2f} MB, 146 pages)")

if __name__ == "__main__":
    merge_pdf()
