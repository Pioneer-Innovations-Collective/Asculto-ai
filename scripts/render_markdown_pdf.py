#!/usr/bin/env python3
"""Render Markdown documents to print-ready PDFs with Chromium."""
from __future__ import annotations

import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown


def _chrome() -> str:
    candidates = [
        os.environ.get("CHROME_PATH", ""),
        "/opt/.devin/chrome/chrome/linux-156.0.8078.47/chrome-linux64/chrome",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
        shutil.which("google-chrome") or "",
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    raise RuntimeError("Chromium/Chrome not found; set CHROME_PATH")


CHROME = _chrome()

CSS = """
@page { size: letter; margin: 0.68in; }
body { font-family: Georgia, 'Times New Roman', serif; color: #17202a; font-size: 10.4pt; line-height: 1.42; }
h1, h2, h3, h4 { font-family: Arial, Helvetica, sans-serif; color: #102a43; line-height: 1.2; }
h1 { font-size: 22pt; border-bottom: 2px solid #1f8fff; padding-bottom: 7px; }
h2 { font-size: 15pt; margin-top: 18px; border-bottom: 1px solid #b8c7d9; padding-bottom: 3px; page-break-after: avoid; }
h3 { font-size: 12pt; margin-top: 14px; page-break-after: avoid; }
p, li { orphans: 3; widows: 3; }
table { width: 100%; border-collapse: collapse; margin: 8px 0 14px; font-size: 9.2pt; page-break-inside: auto; }
thead { display: table-header-group; }
th, td { border: 1px solid #aab8c5; padding: 5px 7px; vertical-align: top; }
th { background: #eaf3fb; font-family: Arial, Helvetica, sans-serif; }
blockquote { border-left: 4px solid #d99a2b; background: #fff8ea; margin: 10px 0; padding: 8px 12px; }
code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; background: #eef2f5; padding: 1px 3px; }
hr { border: 0; border-top: 1px solid #b8c7d9; margin: 16px 0; }
"""


def render(src: Path, out: Path) -> None:
    text = src.read_text()
    body = markdown.markdown(text, extensions=["extra", "tables", "toc"])
    title = html.escape(src.stem.replace("_", " "))
    doc = f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as fh:
        fh.write(doc)
        tmp = fh.name
    try:
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                        f"--print-to-pdf={out.resolve()}", Path(tmp).resolve().as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        os.unlink(tmp)
    print(out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: render_markdown_pdf.py INPUT.md OUT.pdf")
    render(Path(sys.argv[1]), Path(sys.argv[2]))
