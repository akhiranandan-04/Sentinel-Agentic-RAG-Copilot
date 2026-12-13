"""Build the 8-page Sentinel interview explanation PDF.

The layout is composed by hand page by page (no auto page breaking) so the
document always lands on exactly eight pages. Numbers in this file are taken
from README sections 3-6 and from artifacts/eval_ragas.json /
artifacts/eval_ranx.json.

Usage:
    python scripts/build_interview_pdf.py
"""

from __future__ import annotations

import math
from pathlib import Path

from fpdf import FPDF

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = Path("C:/Windows/Fonts")
OUT_PATH = ROOT / "docs" / "Sentinel_Interview_Explanation.pdf"

PAGE_W, PAGE_H = 210.0, 297.0
L, R = 15.0, 15.0
CW = PAGE_W - L - R          # 180 mm
TOP = 14.0
BOTTOM = 283.0
TOTAL_PAGES = 8

# ---------------------------------------------------------------- palette ----
INK = (17, 24, 39)
NAVY = (12, 31, 56)
TEAL = (13, 122, 122)
TEAL_D = (9, 92, 92)
INDIGO = (67, 56, 202)
SLATE = (68, 82, 100)
MUTED = (126, 137, 151)
LINE = (216, 222, 230)
WASH = (244, 247, 250)
WASH2 = (236, 243, 246)
WHITE = (255, 255, 255)
GREEN = (21, 122, 61)
RED = (172, 34, 34)
AMBER = (158, 94, 6)

# --------------------------------------------------------------- helpers ----


class Doc(FPDF):
    def __init__(self) -> None:
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_margins(L, TOP, R)
        self.set_auto_page_break(False)
        self.add_font("body", "", str(FONT_DIR / "segoeui.ttf"))
        self.add_font("bold", "", str(FONT_DIR / "segoeuib.ttf"))
        self.add_font("ital", "", str(FONT_DIR / "segoeuii.ttf"))
        self.add_font("mono", "", str(FONT_DIR / "consola.ttf"))
        self.set_title("Sentinel - Agentic RAG Copilot | Interview Explanation Document")
        self.set_author("Sentinel - Agentic RAG Copilot")
        self.set_subject("Senior AI Engineer / Architect interview explanation")
        self.set_creator("scripts/build_interview_pdf.py")

    def footer(self) -> None:
        y = PAGE_H - 11.5
        self.set_draw_color(*LINE)
        self.set_line_width(0.3)
        self.line(L, y, PAGE_W - R, y)
        self.set_font("body", "", 6.9)
        self.set_text_color(*MUTED)
        self.set_xy(L, y + 1.6)
        self.cell(95, 4, "Sentinel - Agentic RAG Copilot", align="L")
        self.set_xy(PAGE_W - R - 95, y + 1.6)
        self.cell(95, 4, f"Interview Explanation Document  \u00b7  {self.page_no()} / {TOTAL_PAGES}", align="R")


def style(pdf: FPDF, font: str, size: float, color=INK) -> None:
    pdf.set_font(font, "", size)
    pdf.set_text_color(*color)


def wrap_lines(pdf: FPDF, text: str, width: float, size: float, font: str = "body") -> list[str]:
    pdf.set_font(font, "", size)
    out: list[str] = []
    for block in text.split("\n"):
        words = block.split()
        if not words:
            out.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if pdf.get_string_width(trial) <= width:
                cur = trial
            else:
                out.append(cur)
                cur = word
        out.append(cur)
    return out


def text_at(pdf: FPDF, text: str, x: float, y: float, width: float,
            size: float = 8.8, font: str = "body", color=INK,
            lh: float | None = None, align: str = "L") -> float:
    """Draw wrapped text, return the y just below it."""
    lh = lh or size * 0.47
    lines = wrap_lines(pdf, text, width, size, font)
    style(pdf, font, size, color)
    cy = y
    for line in lines:
        pdf.set_xy(x, cy)
        if align == "C":
            pdf.cell(width, lh, line, align="C")
        elif align == "J":
            pdf.cell(width, lh, line)
        else:
            pdf.cell(width, lh, line)
        cy += lh
    return cy


def rule(pdf: FPDF, y: float, x0: float = L, x1: float = PAGE_W - R,
         color=LINE, width: float = 0.3) -> None:
    pdf.set_draw_color(*color)
    pdf.set_line_width(width)
    pdf.line(x0, y, x1, y)


def section(pdf: FPDF, number: str, title: str, sub: str = "", y: float | None = None) -> float:
    y = pdf.get_y() if y is None else y
    pdf.set_fill_color(*NAVY)
    pdf.rect(L, y + 0.4, 2.0, 7.4, style="F")
    pdf.set_xy(L + 4.5, y - 0.9)
    style(pdf, "bold", 8.6, TEAL)
    pdf.cell(9, 8.6, number)
    pdf.set_xy(L + 12.5, y - 1.2)
    style(pdf, "bold", 12.6, NAVY)
    pdf.cell(CW - 12.5, 8.6, title)
    y += 8.4
    if sub:
        pdf.set_xy(L + 12.5, y)
        style(pdf, "ital", 8.0, MUTED)
        pdf.cell(CW - 12.5, 4, sub)
        y += 4.2
    rule(pdf, y + 0.6)
    return y + 3.0


def rrect(pdf: FPDF, x: float, y: float, w: float, h: float, fill=None,
          border=None, radius: float = 1.4, lw: float = 0.35) -> None:
    style_ = ""
    if fill is not None:
        pdf.set_fill_color(*fill)
        style_ += "F"
    if border is not None:
        pdf.set_draw_color(*border)
        pdf.set_line_width(lw)
        style_ += "D"
    if not style_:
        return
    try:
        pdf.rect(x, y, w, h, style=style_, round_corners=True, corner_radius=radius)
    except TypeError:  # older fpdf2
        pdf.rect(x, y, w, h, style=style_)


def pills(pdf: FPDF, items, x: float, y: float, width: float,
          size: float = 7.4, gap: float = 2.0, h: float = 5.6,
          fill=WASH2, color=SLATE, border=LINE, dot=TEAL) -> float:
    """Flow row of pills. Returns the y below the row."""
    cx, cy = x, y
    for item in items:
        pdf.set_font("body", "", size)
        w = pdf.get_string_width(item) + (7.4 if dot else 5.4)
        if cx + w > x + width:
            cx = x
            cy += h + gap
        rrect(pdf, cx, cy, w, h, fill=fill, border=border, radius=h / 2)
        if dot:
            pdf.set_fill_color(*dot)
            pdf.ellipse(cx + 2.4, cy + h / 2 - 0.75, 1.5, 1.5, style="F")
        style(pdf, "body", size, color)
        pdf.set_xy(cx + (4.9 if dot else 2.7), cy)
        pdf.cell(w - (4.9 if dot else 2.7), h, item)
        cx += w + gap
    return cy + h


def badge(pdf: FPDF, x: float, y: float, text: str, fill, color=WHITE,
          size: float = 6.6, h: float = 4.6, pad: float = 2.0) -> float:
    pdf.set_font("bold", "", size)
    w = pdf.get_string_width(text) + 2 * pad
    rrect(pdf, x, y, w, h, fill=fill, radius=1.0)
    style(pdf, "bold", size, color)
    pdf.set_xy(x, y)
    pdf.cell(w, h, text, align="C")
    return w


