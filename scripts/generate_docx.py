#!/usr/bin/env python3
"""Generate a .docx file from a JSON manifest of project documentation."""

import argparse
import json
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Inches, Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml.ns import qn, nsdecls
    from docx.oxml import parse_xml
except ImportError:
    sys.exit(
        "python-docx is not installed. Run: pip3 install python-docx"
    )


def setup_styles(doc: Document) -> None:
    """Configure custom styles for the document."""
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.15

    for level in range(1, 4):
        heading = doc.styles[f"Heading {level}"]
        heading.font.name = "Calibri"
        heading.font.color.rgb = RGBColor(0x1A, 0x56, 0xDB)

    code_style = doc.styles.add_style("CodeBlock", WD_STYLE_TYPE.PARAGRAPH)
    code_style.font.name = "Consolas"
    code_style.font.size = Pt(9)
    code_style.paragraph_format.space_before = Pt(4)
    code_style.paragraph_format.space_after = Pt(4)
    code_style.paragraph_format.left_indent = Cm(0.5)


def add_code_block(doc: Document, code: str, language: str) -> None:
    """Add a formatted code block to the document."""
    if language:
        p = doc.add_paragraph(f"{language}", style="Normal")
        p.runs[0].font.size = Pt(8)
        p.runs[0].font.color.rgb = RGBColor(0x6B, 0x6B, 0x6B)

    for line in code.split("\n"):
        p = doc.add_paragraph(line, style="CodeBlock")
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F0F0F0"/>')
        p.paragraph_format.element.get_or_add_pPr().append(shading)

    doc.add_paragraph()


def add_beginner_note(doc: Document, note: dict) -> None:
    """Add a beginner-friendly callout box."""
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"

    cell = table.rows[0].cells[0]
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E8F4FD"/>')
    cell._tc.get_or_add_tcPr().append(shading)

    cell.text = ""
    title_p = cell.paragraphs[0]
    title_run = title_p.add_run("💡 Beginner's Note")
    title_run.bold = True
    title_run.font.size = Pt(11)
    title_run.font.color.rgb = RGBColor(0x1A, 0x56, 0xDB)

    if note.get("summary"):
        cell.add_paragraph()
        p = cell.add_paragraph()
        p.add_run("What this does: ").bold = True
        p.add_run(note["summary"])

    if note.get("syntax_spotlight"):
        cell.add_paragraph()
        p = cell.add_paragraph()
        p.add_run("Syntax to know: ").bold = True
        for i, item in enumerate(note["syntax_spotlight"]):
            if i > 0:
                p.add_run(" | ")
            p.add_run(f"{item['element']}: {item['explanation']}")

    if note.get("functions"):
        cell.add_paragraph()
        p = cell.add_paragraph()
        p.add_run("Function breakdown:").bold = True

        func_table = cell.add_table(rows=1, cols=4)
        func_table.style = "Table Grid"
        headers = ["Function", "What It Does", "Parameters", "Returns"]
        for i, header in enumerate(headers):
            func_table.rows[0].cells[i].text = ""
            run = func_table.rows[0].cells[i].paragraphs[0].add_run(header)
            run.bold = True
            run.font.size = Pt(9)

        for func in note["functions"]:
            row = func_table.add_row()
            row.cells[0].text = func.get("name", "")
            row.cells[1].text = func.get("description", "")
            row.cells[2].text = func.get("params", "")
            row.cells[3].text = func.get("returns", "")
            for cell in row.cells:
                for p in cell.paragraphs:
                    for run in p.runs:
                        run.font.size = Pt(9)

    if note.get("gotcha"):
        cell.add_paragraph()
        p = cell.add_paragraph()
        p.add_run("⚠ Watch out: ").bold = True
        p.add_run(note["gotcha"])

    doc.add_paragraph()


def add_term_definition(doc: Document, term: str, definition: str) -> None:
    """Add an inline term definition callout."""
    p = doc.add_paragraph()
    run = p.add_run(f"📖 {term} — ")
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x6B, 0x6B, 0x6B)
    run2 = p.add_run(definition)
    run2.font.size = Pt(10)
    run2.font.italic = True
    run2.font.color.rgb = RGBColor(0x6B, 0x6B, 0x6B)


