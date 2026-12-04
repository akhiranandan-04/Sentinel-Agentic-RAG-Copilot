"""Minimal Markdown -> PDF renderer built on fpdf2.

Supports the subset used by the Aurora Dynamics knowledge base:
headings, paragraphs (with **bold** / `code` / links), bullet and numbered
lists, blockquotes, horizontal rules, fenced code, and pipe tables.

CLI:
    python scripts/md_to_pdf.py <input.md> [<input2.md> ...] [--outdir DIR]
"""

from __future__ import annotations

import re
import sys
import textwrap
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

FONT_DIR = Path("C:/Windows/Fonts")
FONTS = {
    "": "segoeui.ttf",
    "B": "segoeuib.ttf",
    "I": "segoeuii.ttf",
    "BI": "segoeuiz.ttf",
}

BODY_SIZE = 10.0
TABLE_SIZE = 8.5
LINE_H = 4.6          # mm leading for body text
TABLE_LINE_H = 4.0

H_RE = re.compile(r"^(#{1,6})\s+(.*)$")
HR_RE = re.compile(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$")
BULLET_RE = re.compile(r"^(\s*)([-*+])\s+(.*)$")
NUM_RE = re.compile(r"^(\s*)(\d+)[.)]\s+(.*)$")
QUOTE_RE = re.compile(r"^\s*>\s?(.*)$")
FENCE_RE = re.compile(r"^\s*```(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
INLINE_RE = re.compile(r"(\*\*.+?\*\*|__.+?__|`[^`]+`|\[[^\]]+\]\([^)]+\))")


def register_fonts(pdf: FPDF) -> None:
    for style, fname in FONTS.items():
        pdf.add_font("Segoe", style, str(FONT_DIR / fname))


def _inline_runs(text: str):
    """Yield (text, style) where style is '', 'B' or 'I'."""
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            yield part[2:-2], "B"
        elif part.startswith("__") and part.endswith("__"):
            yield part[2:-2], "I"
        elif part.startswith("`") and part.endswith("`"):
            yield part[1:-1], ""
        elif part.startswith("[") and "](" in part:
            yield part[1 : part.index("](")], ""
        else:
            yield part, ""


def _write_runs(pdf: FPDF, runs, size=BODY_SIZE, line_h=LINE_H) -> None:
    pdf.set_font("Segoe", "", size)
    for text, style in runs:
        if style:
            pdf.set_font("Segoe", style, size)
        pdf.write(line_h, text)
        if style:
            pdf.set_font("Segoe", "", size)


def _paragraph(pdf: FPDF, text: str) -> None:
    runs = list(_inline_runs(text.strip()))
    _write_runs(pdf, runs)
    pdf.ln(LINE_H)


def _bullets(pdf: FPDF, items) -> None:
    for indent, marker, text in items:
        level = max(0, len(indent) // 2)
        pdf.set_x(pdf.l_margin + 4 + level * 6)
        _write_runs(pdf, [("\u2022 ", "")] + list(_inline_runs(text)))
        pdf.ln(LINE_H)


def _numbered(pdf: FPDF, items) -> None:
    for indent, num, text in items:
        level = max(0, len(indent) // 2)
        pdf.set_x(pdf.l_margin + 4 + level * 6)
        _write_runs(pdf, [(f"{num}. ", "B")] + list(_inline_runs(text)))
        pdf.ln(LINE_H)


def _blockquote(pdf: FPDF, lines) -> None:
    pdf.set_x(pdf.l_margin + 6)
    pdf.set_text_color(90, 90, 90)
    for line in lines:
        _write_runs(pdf, list(_inline_runs(line)), size=9.5)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(LINE_H)


def _code_block(pdf: FPDF, lines) -> None:
    pdf.set_fill_color(244, 244, 246)
    pdf.set_font("Courier", "", 9)
    for line in lines:
        pdf.multi_cell(
            pdf.epw,
            4.4,
            line.replace("\t", "    "),
            fill=True,
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
    pdf.ln(1.5)


def _split_row(line: str):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def _is_table_row(line: str) -> bool:
    return line.strip().startswith("|") and line.strip().endswith("|")


def _table(pdf: FPDF, rows) -> None:
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    avail = pdf.epw
    weights = []
    for c in range(ncols):
        m = max(len(r[c]) for r in rows)
        weights.append(min(max(m, 8), 42))
    total = sum(weights)
    widths = [avail * w / total for w in weights]

    pdf.set_font("Segoe", "", TABLE_SIZE)
    for ri, row in enumerate(rows):
        cells = []
        for c in range(ncols):
            font_size = TABLE_SIZE
            char_w = 0.5 * font_size * 0.3528
            n_chars = max(4, int((widths[c] - 2.5) / char_w))
            wrapped = []
            for raw_line in row[c].split("\n"):
                wrapped.extend(textwrap.wrap(raw_line, n_chars) or [""])
            cells.append(wrapped)
        rowh = max(1, max(len(w) for w in cells)) * TABLE_LINE_H + 1.2
        if pdf.get_y() + rowh > pdf.h - pdf.b_margin:
            pdf.add_page()
        y0 = pdf.get_y()
        x0 = pdf.l_margin
        header = ri == 0
        for c in range(ncols):
            pdf.set_xy(x0, y0)
            pdf.set_font("Segoe", "B" if header else "", TABLE_SIZE)
            if header:
                pdf.set_fill_color(230, 236, 245)
            pdf.multi_cell(
                widths[c],
                TABLE_LINE_H,
                "\n".join(cells[c]),
                border=1,
                align="L",
                fill=header,
            )
            x0 += widths[c]
        pdf.set_xy(pdf.l_margin, y0 + rowh)
    pdf.ln(1.5)


def _heading(pdf: FPDF, level: int, text: str) -> None:
    sizes = {1: 19, 2: 14.5, 3: 12, 4: 11, 5: 10.5, 6: 10.5}
    size = sizes[level]
    pdf.ln(2 if level > 1 else 3)
    if level == 1:
        pdf.set_fill_color(28, 60, 110)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Segoe", "B", size)
        pdf.multi_cell(pdf.epw, size * 0.52, " " + text, fill=True,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_text_color(0, 0, 0)
    elif level == 2:
        pdf.set_text_color(28, 60, 110)
        pdf.set_font("Segoe", "B", size)
        pdf.multi_cell(pdf.epw, size * 0.5, text,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_text_color(0, 0, 0)
        pdf.set_draw_color(28, 60, 110)
        y = pdf.get_y() + 0.6
        pdf.line(pdf.l_margin, y, pdf.w - pdf.r_margin, y)
        pdf.ln(2)
    else:
        pdf.set_font("Segoe", "B", size)
        pdf.multi_cell(pdf.epw, size * 0.5, text,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)


def render_markdown(pdf: FPDF, md: str) -> None:
    lines = md.replace("\r\n", "\n").split("\n")
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]

        if FENCE_RE.match(line):
            i += 1
            buf = []
            while i < n and not FENCE_RE.match(lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1
            _code_block(pdf, buf)
            continue

        if not line.strip():
            i += 1
            continue

        m = H_RE.match(line)
        if m:
            _heading(pdf, len(m.group(1)), m.group(2).strip())
            i += 1
            continue

        if HR_RE.match(line):
            pdf.ln(1)
            pdf.set_draw_color(180, 180, 180)
            pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
            pdf.ln(2)
            i += 1
            continue

        if _is_table_row(line) and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            rows = [_split_row(line)]
            i += 2
            while i < n and _is_table_row(lines[i]):
                rows.append(_split_row(lines[i]))
                i += 1
            _table(pdf, rows)
            continue

        if BULLET_RE.match(line):
            items = []
            while i < n and BULLET_RE.match(lines[i]):
                mm = BULLET_RE.match(lines[i])
                items.append((mm.group(1), mm.group(2), mm.group(3)))
                i += 1
            _bullets(pdf, items)
            continue

        if NUM_RE.match(line):
            items = []
            while i < n and NUM_RE.match(lines[i]):
                mm = NUM_RE.match(lines[i])
                items.append((mm.group(1), mm.group(2), mm.group(3)))
                i += 1
            _numbered(pdf, items)
            continue

        if QUOTE_RE.match(line):
            buf = []
            while i < n and QUOTE_RE.match(lines[i]):
                buf.append(QUOTE_RE.match(lines[i]).group(1))
                i += 1
            _blockquote(pdf, buf)
            continue

        # paragraph: gather until blank / block start
        buf = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not (
            H_RE.match(lines[i])
            or BULLET_RE.match(lines[i])
            or NUM_RE.match(lines[i])
            or QUOTE_RE.match(lines[i])
            or HR_RE.match(lines[i])
            or _is_table_row(lines[i])
            or FENCE_RE.match(lines[i])
        ):
            buf.append(lines[i].strip())
            i += 1
        _paragraph(pdf, " ".join(buf))


class DocPDF(FPDF):
    def __init__(self, title: str):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.doc_title = title
        self.set_margins(18, 16, 18)
        self.set_auto_page_break(auto=True, margin=16)
        register_fonts(self)
        self.set_title(title)
        self.set_author("Aurora Dynamics Pvt. Ltd. (fictional)")
        self.set_creator("Aurora Dynamics document generator")

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Segoe", "", 7.5)
        self.set_text_color(130, 130, 130)
        self.cell(0, 5, self.doc_title, align="L")
        self.cell(0, 5, "CONFIDENTIAL \u2014 INTERNAL USE ONLY", align="R")
        self.ln(6)
        self.set_draw_color(210, 210, 210)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(2)
        self.set_text_color(0, 0, 0)

    def footer(self):
        self.set_y(-14)
        self.set_font("Segoe", "", 7.5)
        self.set_text_color(130, 130, 130)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(1)
        self.cell(0, 5, "Aurora Dynamics Pvt. Ltd. \u2014 fictional company", align="L")
        self.set_x(-30)
        self.cell(0, 5, f"Page {self.page_no()}", align="R")


def cover_page(pdf: DocPDF, title: str, subtitle: str) -> None:
    pdf.add_page()
    pdf.set_fill_color(28, 60, 110)
    pdf.rect(0, 0, pdf.w, 60, style="F")
    pdf.set_xy(18, 22)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Segoe", "B", 20)
    pdf.multi_cell(0, 9, "AURORA DYNAMICS PVT. LTD.", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Segoe", "", 11)
    pdf.multi_cell(0, 6, "Fictional company \u2014 internal document set")
    pdf.set_text_color(0, 0, 0)
    pdf.set_xy(18, 80)
    pdf.set_font("Segoe", "B", 22)
    pdf.multi_cell(0, 11, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    pdf.set_font("Segoe", "", 12)
    pdf.set_text_color(70, 70, 70)
    pdf.multi_cell(0, 6, subtitle, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)
    pdf.set_xy(18, pdf.h - 40)
    pdf.set_font("Segoe", "", 9.5)
    pdf.multi_cell(
        0,
        5,
        "Classification: Confidential \u2014 Internal Use Only.\n"
        "This document is synthetic and generated for an Agentic RAG demo.\n"
        "No real person, salary or company is represented.",
    )


def markdown_to_pdf(md_path: Path, pdf_path: Path, title: str | None = None,
                    subtitle: str = "") -> int:
    text = md_path.read_text(encoding="utf-8")
    # first H1 becomes the title if not given
    first_h1 = next((m.group(2).strip() for m in (H_RE.match(l) for l in text.splitlines()) if m and len(m.group(1)) == 1), md_path.stem)
    doc_title = title or first_h1
    pdf = DocPDF(doc_title)
    cover_page(pdf, doc_title, subtitle or "Internal document")
    pdf.add_page()
    render_markdown(pdf, text)
    pdf.output(str(pdf_path))
    return page_count(pdf)


def page_count(pdf: FPDF) -> int:
    try:
        return len(pdf.pages)
    except Exception:
        return pdf.page_no()


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    outdir = Path("company_docs_pdf")
    if "--outdir" in argv:
        outdir = Path(argv[argv.index("--outdir") + 1])
    outdir.mkdir(parents=True, exist_ok=True)
    for md in args:
        p = Path(md)
        out = outdir / (p.stem + ".pdf")
        pages = markdown_to_pdf(p, out)
        print(f"{p.name} -> {out.name}: {pages} pages")


if __name__ == "__main__":
    main(sys.argv[1:])