def arrow(pdf: FPDF, pts, color=SLATE, lw: float = 0.5, head: float = 2.3) -> None:
    pdf.set_draw_color(*color)
    pdf.set_line_width(lw)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        pdf.line(x1, y1, x2, y2)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    barbs = [(x2 - head * math.cos(ang + off), y2 - head * math.sin(ang + off))
             for off in (0.42, -0.42)]
    pdf.set_fill_color(*color)
    try:
        pdf.polygon([(x2, y2), *barbs], style="F")
    except Exception:  # pragma: no cover - older fpdf2
        for bx, by in barbs:
            pdf.line(x2, y2, bx, by)


def node(pdf: FPDF, x: float, y: float, w: float, h: float, title: str, sub: str = "",
         fill=WHITE, border=LINE, accent=None, tsize: float = 8.0,
         ssize: float = 6.4) -> None:
    rrect(pdf, x, y, w, h, fill=fill, border=border, radius=1.3)
    if accent:
        pdf.set_fill_color(*accent)
        pdf.rect(x + 0.15, y + 0.15, 1.1, h - 0.3, style="F")
    sub_lines = wrap_lines(pdf, sub, w - 4.0, ssize) if sub else []
    total = 3.6 + (len(sub_lines) * (ssize * 0.46) if sub_lines else 0)
    cy = y + (h - total) / 2 + 0.2
    style(pdf, "bold", tsize, INK)
    pdf.set_xy(x, cy)
    pdf.cell(w, 3.6, title, align="C")
    cy += 3.6
    for line in sub_lines:
        style(pdf, "body", ssize, MUTED)
        pdf.set_xy(x, cy)
        pdf.cell(w, ssize * 0.46, line, align="C")
        cy += ssize * 0.46


def table(pdf: FPDF, x: float, y: float, widths, rows, size: float = 7.8,
          head: bool = True, pad: float = 1.8, lh: float | None = None,
          head_fill=NAVY, head_color=WHITE, zebra: bool = True,
          bold_first: bool = False, aligns=None, weight=None) -> float:
    """Plain grid table with wrapped cells. Returns the y below it."""
    lh = lh or size * 0.48
    aligns = aligns or ["L"] * len(widths)
    cy = y
    for ri, row in enumerate(rows):
        cells = [wrap_lines(pdf, str(cell), w - 2 * pad, size) for cell, w in zip(row, widths)]
        cell_h = max(len(c) for c in cells) * lh + 2 * pad
        is_head = head and ri == 0
        if is_head:
            rrect(pdf, x, cy, sum(widths), cell_h, fill=head_fill, radius=1.0)
        elif zebra and (ri % 2 == 0):
            pdf.set_fill_color(*WASH)
            pdf.rect(x, cy, sum(widths), cell_h, style="F")
        if not is_head:
            rule(pdf, cy + cell_h, x, x + sum(widths), color=LINE, width=0.25)
        cx = x
        for ci, (lines, w) in enumerate(zip(cells, widths)):
            if is_head:
                font, color = "bold", head_color
            elif bold_first and ci == 0:
                font, color = "bold", INK
            else:
                font, color = "body", INK
            weight_ = weight(ci, ri) if weight else None
            if weight_ is not None:
                color = weight_
            style(pdf, font, size, color)
            ty = cy + pad
            for line in lines:
                pdf.set_xy(cx, ty)
                pdf.cell(w, lh, line, align=aligns[ci])
                ty += lh
            cx += w
        cy += cell_h
    return cy


# =============================================================== page 1 =====


def page_one(pdf: Doc) -> None:
    pdf.add_page()

    pdf.set_fill_color(*NAVY)
    pdf.rect(0, 0, PAGE_W, 62, style="F")
    pdf.set_fill_color(*TEAL)
    pdf.rect(0, 62, PAGE_W, 1.6, style="F")

    style(pdf, "bold", 7.4, (146, 190, 190))
    pdf.set_xy(L, 11.5)
    pdf.cell(CW, 4, "PROJECT EXPLANATION  \u00b7  SENIOR AI ENGINEER / ARCHITECT")

    style(pdf, "bold", 25.0, WHITE)
    pdf.set_xy(L, 18.0)
    pdf.cell(CW, 12, "Sentinel - Agentic RAG Copilot")

    style(pdf, "ital", 10.2, (203, 225, 231))
    pdf.set_xy(L, 31.5)
    pdf.cell(CW, 6, "Private knowledge first. Evidence graded before answering. Citations always.")

    style(pdf, "body", 7.6, (150, 176, 196))
    pdf.set_xy(L, 49.0)
    pdf.cell(CW, 4, "github.com/akhiranandan-04/Sentinel-Agentic-RAG-Copilot")

    y = 69.0
    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "PROJECT SNAPSHOT")
    y += 5.2

    overview = (
        "Sentinel answers natural-language policy questions over nine enterprise documents - HR, leave, "
        "payroll, expense, IT security, benefits, conduct - and refuses when the evidence is not there. "
        "A LangGraph state machine routes every question with deterministic regex, retrieves with Pinecone "
        "MMR plus a topic-expanded similarity pass, grades the retrieved evidence through a lexical-then-LLM "
        "grader, and only then allows generation. Weak private evidence escalates to graded web search with a "
        "single bounded rewrite. Every answer carries its document type, document code and section path, and "
        "every node execution is traced, measured and visible in a read-only observability dashboard."
    )
    y = text_at(pdf, overview, L, y, CW, size=9.0, lh=4.35, color=SLATE)

    y += 3.4
    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "STACK IN USE")
    y += 5.2

    stack = ["LangGraph 1.2.12", "Pinecone 7.3.0", "Groq \u00b7 gpt-oss-20b", "Tavily",
             "HuggingFace all-MiniLM-L6-v2", "FastAPI", "RAGAS", "ranx", "Docker"]
    y = pills(pdf, stack, L, y, CW, size=7.3, gap=2.0, h=5.6,
              fill=WHITE, border=LINE, color=INK) + 6.0

    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "BY THE NUMBERS")
    y += 5.6

    kpis = [
        ("1.00", "RAGAS FAITHFULNESS", "Baseline and after - no unsupported claims"),
        ("+0.1095", "ANSWER RELEVANCY", "0.7745 to 0.8840 after semantic chunking"),
        ("+0.1736", "RECALL@4 (RANX)", "0.6400 to 0.8136 with reranking"),
        ("0.8750", "MRR, RERANKED", "Against a 0.8000 baseline"),
        ("10 / 10", "GOLDEN QUESTIONS", "Full coverage at cutoff 4; 8 of 10 before reranking"),
        ("1,828", "VECTORS, 9 DOCUMENTS", "namespace langgraph-agentic-rag"),
    ]
    cw = (CW - 2 * 4.0) / 3
    for i, (value, label, sub) in enumerate(kpis):
        cx = L + (i % 3) * (cw + 4.0)
        cy = y + (i // 3) * 27.0
        rrect(pdf, cx, cy, cw, 23.4, fill=WHITE, border=LINE, radius=1.6)
        pdf.set_fill_color(*TEAL)
        pdf.rect(cx + 0.2, cy + 0.2, 1.2, 23.0, style="F")
        style(pdf, "bold", 15.5, NAVY)
        pdf.set_xy(cx + 4.0, cy + 2.6)
        pdf.cell(cw - 6, 7.4, value)
        style(pdf, "bold", 6.2, MUTED)
        pdf.set_xy(cx + 4.0, cy + 10.4)
        pdf.cell(cw - 6, 3.6, label)
        text_at(pdf, sub, cx + 4.0, cy + 14.2, cw - 7.0, size=6.7, lh=3.1, color=SLATE)
    y += 2 * 27.0 + 4.0

    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "DECISION FLOW")
    y += 5.8
    flow = ["Deterministic route", "Retrieve private KB", "Grade evidence", "Generate or escalate", "Cite + trace"]
    cw2 = (CW - 4 * 7.0) / 5
    for i, label in enumerate(flow):
        cx = L + i * (cw2 + 7.0)
        rrect(pdf, cx, y, cw2, 9.0, fill=WASH2, border=LINE, radius=1.2)
        style(pdf, "bold", 6.9, NAVY)
        pdf.set_xy(cx, y)
        pdf.cell(cw2, 9.0, label, align="C")
        if i < 4:
            arrow(pdf, [(cx + cw2 + 1.4, y + 4.5), (cx + cw2 + 6.0, y + 4.5)],
                  color=TEAL, lw=0.55, head=2.0)
    y += 9.0 + 10.0

    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "READING GUIDE")
    y += 6.4
    guide = [
        ("1", "Project snapshot", "the system in six numbers"),
        ("2", "Problem and motivation", "five failure modes, five principles"),
        ("3", "Architecture", "system tiers, then the graph"),
        ("4", "Lifecycle and decisions", "one question end to end, then trade-offs"),
        ("5", "Evaluation and observability", "RAGAS, ranx, the operational surface"),
        ("6", "The 90-second walkthrough", "a script you can deliver cold"),
        ("7", "Interview Q&A", "ten questions with model answers"),
    ]
    col_w = (CW - 8.0) / 2
    for i, (num, title, desc) in enumerate(guide):
        cx = L + (0.0 if i < 4 else col_w + 8.0)
        cy = y + (i % 4) * 8.6
        pdf.set_fill_color(*WASH2)
        pdf.ellipse(cx, cy + 0.3, 4.2, 4.2, style="F")
        style(pdf, "bold", 6.4, TEAL_D)
        pdf.set_xy(cx, cy + 0.3)
        pdf.cell(4.2, 4.2, num, align="C")
        style(pdf, "bold", 7.9, NAVY)
        pdf.set_xy(cx + 6.2, cy - 0.2)
        pdf.cell(col_w - 6.2, 4.2, title)
        style(pdf, "body", 7.2, MUTED)
        pdf.set_xy(cx + 6.2, cy + 4.0)
        pdf.cell(col_w - 6.2, 3.6, desc)
    y += 4 * 8.6 + 1.0

    pdf.set_xy(L, y)
    style(pdf, "ital", 6.8, MUTED)
    pdf.cell(CW, 4, "Corpus notice: Aurora Dynamics Pvt. Ltd. is fictional. Every document, employee and figure "
                    "in this repository is synthetic.")


