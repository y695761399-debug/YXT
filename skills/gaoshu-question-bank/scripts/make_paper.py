#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate a Word exam paper and answer key from a JSON manifest.

Usage:
  python make_paper.py --manifest paper.json --out paper.docx --answers-out paper-answers.docx
"""
import argparse
import json
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


def set_run_font(run, east="宋体", size=11, bold=False, ascii_font="Times New Roman"):
    run.font.name = ascii_font
    run.font.size = Pt(size)
    run.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east)


def add_text(doc, text, east="宋体", size=11, bold=False, align=None,
             before=0, after=0, line=1.5, prefix=""):
    lines = str(text).split("\n")
    for index, line_text in enumerate(lines):
        paragraph = doc.add_paragraph()
        if align is not None:
            paragraph.alignment = align
        fmt = paragraph.paragraph_format
        fmt.space_before = Pt(before)
        fmt.space_after = Pt(after)
        fmt.line_spacing = line
        if index == 0 and prefix:
            line_text = prefix + line_text
        run = paragraph.add_run(line_text)
        set_run_font(run, east, size, bold)
    return paragraph


def new_document():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.0)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    return doc


def computed_total(manifest):
    return sum(int(q.get("score", 0))
               for section in manifest.get("sections", [])
               for q in section.get("questions", []))


def build_document(manifest, include_answers):
    doc = new_document()
    title = manifest.get("title", "高等数学试卷")
    if include_answers:
        title = title + "（参考答案与解析）"
    add_text(doc, title, east="黑体", size=16, bold=True,
             align=WD_ALIGN_PARAGRAPH.CENTER, after=6, line=1.2)
    subtitle = manifest.get("subtitle", "")
    if subtitle:
        add_text(doc, subtitle, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER,
                 after=4, line=1.2)

    if not include_answers:
        info = manifest.get(
            "info_line",
            "班级：____________    姓名：____________    学号：____________    得分：____________",
        )
        add_text(doc, info, size=10.5, after=4, line=1.2)
        duration = manifest.get("duration", "")
        total = manifest.get("total_score", computed_total(manifest))
        meta = []
        if duration:
            meta.append(f"考试时间：{duration}")
        meta.append(f"满分：{total} 分")
        add_text(doc, "　".join(meta), size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER,
                 after=6, line=1.2)

        sections = manifest.get("sections", [])
        table = doc.add_table(rows=2, cols=len(sections) + 2)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        headers = ["题号"] + [s.get("label", s.get("name", "")) for s in sections] + ["总分"]
        for column, text in enumerate(headers):
            cell = table.cell(0, column)
            cell.text = ""
            paragraph = cell.paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_run_font(paragraph.add_run(text), "宋体", 10, True)
        for column, text in enumerate(["得分"] + [""] * (len(sections) + 1)):
            cell = table.cell(1, column)
            cell.text = ""
            paragraph = cell.paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_run_font(paragraph.add_run(text), "宋体", 10, False)
        add_text(doc, "", size=6, after=4, line=1.0)

    question_number = 1
    for section in manifest.get("sections", []):
        name = section.get("name", "")
        add_text(doc, name, east="黑体", size=12, bold=True,
                 before=8, after=2, line=1.3)
        instruction = section.get("instruction", "")
        if instruction:
            add_text(doc, instruction, size=10.5, after=2, line=1.3)
        for question in section.get("questions", []):
            prefix = f"{question_number}. "
            body = question.get("body", "").strip()
            add_text(doc, body, size=11, before=2, after=2, line=1.5, prefix=prefix)
            question_number += 1
            if include_answers:
                answer = question.get("answer", "").strip()
                solution = question.get("solution", "").strip()
                if answer:
                    add_text(doc, f"【答案】{answer}", size=10.5, before=2, after=0, line=1.3)
                if solution:
                    add_text(doc, f"【解析】{solution}", size=10.5, after=4, line=1.3)
    return doc


def main():
    parser = argparse.ArgumentParser(description="Generate Word exam paper from JSON manifest")
    parser.add_argument("--manifest", required=True, help="Path to JSON manifest")
    parser.add_argument("--out", required=True, help="Output question paper .docx")
    parser.add_argument("--answers-out", default="", help="Output answer key .docx (default: <out>-参考答案.docx)")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    total = computed_total(manifest)
    declared = manifest.get("total_score")
    if declared is not None and int(declared) != total:
        print(f"WARNING: total_score={declared} but section scores sum to {total}")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    build_document(manifest, include_answers=False).save(str(out_path))
    print(f"saved: {out_path} ({total} points)")

    answers_path = Path(args.answers_out) if args.answers_out else out_path.with_name(out_path.stem + "-参考答案.docx")
    answers_path.parent.mkdir(parents=True, exist_ok=True)
    build_document(manifest, include_answers=True).save(str(answers_path))
    print(f"saved: {answers_path}")


if __name__ == "__main__":
    main()
