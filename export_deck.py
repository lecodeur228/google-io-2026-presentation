#!/usr/bin/env python3
"""Génère presentation.pptx et presentation.pdf à partir de index.html."""
from __future__ import annotations

import html as html_lib
import re
import sys
from pathlib import Path

from fpdf import FPDF
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
HTML_PATH = ROOT / "index.html"
OUT_PPTX = ROOT / "presentation.pptx"
OUT_PDF = ROOT / "presentation.pdf"

BG = RGBColor(0x0B, 0x0E, 0x13)
WHITE = RGBColor(0xE8, 0xEA, 0xED)
MUTED = RGBColor(0x98, 0xA2, 0xB3)
YELLOW = RGBColor(0xFB, 0xBC, 0x05)
BLUE = RGBColor(0x42, 0x85, 0xF4)


def clean_text(s: str) -> str:
    s = html_lib.unescape(s)
    s = s.replace("\xa0", " ").replace("&nbsp;", " ")
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def extract_slides(html: str) -> list[dict]:
    slides = []
    for m in re.finditer(
        r'<section class="deck-slide[^"]*"[^>]*data-label="([^"]*)">(.*?)</section>',
        html,
        re.S,
    ):
        label, body = m.group(1), m.group(2)
        # Drop chrome that is not content
        body = re.sub(r'<div class="slide-num">.*?</div>', "", body, flags=re.S)
        body = re.sub(r'<div class="slide-blob"></div>', "", body)
        body = re.sub(r'<div class="slide-topbar.*?</div>\s*</div>', "", body, flags=re.S)

        title = ""
        for sel in (
            r'<h1[^>]*>(.*?)</h1>',
            r'class="[^"]*title-hero-h1[^"]*"[^>]*>(.*?)</h1>',
            r'class="qa-title"[^>]*>(.*?)</div>',
        ):
            tm = re.search(sel, body, re.S)
            if tm:
                title = clean_text(tm.group(1))
                break
        if not title:
            title = label

        lines: list[str] = []
        # Prefer structured bits
        for pattern in (
            r'<p class="lead[^"]*"[^>]*>(.*?)</p>',
            r'<h3[^>]*>(.*?)</h3>',
            r'<p class="card-text[^"]*"[^>]*>(.*?)</p>',
            r'<p class="use-text[^"]*"[^>]*>(.*?)</p>',
            r'<p class="callout[^"]*"[^>]*>(.*?)</p>',
            r'<span class="bullet[^"]*"[^>]*>.*?<span[^>]*>(.*?)</span>',
            r'<div class="bullet[^"]*"[^>]*>.*?<span[^>]*>(.*?)</span>',
            r'<p class="[^"]*"[^>]*>(.*?)</p>',
        ):
            for hit in re.finditer(pattern, body, re.S):
                t = clean_text(hit.group(1))
                if not t or t in lines or t == title:
                    continue
                if t in ("GDG Lomé", "Scanner pour ouvrir", "Processeur", "Carte graphique"):
                    continue
                if len(t) < 3:
                    continue
                lines.append(t)

        # Deduplicate while keeping order
        seen = set()
        uniq = []
        for t in lines:
            key = t.lower()
            if key in seen:
                continue
            seen.add(key)
            uniq.append(t)

        slides.append({"label": label, "title": title, "lines": uniq[:12]})
    return slides


def set_run(run, size=18, bold=False, color=WHITE):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Arial"


def add_bg(slide, prs):
    fill = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0),
        Inches(0),
        prs.slide_width,
        prs.slide_height,
    )
    fill.fill.solid()
    fill.fill.fore_color.rgb = BG
    fill.line.fill.background()
    # send to back
    spTree = slide.shapes._spTree
    sp = fill._element
    spTree.remove(sp)
    spTree.insert(2, sp)


def build_pptx(slides: list[dict]) -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    for i, s in enumerate(slides, 1):
        slide = prs.slides.add_slide(blank)
        add_bg(slide, prs)

        # Section chip
        box = slide.shapes.add_textbox(Inches(0.7), Inches(0.35), Inches(11.5), Inches(0.4))
        tf = box.text_frame
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = f"{s['label'].upper()}  ·  {i}/{len(slides)}"
        set_run(run, 12, True, YELLOW)

        # Title
        box = slide.shapes.add_textbox(Inches(0.7), Inches(0.85), Inches(11.8), Inches(1.2))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = s["title"]
        set_run(run, 28, True, WHITE)

        # Body
        box = slide.shapes.add_textbox(Inches(0.7), Inches(2.2), Inches(11.8), Inches(4.6))
        tf = box.text_frame
        tf.word_wrap = True
        first = True
        for line in s["lines"]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.space_after = Pt(10)
            run = p.add_run()
            run.text = "•  " + line
            set_run(run, 16, False, MUTED)

        # Footer accent
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.35), Inches(13.333), Inches(0.15)
        )
        bar.fill.solid()
        bar.fill.fore_color.rgb = BLUE
        bar.line.fill.background()

    prs.save(OUT_PPTX)
    print("Wrote", OUT_PPTX)


def find_font() -> str | None:
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for c in candidates:
        if Path(c).exists():
            return c
    return None


def build_pdf(slides: list[dict]) -> None:
    font_path = find_font()
    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    if font_path:
        pdf.add_font("Body", "", font_path)
        pdf.add_font("Body", "B", font_path)
        family = "Body"
    else:
        family = "Helvetica"
        print("WARN: no Unicode font, accents may break", file=sys.stderr)

    w, h = 297, 210
    for i, s in enumerate(slides, 1):
        pdf.add_page()
        # background
        pdf.set_fill_color(11, 14, 19)
        pdf.rect(0, 0, w, h, "F")

        pdf.set_text_color(251, 188, 5)
        pdf.set_font(family, "B", 11)
        pdf.set_xy(14, 12)
        pdf.cell(0, 8, f"{s['label'].upper()}  ·  {i}/{len(slides)}")

        pdf.set_text_color(232, 234, 237)
        pdf.set_font(family, "B", 22)
        pdf.set_xy(14, 28)
        pdf.multi_cell(w - 28, 10, s["title"])

        y = pdf.get_y() + 6
        pdf.set_text_color(152, 162, 179)
        pdf.set_font(family, "", 13)
        for line in s["lines"]:
            if y > h - 20:
                break
            pdf.set_xy(14, y)
            pdf.multi_cell(w - 28, 7, f"•  {line}")
            y = pdf.get_y() + 3

        pdf.set_fill_color(66, 133, 244)
        pdf.rect(0, h - 4, w, 4, "F")

    pdf.output(OUT_PDF)
    print("Wrote", OUT_PDF)


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    slides = extract_slides(html)
    if len(slides) < 10:
        raise SystemExit(f"Too few slides extracted: {len(slides)}")
    print(f"Extracted {len(slides)} slides")
    build_pptx(slides)
    build_pdf(slides)


if __name__ == "__main__":
    main()