# =============================================================== page 2 =====


def page_two(pdf: Doc) -> None:
    pdf.add_page()
    y = section(pdf, "2", "Problem and Motivation",
                "Why embed-retrieve-generate is not enough for enterprise policy answers")

    y = text_at(pdf, "Five failure modes show up the moment a naive RAG loop meets real policy documents. Each "
                     "one is a design constraint, and each constraint is answered by a named mechanism in the graph.",
                L, y + 1.0, CW, size=8.8, lh=4.2, color=SLATE)
    y += 3.0

    rows = [
        ["Naive RAG failure", "What it looks like in practice", "Sentinel's answer"],
        ["Fixed-size chunking shreds structure",
         "A notice-period clause is cut mid-sentence and loses its heading, so the embedding never sees what "
         "the chunk is about",
         "Semantic, markdown-aware chunking with heading-path prefixes (semantic-markdown-v3)"],
        ["Blind retrieval, then generation",
         "The model answers confidently from a chunk that never contained the fact",
         "An evidence grader labels chunks good or weak; only good evidence reaches a generator"],
        ["No path for out-of-KB questions",
         "A statutory ceiling is hallucinated out of stale internal text",
         "Graded web fallback with official-domain ranking and its own grader"],
        ["No recovery from a weak retrieval",
         "One weak retrieval equals one wrong answer, permanently",
         "LLM query rewrite sent back to the failing path, capped at MAX_RETRIES = 1"],
        ["No provenance",
         "\u201cBased on the private KB\u201d is useless under audit or to a manager",
         "Deterministic citation: document type, document code and section path"],
    ]
    y = table(pdf, L, y, [46, 62, 72], rows, size=8.1, bold_first=True) + 7.5

    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "WHY AN AGENTIC APPROACH, NOT A BIGGER PROMPT")
    y += 5.4
    for bullet in [
        "The private corpus is incomplete and quietly stale. Headcount, leave rules and benefit bands are "
        "internal facts; a statutory gratuity ceiling or a regulator's amendment is not, and no amount of "
        "re-indexing will put it there.",
        "Relevance is not sufficiency. A cosine score can say a chunk is about leave policy; it cannot say the "
        "chunk contains the number the employee asked for. Deciding that is a second, separate judgement.",
        "Enterprise answers need a decision trail. Who judged the evidence adequate, what was rejected and which "
        "document was cited has to survive the answer, because the answer gets forwarded.",
    ]:
        pdf.set_fill_color(*TEAL)
        pdf.ellipse(L + 0.8, y + 1.7, 1.5, 1.5, style="F")
        y = text_at(pdf, bullet, L + 5.0, y, CW - 5.0, size=8.9, lh=4.15, color=INK) + 2.2
    y += 5.2

    pdf.set_xy(L, y)
    style(pdf, "bold", 8.0, TEAL)
    pdf.cell(CW, 4, "FIVE DESIGN PRINCIPLES")
    y += 6.0

    principles = [
        ("Private KB first",
         "Company vocabulary routes internal by default. Web search is an escalation, never the opening move."),
        ("Evidence graded before answering",
         "good / weak is a gate with three consequences - answer, escalate or refuse. It is not a confidence "
         "number shown to the user."),
        ("Controlled web fallback",
         "_external_search_allowed() decides whether escalation is legitimate. An internal-only question gets a "
         "refusal, not an improvised external answer."),
        ("Rewrite plus bounded retry",
         "One rewrite, returned to failed_route, retry_count incremented once. The only cycle in the graph is "
         "bounded by construction rather than by a prompt instruction."),
        ("Source tracking and observability",
         "source_used and a per-node trace are part of the response contract, so a wrong route shows up in "
         "telemetry instead of in a complaint."),
    ]
    for i, (title, body) in enumerate(principles, start=1):
        pdf.set_fill_color(*NAVY)
        pdf.ellipse(L + 0.2, y + 1.2, 4.4, 4.4, style="F")
        style(pdf, "bold", 6.6, WHITE)
        pdf.set_xy(L + 0.2, y + 1.2)
        pdf.cell(4.4, 4.4, str(i), align="C")
        pdf.set_xy(L + 6.4, y)
        style(pdf, "bold", 9.2, NAVY)
        pdf.cell(CW - 6.4, 4.8, title)
        y += 5.2
        y = text_at(pdf, body, L + 6.4, y, CW - 8.0, size=8.7, lh=4.05, color=SLATE) + 3.8

    y += 1.0
    rrect(pdf, L, y, CW, 15.0, fill=WASH, border=LINE, radius=1.4)
    pdf.set_fill_color(*AMBER)
    pdf.rect(L + 0.2, y + 0.2, 1.2, 14.6, style="F")
    style(pdf, "bold", 7.6, INK)
    pdf.set_xy(L + 5.0, y + 2.0)
    pdf.cell(CW - 8, 4, "Deliberately left out")
    text_at(pdf, "An LLM router - it adds a model call to every query and makes the one decision that decides "
                 "whether private data is consulted non-deterministic. An unbounded agent loop - the retry budget "
                 "is a product decision, so it lives in a constant, not in a prompt.",
            L + 5.0, y + 6.2, CW - 8.5, size=7.8, lh=3.5, color=SLATE)


