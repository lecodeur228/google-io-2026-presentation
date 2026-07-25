#!/usr/bin/env python3
"""
Capture chaque diapo HTML (avec images) via Chrome, puis génère
presentation.pptx et presentation.pdf identiques à la version locale.
"""
from __future__ import annotations

import http.server
import socketserver
import subprocess
import threading
import time
from pathlib import Path

from fpdf import FPDF
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Emu, Inches

ROOT = Path(__file__).resolve().parent
OUT_PPTX = ROOT / "presentation.pptx"
OUT_PDF = ROOT / "presentation.pdf"
SLIDE_DIR = ROOT / "exports" / "slides"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
W, H = 1280, 720
PORT = 8765


def count_slides() -> int:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    return html.count('<section class="deck-slide')


def start_server() -> tuple[socketserver.TCPServer, threading.Thread]:
    handler = http.server.SimpleHTTPRequestHandler

    class Quiet(handler):
        def log_message(self, format, *args):  # noqa: A003
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", PORT), Quiet)
    httpd.allow_reuse_address = True
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, t


def capture_slides(n: int) -> list[Path]:
    if not CHROME.exists():
        raise SystemExit(f"Chrome introuvable: {CHROME}")

    SLIDE_DIR.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []

    for i in range(1, n + 1):
        out = SLIDE_DIR / f"slide-{i:02d}.png"
        url = f"http://127.0.0.1:{PORT}/index.html?export=1#{i}"
        # Chrome écrit toujours "screenshot.png" dans cwd si --screenshot sans chemin absolu
        # → on passe un chemin absolu.
        cmd = [
            str(CHROME),
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--window-size={W},{H}",
            f"--screenshot={out}",
            "--virtual-time-budget=12000",
            "--run-all-compositor-stages-before-draw",
            url,
        ]
        print(f"Capture {i}/{n} …")
        subprocess.run(
            cmd,
            cwd=str(ROOT),
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if not out.exists() or out.stat().st_size < 5000:
            # Retry once with longer budget
            time.sleep(0.5)
            subprocess.run(
                cmd[:-2]
                + ["--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw", url],
                cwd=str(ROOT),
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        if not out.exists():
            raise SystemExit(f"Échec capture diapo {i}: {out}")
        print(f"  → {out.name} ({out.stat().st_size // 1024} KB)")
        paths.append(out)
        time.sleep(0.15)
    return paths


def build_pptx(paths: list[Path]) -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    bg = RGBColor(0x0A, 0x0C, 0x10)

    for path in paths:
        slide = prs.slides.add_slide(blank)
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg
        shape.line.fill.background()
        spTree = slide.shapes._spTree
        sp = shape._element
        spTree.remove(sp)
        spTree.insert(2, sp)

        # Image pleine diapo (16:9)
        slide.shapes.add_picture(
            str(path),
            Emu(0),
            Emu(0),
            width=prs.slide_width,
            height=prs.slide_height,
        )

    prs.save(OUT_PPTX)
    print("Wrote", OUT_PPTX, f"({OUT_PPTX.stat().st_size // 1024} KB)")


def build_pdf(paths: list[Path]) -> None:
    # Landscape 16:9-ish: use custom page size matching screenshot pixels at 72dpi-ish
    # A4 landscape is fine but we use exact 1280x720 points ratio via mm
    pdf = FPDF(unit="pt", format=(W, H))
    pdf.set_auto_page_break(auto=False)
    for path in paths:
        pdf.add_page()
        pdf.set_fill_color(10, 12, 16)
        pdf.rect(0, 0, W, H, "F")
        pdf.image(str(path), x=0, y=0, w=W, h=H)
    pdf.output(OUT_PDF)
    print("Wrote", OUT_PDF, f"({OUT_PDF.stat().st_size // 1024} KB)")


def main() -> None:
    n = count_slides()
    print(f"{n} diapos détectées")
    httpd, _ = start_server()
    time.sleep(0.4)
    try:
        paths = capture_slides(n)
    finally:
        httpd.shutdown()
    build_pptx(paths)
    build_pdf(paths)
    print("OK — PDF et PowerPoint = captures de la version locale (avec images).")


if __name__ == "__main__":
    main()