def generate_docx(manifest: dict, output_path: str, project_dir: str | None = None) -> None:
    """Generate a .docx file from a JSON manifest."""

    # Resolve project_dir for file_ref resolution
    base_dir = Path(project_dir).resolve() if project_dir else Path.cwd()
    manifest_dir = None

    doc = Document()
    setup_styles(doc)

    title = doc.add_heading(manifest.get("title", "Project Documentation"), level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    if manifest.get("subtitle"):
        p = doc.add_paragraph(manifest["subtitle"])
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].font.size = Pt(12)

    doc.add_paragraph()

    doc.add_heading("Table of Contents", level=1)
    for section in manifest.get("sections", []):
        level = min(section.get("level", 1) + 1, 3)
        doc.add_paragraph(section["heading"], style="List Number")

    doc.add_page_break()

    stats = {"code_blocks": 0, "terms_defined": 0, "beginner_notes": 0}

    for section in manifest.get("sections", []):
        level = min(section.get("level", 1) + 1, 3)
        doc.add_heading(section["heading"], level=level)

        for item in section.get("content", []):
            item_type = item.get("type", "paragraph")

            if item_type == "paragraph":
                doc.add_paragraph(item.get("text", ""))

            elif item_type == "file_ref":
                # Resolve file path: absolute paths used as-is, relative paths
                # resolved against project_dir (or manifest parent dir as fallback).
                raw_path = item.get("file_path", "")
                file_path = Path(raw_path)

                if not file_path.is_absolute():
                    if manifest_dir:
                        file_path = (manifest_dir / raw_path).resolve()
                    else:
                        file_path = (base_dir / raw_path).resolve()

                if not file_path.exists():
                    doc.add_paragraph(
                        f"⚠ File not found: {raw_path}",
                        style="Normal"
                    )
                    doc.add_paragraph()
                    continue

                start = item.get("start_line", 1)
                end = item.get("end_line")

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        lines = f.readlines()

                    if end is None:
                        end = len(lines)

                    # Convert 1-based line numbers to 0-based indices
                    selected = "".join(lines[max(0, start - 1):min(len(lines), end)])
                    code = selected.rstrip("\n")
                except Exception as e:
                    doc.add_paragraph(
                        f"⚠ Failed to read {raw_path}: {e}",
                        style="Normal"
                    )
                    doc.add_paragraph()
                    continue

                language = item.get("language", "")
                add_code_block(doc, code, language)
                stats["code_blocks"] += 1

                if item.get("beginner_note"):
                    add_beginner_note(doc, item["beginner_note"])
                    stats["beginner_notes"] += 1

            elif item_type == "code_block":
                add_code_block(
                    doc,
                    item.get("code", ""),
                    item.get("language", ""),
                )
                stats["code_blocks"] += 1

                if item.get("beginner_note"):
                    add_beginner_note(doc, item["beginner_note"])
                    stats["beginner_notes"] += 1

            elif item_type == "term_def":
                add_term_definition(
                    doc,
                    item.get("term", ""),
                    item.get("definition", ""),
                )
                stats["terms_defined"] += 1

            elif item_type == "table":
                rows = item.get("rows", [])
                cols = item.get("cols", max(len(r) for r in rows) if rows else 1)
                table = doc.add_table(rows=max(len(rows), 1), cols=cols)
                table.style = "Table Grid"
                for i, row_data in enumerate(rows):
                    for j, cell_text in enumerate(row_data):
                        if j < cols:
                            table.rows[i].cells[j].text = str(cell_text)
                doc.add_paragraph()

    doc.save(output_path)
    print(f"Generated: {output_path}")
    print(
        f"Stats: {stats['code_blocks']} code blocks, "
        f"{stats['beginner_notes']} beginner notes, "
        f"{stats['terms_defined']} terms defined"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Generate a .docx from a JSON manifest of project docs"
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Path to JSON manifest file"
    )
    parser.add_argument(
        "--output", "-o", required=True, help="Path to output .docx file"
    )
    parser.add_argument(
        "--project-dir",
        "-p",
        default=None,
        help="Project root directory for resolving relative file_ref paths (defaults to CWD)",
    )
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    generate_docx(manifest, args.output, args.project_dir)


if __name__ == "__main__":
    main()