# =============================================================== page 3 =====


def page_three(pdf: Doc) -> None:
    pdf.add_page()
    section(pdf, "3", "Architecture",
            "Ten nodes over a typed state: routing, dual retrieval, two graders, three generators, one retry")

    # ---- 3.1 system diagram
    pdf.set_xy(L, 33.0)
    style(pdf, "bold", 8.4, NAVY)
    pdf.cell(CW, 4, "3.1  System architecture")
    pdf.set_xy(L + 52.0, 33.4)
    style(pdf, "ital", 7.4, MUTED)
    pdf.cell(CW - 52.0, 4, "one process, four external services, no hidden agents")
    y0 = 41.0
    node(pdf, L, y0, CW, 13.0, "Browser client  \u00b7  Chat UI + Analysis dashboard",
         "app/static/index.html  \u00b7  analysis.js  \u00b7  analysis.css  -  chat, trace inspector, read-only charts",
         fill=WHITE, accent=TEAL)
    arrow(pdf, [(105, y0 + 13.0), (105, y0 + 18.0)])
    style(pdf, "ital", 6.2, MUTED)
    pdf.set_xy(107, y0 + 13.8)
    pdf.cell(40, 3, "HTTPS / JSON")

    y1 = y0 + 18.0
    node(pdf, L, y1, CW, 17.0, "FastAPI service  \u00b7  app/main.py",
         "POST /api/chat   \u00b7   POST /api/ingest   \u00b7   GET /api/health   \u00b7   GET /api/metrics   \u00b7   GET /api/eval",
         fill=WHITE, accent=INDIGO)
    arrow(pdf, [(105, y1 + 17.0), (105, y1 + 22.0)])
    style(pdf, "ital", 6.2, MUTED)
    pdf.set_xy(107, y1 + 17.8)
    pdf.cell(45, 3, "engine.invoke(question)")

    y2 = y1 + 22.0
    node(pdf, L, y2, CW, 16.5, "AgenticRAGEngine  \u00b7  app/rag_engine.py",
         "regex router  \u00b7  MMR + expanded similarity  \u00b7  lexical + LLM graders  \u00b7  generators  \u00b7  "
         "citation assembler  \u00b7  upload registry",
         fill=WHITE, accent=TEAL)
    arrow(pdf, [(105, y2 + 16.5), (105, y2 + 21.5)])
    style(pdf, "ital", 6.2, MUTED)
    pdf.set_xy(107, y2 + 17.3)
    pdf.cell(45, 3, "compiled StateGraph")

    y3 = y2 + 21.5
    node(pdf, L, y3, CW, 14.0, "LangGraph StateGraph  \u00b7  10 nodes  \u00b7  typed AgentState",
         "question  \u00b7  current_query  \u00b7  kb_docs  \u00b7  web_results  \u00b7  kb_grade  \u00b7  web_grade  \u00b7  "
         "source_used  \u00b7  retry_count  \u00b7  trace[]",
         fill=WASH2, accent=NAVY)

    y4 = y3 + 14.0
    services = [
        ("Pinecone", "1,828 vectors  \u00b7  index industry-agentic-rag-kb  \u00b7  MMR + similarity"),
        ("Groq  \u00b7  gpt-oss-20b", "evidence grading  \u00b7  grounded generation  \u00b7  query rewrite"),
        ("Tavily + keyless ladder", "web search  \u00b7  Wikipedia statutory supplement"),
        ("HuggingFace MiniLM", "all-MiniLM-L6-v2  \u00b7  CPU embeddings, no GPU"),
    ]
    bw = (CW - 3 * 3.0) / 4
    for i, (title, sub) in enumerate(services):
        bx = L + i * (bw + 3.0)
        arrow(pdf, [(bx + bw / 2, y4 + 1.0), (bx + bw / 2, y4 + 6.0)], color=MUTED, lw=0.4, head=1.8)
        node(pdf, bx, y4 + 6.0, bw, 14.5, title, sub, fill=WHITE, border=LINE, tsize=7.4, ssize=6.0)

    y5 = y4 + 6.0 + 14.5 + 3.0
    style(pdf, "ital", 6.9, MUTED)
    text_at(pdf, "Side channel: node-level {node, detail} steps accumulate in state['trace'], the engine appends "
                 "them to artifacts/telemetry.json, and /api/metrics + /api/eval read that store read-only - the "
                 "observability path never touches a chat request.",
            L, y5, CW, size=6.9, lh=3.2, font="ital")

    # ---- 3.2 graph
    sy = 151.0
    section(pdf, "3.2", "LangGraph control flow", y=sy)

    R0Y, R1Y, R2Y, R3Y = 166.0, 188.0, 210.0, 232.0
    H = 12.5
    c1, c2, c3 = (L, 50.0), (69.0, 50.0), (123.0, 46.0)

    node(pdf, 15, R0Y + 1.5, 30, 9.0, "START", "", fill=NAVY, border=NAVY, tsize=6.8)
    style(pdf, "bold", 6.8, WHITE)
    pdf.set_xy(15, R0Y + 1.5)
    pdf.cell(30, 9.0, "START", align="C")
    node(pdf, 52, R0Y, 76, H, "route_question",
         "deterministic regex  \u00b7  company / external / direct  \u00b7  no model call",
         fill=WASH2, accent=TEAL)
    arrow(pdf, [(45, R0Y + 6.0), (51.5, R0Y + 6.0)])

    # fan-out to the three first-hop nodes
    mid = R0Y + H + 3.0
    pdf.set_draw_color(*SLATE)
    pdf.set_line_width(0.5)
    pdf.line(90, R0Y + H, 90, mid)
    pdf.line(40, mid, 146, mid)
    for x in (40, 94, 146):
        arrow(pdf, [(x, mid), (x, R1Y + 0.6)])

    node(pdf, c1[0], R1Y, c1[1], H, "retrieve_kb",
         "MMR k=6 / fetch_k=20  +  expanded similarity  \u00b7  dedupe, cap 10")
    node(pdf, c2[0], R1Y, c2[1], H, "search_web",
         "Tavily, then keyless providers  \u00b7  Title / URL / Content")
    node(pdf, c3[0], R1Y, c3[1], H, "direct_answer",
         "greeting or general knowledge  \u00b7  one LLM call  \u00b7  END")

    node(pdf, c1[0], R2Y, c1[1], H, "grade_kb_evidence",
         "lexical fast path, then LLM  \u00b7  good -> generate")
    node(pdf, c2[0], R2Y, c2[1], H, "grade_web_evidence",
         "JSON, then plain LLM  \u00b7  good -> generate")
    node(pdf, c3[0], R2Y, c3[1], H, "rewrite_query",
         "rewrites current_query  \u00b7  back to failed_route")

    node(pdf, c1[0], R3Y, c1[1], 12.0, "generate_from_kb",
         "grounded prompt  \u00b7  server-side citation footer  \u00b7  END", fill=WASH, accent=GREEN)
    node(pdf, c2[0], R3Y, c2[1], 12.0, "generate_from_web",
         "graded web evidence  \u00b7  title + hostname citation  \u00b7  END", fill=WASH, accent=GREEN)
    node(pdf, c3[0], R3Y, c3[1], 12.0, "answer_insufficient",
         "\u201cnot enough evidence\u201d + the reason  \u00b7  END", fill=WASH, accent=AMBER)

    # retrieve/search -> graders
    arrow(pdf, [(40, R1Y + H), (40, R2Y + 0.6)])
    arrow(pdf, [(94, R1Y + H), (94, R2Y + 0.6)])
    # graders -> generators
    arrow(pdf, [(40, R2Y + H), (40, R3Y + 0.6)])
    arrow(pdf, [(94, R2Y + H), (94, R3Y + 0.6)])
    # weak KB evidence may escalate to the web (through the 65-69 gutter)
    arrow(pdf, [(65.4, R2Y + 3.0), (67.3, R2Y + 3.0), (67.3, R1Y + 6.0), (70.4, R1Y + 6.0)])
    # weak web evidence, retry budget left -> rewrite
    arrow(pdf, [(119.4, R2Y + 6.0), (124.2, R2Y + 6.0)])
    # rewrite returns to the route that failed (lane between rows 1 and 2)
    arrow(pdf, [(169.4, R2Y + 3.0), (172.5, R2Y + 3.0), (172.5, R1Y + H + 4.5), (114.0, R1Y + H + 4.5),
                (114.0, R1Y + H - 0.8)])
    # weak KB evidence on an internal-only question -> refusal (lane between rows 2 and 3)
    arrow(pdf, [(30, R2Y + H), (30, R2Y + H + 4.5), (136.0, R2Y + H + 4.5), (136.0, R3Y + 0.8)])

    style(pdf, "ital", 6.9, MUTED)
    text_at(pdf, "Outgoing conditions are written into each node box because they are the actual edge predicates. "
                 "The only cycle is rewrite_query returning to the route that failed, bounded by MAX_RETRIES = 1. "
                 "A second weak web grade ends at answer_insufficient rather than a third attempt.",
            L, R3Y + 15.0, CW, size=6.9, lh=3.2, font="ital")


# =============================================================== page 4 =====


def page_four(pdf: Doc) -> None:
    pdf.add_page()
    y = section(pdf, "4", "Query Lifecycle and Design Decisions",
                "One question end to end, then the reasoning behind each structural choice")

    steps = [
        ("Ingress",
         "POST /api/chat validates the payload and invokes the compiled graph with a fresh AgentState: question, "
         "empty kb_docs and web_results, retry_count = 0, empty trace."),
        ("Route",
         "A regex router runs before any model call. Company and policy vocabulary routes to retrieve_kb; live or "
         "statutory signals route to search_web; greetings and general knowledge route to direct_answer. Cost: "
         "microseconds, and it is testable against the golden set."),
        ("Retrieve",
         "Pinecone MMR (k = 6, fetch_k = 20, lambda = 0.5) buys diversity across sections; a topic-expanded "
         "similarity pass buys precision when the user's words differ from the policy's. The deduplicated union "
         "is capped at 10 chunks. Heading paths are embedded with the text, so \u201cLeave & Attendance Policy > "
         "11. FAQ\u201d travels with the content."),
        ("Grade",
         "The lexical fast path checks whether answer-bearing tokens - the number, date or named role - actually "
         "appear in the retrieved chunks. Ambiguous evidence goes to a structured-output LLM grader that must "
         "return good or weak. Weak private evidence on an internal-only question ends at answer_insufficient."),
        ("Generate and cite",
         "The generator sees only graded evidence; tables are read row-wise. Citations are assembled server-side "
         "from DOCUMENT_TYPES and DOCUMENT_CODES - \u201cSources: Leave & Attendance Policy - 11. Frequently Asked "
         "Questions\u201d - and the model never writes them."),
        ("Trace",
         "Every node appends {node, detail} to state['trace']. The engine records telemetry, the UI renders a "
         "trace inspector, and /api/metrics + /api/eval read the same store without touching the chat path."),
    ]
    label_w = 36.0
    for i, (name, body) in enumerate(steps, start=1):
        pdf.set_fill_color(*TEAL)
        pdf.ellipse(L + 0.2, y + 1.1, 4.6, 4.6, style="F")
        style(pdf, "bold", 7.0, WHITE)
        pdf.set_xy(L + 0.2, y + 1.1)
        pdf.cell(4.6, 4.6, str(i), align="C")
        pdf.set_xy(L + 6.6, y)
        style(pdf, "bold", 8.6, NAVY)
        pdf.cell(label_w - 6.6, 4.6, name)
        pdf.set_xy(L + label_w, y)
        y_end = text_at(pdf, body, L + label_w, y, CW - label_w, size=8.6, lh=4.0, color=SLATE)
        y = max(y_end, y + 4.6) + 3.0

    y += 1.6
    rrect(pdf, L, y, CW, 17.5, fill=WASH, border=LINE, radius=1.4)
    pdf.set_fill_color(*INDIGO)
    pdf.rect(L + 0.2, y + 0.2, 1.2, 17.1, style="F")
    style(pdf, "bold", 7.6, INK)
    pdf.set_xy(L + 5.0, y + 2.2)
    pdf.cell(CW - 8, 4, "The web branch, concretely")
    text_at(pdf, "Weak web evidence triggers exactly one rewrite - an LLM call that rewrites current_query, never "
                 "the original question. \u201cWhat is the current statutory gratuity ceiling?\u201d scored weak on "
                 "the first pass, was rewritten to statutory phrasing, and then answered from the Payment of "
                 "Gratuity Act with a hostname citation. A second weak grade ends in insufficient_evidence with a "
                 "stated reason.",
            L + 5.0, y + 6.4, CW - 8.5, size=7.8, lh=3.45, color=SLATE)
    y += 17.5 + 6.0

    y = section(pdf, "4.2", "Key design decisions", y=y)

    decisions = [
        ["Decision", "Why this", "Cost accepted"],
        ["LangGraph StateGraph, not a linear chain",
         "Retry and refusal become graph edges over a typed state: control flow is reviewable, every node is "
         "testable in isolation, and the graph shape is the architecture document",
         "More code than a chain, and the graph must be maintained as the flow evolves"],
        ["Dual retrieval: MMR + expanded similarity",
         "MMR buys coverage across sections; the similarity pass buys precision when user wording differs from "
         "policy wording (\u201ccasual\u201d vs \u201cCL\u201d)",
         "Two Pinecone reads per company question - bounded by dedupe and a 10-chunk cap"],
        ["Structured good / weak grading",
         "Turns \u201cis this enough to answer?\u201d into an explicit, assertable decision instead of an implicit "
         "hope that the model ignores bad context",
         "One extra model call on the ambiguous path; latency bought with honesty"],
        ["Lexical fast path before the LLM grader",
         "The common case is a number sitting in the chunk; checking for it is free, deterministic and local",
         "Paraphrased evidence still needs the LLM grader, so the hybrid is not cost-free"],
        ["Deterministic chunk IDs + SHA-256 dedupe",
         "Re-indexing deletes by chunking_version and uploads dedupe by content hash, so strategies never mix and "
         "the same PDF cannot be indexed twice",
         "Version discipline: a stale version left behind fails silently, so it is on the checklist"],
        ["Server-side citation, never model citations",
         "Provenance must be assertable: the golden set checks doc_code and section, which only works if code "
         "writes them",
         "One lookup per answer, and the model cannot phrase citations conversationally"],
    ]
    y = table(pdf, L, y, [44, 78, 58], decisions, size=7.6, bold_first=True) + 7.0

    rrect(pdf, L, y, CW, 17.0, fill=WASH2, border=LINE, radius=1.4)
    pdf.set_fill_color(*TEAL)
    pdf.rect(L + 0.2, y + 0.2, 1.2, 16.6, style="F")
    style(pdf, "bold", 7.6, INK)
    pdf.set_xy(L + 5.0, y + 2.2)
    pdf.cell(CW - 8, 4, "What keeps the design honest")
    text_at(pdf, "The golden set asserts source_used, doc_code and section for 25 questions, so a routing or "
                 "citation regression fails a check instead of a demo. RAGAS and ranx rerun into versioned "
                 "artifacts whenever chunking or prompts change, and the dashboard reads the same artifacts - "
                 "so a regression is visible in the project, not discovered by a user.",
            L + 5.0, y + 6.4, CW - 8.5, size=8.0, lh=3.6, color=SLATE)


# =============================================================== page 5 =====


def page_five(pdf: Doc) -> None:
    pdf.add_page()
    y = section(pdf, "5", "Evaluation, Observability and Production Readiness",
                "Two independent evaluations over the same corpus, and the operational surface around them")

    half = (CW - 6.0) / 2
    # left: RAGAS
    pdf.set_xy(L, y)
    style(pdf, "bold", 8.2, NAVY)
    pdf.cell(half, 4, "GENERATION QUALITY  \u00b7  RAGAS")
    ragas = [
        ["Metric", "Base", "After", "Delta"],
        ["Faithfulness", "1.0000", "1.0000", "0.0000"],
        ["Answer relevancy", "0.7745", "0.8840", "+0.1095"],
        ["Context precision", "1.0000", "0.9500", "-0.0500"],
        ["Context recall", "1.0000", "1.0000", "0.0000"],
    ]
    table(pdf, L, y + 5.0, [42, 16, 16, 16], ragas, size=7.3,
          aligns=["L", "R", "R", "R"])

    # right: ranx
    rx = L + half + 6.0
    pdf.set_xy(rx, y)
    style(pdf, "bold", 7.8, NAVY)
    pdf.cell(half, 4, "RETRIEVAL QUALITY  \u00b7  RANX")
    ranx = [
        ["Metric", "Base", "No rerank", "Rerank"],
        ["Recall@4", "0.6400", "0.5636", "0.8136"],
        ["Recall@10", "0.6400", "0.7086", "0.8136"],
        ["MRR", "0.8000", "0.7033", "0.8750"],
        ["nDCG@4", "0.7025", "0.5830", "0.7975"],
        ["nDCG@10", "0.6446", "0.6282", "0.7678"],
    ]
    table(pdf, rx, y + 5.0, [34, 18, 20, 18], ranx, size=7.3,
          aligns=["L", "R", "R", "R"])

    y += 5.0 + 4 * 9.2 + 10.0
    pdf.set_xy(L, y)
    style(pdf, "bold", 7.8, NAVY)
    pdf.cell(CW, 4, "WHAT THE NUMBERS ACTUALLY SAY")
    y += 5.2
    for bullet in [
        "Faithfulness holds at 1.0 in both configurations. There was no headroom to gain, so no gain is claimed - "
        "grounding comes from grading plus quoting prompts, not from luck.",
        "Answer relevancy +0.1095 is the generation-side win: answers address the question more directly once "
        "chunks stop being shredded mid-sentence.",
        "Context precision -0.05 is the accepted cost of broader context. Recall@4 +0.1736 and relevancy +0.1095 "
        "buy it back, and the trade is documented rather than hidden.",
        "Semantic chunking alone regresses Recall@4 (0.6400 to 0.5636). The honest claim is \u201cbetter chunks "
        "plus reranking\u201d, and after_rerank leads all five retrieval metrics and closes the two baseline "
        "coverage gaps (q02 casual leave, q10 mission) to 10 / 10 at cutoff 4.",
    ]:
        pdf.set_fill_color(*TEAL)
        pdf.ellipse(L + 0.8, y + 1.6, 1.5, 1.5, style="F")
        y = text_at(pdf, bullet, L + 5.0, y, CW - 5.0, size=8.9, lh=4.15, color=INK) + 2.2

    y += 6.0
    y = section(pdf, "5.2", "Observability", y=y)
    for bullet in [
        "Per-node trace: the trace inspector expands the last executions with node-level detail - which grader "
        "fired, what it returned, how many chunks survived dedupe.",
        "Operational series: p50 / p95 / p99 latency, source mix (KB, web, direct, refusal), hourly volume, token "
        "consumption, KB hit rate and web fallback rate, plus a vector-store panel.",
        "Completeness grid: required keys present, index reachability, embedding model, document and chunk "
        "counts, upload registry, retry guard, and any missing environment variables.",
        "Two honest modes: under three recorded queries the dashboard says \u201cPreview telemetry\u201d and labels "
        "seeded charts; real traffic flips it to recorded artifacts. Evaluation cards always read the real RAGAS "
        "and ranx artifacts.",
    ]:
        pdf.set_fill_color(*TEAL)
        pdf.ellipse(L + 0.8, y + 1.6, 1.5, 1.5, style="F")
        y = text_at(pdf, bullet, L + 5.0, y, CW - 5.0, size=8.9, lh=4.15, color=INK) + 2.2

    y += 5.8
    y = section(pdf, "5.3", "Production readiness", y=y)
    for bullet in [
        "Ingestion: PDF / DOCX / TXT / MD up to 20 MB, SHA-256 dedupe, a 900 / 120 splitter for uploads, an "
        "optional ADMIN_API_KEY lock and a registry persisted beside the telemetry store.",
        "Failure behaviour is explicit: one retry ceiling, refusals carry a reason, /api/health reports vector "
        "count plus missing keys, and the service fails fast without PINECONE_API_KEY or GROQ_API_KEY.",
        "Serving: FastAPI plus a static dashboard in one container that runs as uid 10001, bakes the embedding "
        "model into the image so startup never waits on a model download, and binds PORT for App Platform.",
    ]:
        pdf.set_fill_color(*TEAL)
        pdf.ellipse(L + 0.8, y + 1.6, 1.5, 1.5, style="F")
        y = text_at(pdf, bullet, L + 5.0, y, CW - 5.0, size=8.9, lh=4.15, color=INK) + 2.2

    y += 5.0
    y = section(pdf, "5.4", "The corpus behind the numbers", y=y)
    corpus = [
        "CO-00 Company Overview", "HR-HB Employee Handbook", "LV-02 Leave & Attendance",
        "DIR-03 Employee Directory", "PAY-04 Payroll", "FIN-05 Expenses",
        "IT-06 IT Security", "BEN-07 Benefits & Gratuity", "COC-08 Code of Conduct",
    ]
    y = pills(pdf, corpus, L, y, CW, size=7.2, gap=1.8, h=5.4, fill=WHITE, border=LINE, color=INK) + 4.0
    style(pdf, "ital", 7.2, MUTED)
    text_at(pdf, "These nine documents are chunked into 1,828 vectors under chunking_version semantic-markdown-v3, "
                 "and the codes are exactly what the citation footer prints - the same codes the golden set asserts against.",
            L, y, CW, size=7.2, lh=3.3, font="ital")


# =============================================================== page 6 =====


def page_six(pdf: Doc) -> None:
    pdf.add_page()
    y = section(pdf, "6", "The 90-second walkthrough",
                "A spoken script you can deliver without notes - roughly 230 words at 150 wpm")

    blocks = [
        ("15 sec  \u00b7  Hook", None,
         "Sentinel is a retrieval copilot for enterprise policy questions. The part worth looking at is not the "
         "chat window - it is that the system decides whether it is allowed to answer at all."),
        ("40 sec  \u00b7  Architecture and decision flow", None,
         "It is a LangGraph state machine over a typed state. A deterministic regex router sends company questions "
         "to the private knowledge base, live questions to web search, and greetings straight to a direct answer. "
         "Retrieval is Pinecone MMR plus a query-expanded similarity pass, deduped and capped at ten chunks. Then "
         "an evidence grader - lexical first, LLM only when the evidence is ambiguous - labels it good or weak, "
         "and only good evidence is allowed to reach a generator. Weak web evidence earns exactly one query "
         "rewrite and one retry; after that the system returns insufficient evidence with an explicit reason "
         "instead of guessing."),
        ("25 sec  \u00b7  What I would defend", None,
         "Three things. Grading is a gate, not a score - it costs one cheap call and prevents the confident wrong "
         "answer. Web search is blocked for internal-only questions, so the system says \u201cnot in the KB\u201d "
         "rather than inventing an external answer to an internal question. And citations are deterministic: "
         "document type, document code, section path, assembled server-side, never written by the model."),
        ("20 sec  \u00b7  Measured impact", None,
         "Measured two ways. RAGAS: faithfulness 1.0 in both configurations, answer relevancy from 0.77 to 0.88. "
         "ranx: Recall@4 from 0.64 to 0.81 with reranking, and full coverage at cutoff four on all ten golden "
         "questions. Retrieval, not generation, was the bottleneck - and the numbers say exactly that."),
        ("5 sec  \u00b7  Close", None,
         "Happy to go deeper on the grading loop or on how I tuned retrieval - which one is more useful?"),
    ]
    for label, _unused, body in blocks:
        rrect(pdf, L, y, CW, 5.4, fill=WASH2, border=None, radius=1.0)
        style(pdf, "bold", 7.2, TEAL_D)
        pdf.set_xy(L + 2.6, y)
        pdf.cell(CW - 4, 5.4, label)
        y += 7.4
        y = text_at(pdf, body, L, y, CW, size=9.4, lh=4.5, color=INK) + 7.5

    y += 1.0
    rrect(pdf, L, y, CW, 32.0, fill=WASH, border=LINE, radius=1.4)
    pdf.set_fill_color(*TEAL)
    pdf.rect(L + 0.2, y + 0.2, 1.2, 31.6, style="F")
    style(pdf, "bold", 8.0, INK)
    pdf.set_xy(L + 5.0, y + 2.2)
    pdf.cell(CW - 8, 4, "Delivery notes")
    text_at(pdf, "\u2022  Land the first sentence slowly - \u201cdecides whether it is allowed to answer\u201d is the "
                 "line that makes an interviewer lean in.\n"
                 "\u2022  Pause after the refusal sentence. It is the strongest differentiator and it gets lost if "
                 "you run it into the evaluation numbers.\n"
                 "\u2022  Say \u201cone rewrite, one retry\u201d every time you mention the loop - bounded retry is "
                 "the detail that separates this from an agent demo.\n"
                 "\u2022  Do not name a library you cannot defend under follow-up. If asked, offer to open the "
                 "graph and walk the edges instead.",
            L + 5.0, y + 6.8, CW - 9.5, size=8.3, lh=3.95, color=SLATE)
    y += 32.0 + 6.0

    rrect(pdf, L, y, CW, 28.0, fill=WHITE, border=LINE, radius=1.4)
    pdf.set_fill_color(*INDIGO)
    pdf.rect(L + 0.2, y + 0.2, 1.2, 27.6, style="F")
    style(pdf, "bold", 8.0, INK)
    pdf.set_xy(L + 5.0, y + 2.2)
    pdf.cell(CW - 8, 4, "If you get interrupted")
    text_at(pdf, "\u201cWhy not just put all nine policies in the prompt?\u201d  Nine documents is 1,828 chunks - the "
                 "context window is not the constraint, precision is, and the grader is what buys it.\n"
                 "\u201cWhat if the grader is wrong?\u201d  Then the failure is recorded: the trace holds the chunks it "
                 "graded, so a bad good grade is reviewable rather than invisible.\n"
                 "\u201cWhy one retry and not three?\u201d  Each retry costs a model call, and a second failure is "
                 "usually a corpus gap, not a phrasing problem.",
            L + 5.0, y + 6.8, CW - 9.5, size=8.0, lh=3.7, color=SLATE)


# =============================================================== page 7-8 ===

QA = [
    ("Medium", "Why LangGraph instead of a simple chain or a free ReAct agent?",
     "The control flow here is fixed and auditable - ten known nodes and four terminal outcomes - so a graph beats "
     "both extremes. A chain cannot express \u201cgrade, then branch back\u201d, and a free ReAct agent makes the "
     "retry budget and the refusal path non-deterministic, which is unacceptable for policy answers. LangGraph "
     "gives me a typed AgentState, conditional edges that read as policy rather than prose, per-node tracing for "
     "the dashboard, and nodes I can unit-test in isolation. The retry is an edge back to the failing route, so "
     "the loop is bounded by the graph, not by a prompt instruction the model can ignore."),
    ("Medium", "Why is private knowledge first, and how do you stop the web answering an internal question?",
     "Because the private corpus is authoritative for anything the company wrote: leave rules, notice periods, "
     "payroll bands. Company vocabulary routes internal by default. When the KB grader returns weak, "
     "_external_search_allowed() decides whether escalation is legitimate; internal-only questions are refused "
     "with insufficient_evidence instead of being answered from the internet. The asymmetry is deliberate - a "
     "wrong internal answer is a compliance incident, \u201cnot in the KB\u201d is a useful and honest answer, and "
     "a plausible external answer to an internal question is the worst of the three."),
    ("Hard", "How does evidence grading work, and why a hybrid lexical plus LLM grader?",
     "The grader answers one question: does this evidence contain the fact needed to answer? The lexical fast path "
     "handles the common case - the answer is a number, a date or a named role - by checking for answer-bearing "
     "tokens in the retrieved chunks, at near-zero cost and latency. Only ambiguous evidence reaches a "
     "structured-output LLM grader that must return good or weak. Hybrid because pure lexical grading fails on "
     "paraphrase, and pure LLM grading doubles model calls per query and adds a second place for the model to be "
     "wrong - this time about its own retrieval."),
    ("Hard", "Your semantic chunking without reranking regressed Recall@4 from 0.6400 to 0.5636. Isn't that a "
             "failed experiment?",
     "It is the most honest number in the project, and I would rather show it than hide it. Chunking changes what "
     "is retrievable, not what is ranked: heading-prefixed chunks are longer and overlap more, so a dense top-4 "
     "can tilt toward near-duplicates. Reranking fixes exactly that by rescoring the candidate set against the "
     "query, and the after_rerank configuration leads all five metrics - Recall@4 0.8136, MRR 0.8750, nDCG@10 "
     "0.7678. The claim I make is \u201cbetter chunks plus reranking\u201d, and it is why reranking is part of the "
     "after configuration rather than an optional extra."),
    ("Medium", "How do you guarantee the graph terminates?",
     "Three layers. MAX_RETRIES = 1 and retry_count increments once, so the rewrite path fires at most once per "
     "request. Rewrite returns to the route that failed, tracked in failed_route, so it cannot ping-pong between "
     "KB and web. And every branch ends in a terminal node - generate_from_kb, generate_from_web, direct_answer or "
     "answer_insufficient - with no edge back to the router. The graph is acyclic apart from that single graded "
     "retry edge, which is the first property I would test if someone modified the routing."),
    ("Medium", "How is source attribution handled, and why not let the model cite its sources?",
     "The model never emits citations. It generates the answer body; the engine resolves the winning chunk to a "
     "canonical document through DOCUMENT_TYPES and DOCUMENT_CODES and appends the footer server-side - for "
     "example \u201cSources: Leave & Attendance Policy - 11. Frequently Asked Questions\u201d. Web answers get "
     "title plus hostname. Letting the model cite invites fabricated section names and invented documents, and it "
     "makes provenance untestable: the golden dataset asserts doc_code and section, which only works when citation "
     "is deterministic code rather than generated text."),
    ("Hard", "Faithfulness is 1.0 in both configurations. Doesn't that mean your evaluation cannot see your "
             "improvement?",
     "It means faithfulness was never the weak metric, and saying so is more useful than manufacturing a delta. "
     "Baseline generation was already grounded because the prompts force quoting, so there was no headroom. The "
     "movement is in answer relevancy, +0.1095, and in retrieval, Recall@4 +0.1736 - which is exactly where the "
     "defect was: chunking. Context precision dropped 0.05 as broader context bought recall, and I report that "
     "too. I would also flag the sample size: RAGAS faithfulness on a handful of rows has little resolution, so "
     "1.0000 means \u201cno failures observed\u201d, not \u201cprovably perfect\u201d."),
    ("Hard", "Telemetry is per-process JSON and the upload registry is a lock-guarded file. What breaks first at "
             "scale?",
     "The honest list, in order. Telemetry is per-process, so horizontal replicas each hold a slice of the truth - "
     "the dashboard needs a real sink, OpenTelemetry or Prometheus, before scaling out. The upload registry is a "
     "JSON file behind a lock: correct for an admin endpoint, wrong for concurrent writers. The embedding model "
     "runs in-process on CPU, so throughput is capped by one model instance. And every query costs two to four "
     "model calls with retries, so the first ceiling I would actually hit is the Groq daily token quota, not CPU."),
    ("Medium", "How did you measure improvement, and why trust these numbers?",
     "Two independent harnesses over the same corpus, because retrieval and generation fail differently. ranx for "
     "retrieval on a fixed q01-q10 golden set - Recall@4, Recall@10, MRR and nDCG at two cutoffs, with baseline, "
     "no-rerank and rerank configurations. RAGAS for generation on five graded rows - faithfulness, answer "
     "relevancy, context precision and context recall. Both artifacts are stored in the repository, so the numbers "
     "in the README can be reproduced rather than taken on trust; and the per-question coverage table shows "
     "exactly which questions moved, not just an average."),
    ("Hard", "What would you change before this handled real employee data?",
     "Identity first: OIDC/SSO, per-user rate limits, and namespaces per department so a payroll answer cannot leak "
     "across entities. Then governance - an audit log of question, evidence and cited document, retention rules, "
     "and PII redaction on ingestion. Operationally, a metrics sink to replace per-process JSON, and a CI gate "
     "that reruns RAGAS and ranx against thresholds so a chunking or prompt change cannot quietly regress "
     "faithfulness. I would also move ingestion behind an approval workflow instead of a shared admin key, "
     "because the corpus is the part that decides what the system is allowed to say."),
]


def qa_pages(pdf: Doc) -> None:
    pdf.add_page()
    y = section(pdf, "7", "Interview questions and model answers",
                "Ten questions a senior interviewer would ask about this exact system, with the answer I would give")

    for index, (difficulty, question, answer) in enumerate(QA):
        if index == 5:
            pdf.add_page()
            y = section(pdf, "7", "Interview questions and model answers (continued)",
                        "Retrieval trade-offs, failure modes and what changes before production")

        style(pdf, "bold", 9.6, NAVY)
        q_lines = wrap_lines(pdf, question, CW - 24.0, 9.6, "bold")
        chip_w = 14.0
        chip_x = PAGE_W - R - chip_w
        pdf.set_xy(L, y)
        for i, line in enumerate(q_lines):
            pdf.set_xy(L, y + i * 4.9)
            style(pdf, "bold", 9.6, NAVY)
            pdf.cell(CW - 22.0, 4.9, f"{index + 1}.  {line}" if i == 0 else f"      {line}")
        color, fill_ = (RED, (253, 236, 234)) if difficulty == "Hard" else (INDIGO, (237, 237, 253))
        rrect(pdf, chip_x, y + 0.3, chip_w, 4.4, fill=fill_, radius=2.2)
        style(pdf, "bold", 6.1, color)
        pdf.set_xy(chip_x, y + 0.3)
        pdf.cell(chip_w, 4.4, difficulty.upper(), align="C")

        y += len(q_lines) * 4.9 + 2.0
        y = text_at(pdf, answer, L + 5.0, y, CW - 5.0, size=9.2, lh=4.5, color=SLATE)
        y += 12.0
        if index < len(QA) - 1:
            rule(pdf, y - 6.0, L, PAGE_W - R, color=(233, 237, 242), width=0.25)


# =============================================================== main ======


def build() -> Path:
    pdf = Doc()
    page_one(pdf)
    page_two(pdf)
    page_three(pdf)
    page_four(pdf)
    page_five(pdf)
    page_six(pdf)
    qa_pages(pdf)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT_PATH))
    pages = len(pdf.pages)
    print(f"wrote {OUT_PATH.relative_to(ROOT)} - {pages} pages")
    if pages != TOTAL_PAGES:
        raise SystemExit(f"expected {TOTAL_PAGES} pages, got {pages}")
    return OUT_PATH


if __name__ == "__main__":
    build()
