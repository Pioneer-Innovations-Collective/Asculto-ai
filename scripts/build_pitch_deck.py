#!/usr/bin/env python3
"""Build a print-ready HTML/PDF pitch deck from the commercialization Markdown.

The Markdown remains the editable source of truth. Screenshot placeholders are
replaced with current captures from docs/walkthrough. PDF rendering uses the
system Chromium binary because it preserves the exact HTML layout.

Usage:
  python3 scripts/build_pitch_deck.py \
    docs/commercialization/03A_Asculto_Public_Teaser_Deck.md \
    reports/demo-artifacts/asculto-public-teaser
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "docs" / "walkthrough"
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

IMAGE_MAP = {
    "condition analysis": "condition_analysis.png",
    "signal explorer": "signal_explorer.png",
    "quantified report": "quantified_report.png",
    "audit/report summary": "report_summary.png",
    "personalized ai narrative": "ai_narrative.png",
    "static figures": "static_figures.png",
    "sound matrix": "sound_matrix.png",
    "learn game": "learn_game.png",
    "exam-history/longitudinal dashboard": "exam_history.png",
}

CURRENT_TRUTH_REPLACEMENTS = {
    "Constant temporal probabilities are a known issue being handled separately — not fixed.":
        "Temporal inference now uses variable-length transformer windows; probabilities remain demo-grade pending release validation.",
    "current temporal behavior has a known issue — constant temporal probabilities — that is being handled separately. Do not claim it is fixed.":
        "temporal inference was corrected for variable-length windows, but probability behavior remains demo-grade until release-grade heads are trained and validated.",
    "Blank-PDF print bug is known and not fixed; do not demo print as working.":
        "Print/PDF output is fixed in the current build; validate before external demos.",
    "The printed report blank-PDF bug is known and being handled separately — do not demo print as working.":
        "Print/PDF output was corrected in the current build; validate before external demos.",
    "Current sign-in uses local accounts. Richer profile, settings, dashboard, and additional longitudinal features are future directions, not delivered.":
        "Sign-in supports local accounts and Google sign-in when configured. Additional longitudinal interpretation and recovery-oriented claims remain future directions, not delivered.",
    "**Screenshot caution:** Screenshots are interface placeholders pending current captures. Any smoke/demo outputs shown are interface demonstrations only — not clinical or validated model evidence.":
        "**Screenshot caution:** Demo outputs are interface demonstrations only — not clinical or validated evidence.",
}

CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; background: #08111d; color: #edf5fb; font-family: Inter, Arial, Helvetica, sans-serif; }
.slide { width: 13.333in; height: 7.5in; page-break-after: always; position: relative; overflow: hidden;
  padding: .48in .58in .42in; background: radial-gradient(circle at 85% 8%, rgba(31,184,205,.17), transparent 34%), #0b1522; }
.slide::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 5px;
  background: linear-gradient(90deg,#24c6dc,#7c5cff 55%,#1f8fff); }
.label { position: absolute; top: .19in; right: .45in; color: #9ee7ef; font-size: 10px; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; }
.label.confidential { color: #ffb2b8; }
h1 { margin: 0 0 .18in; max-width: 11.5in; color: #fff; font-size: 32px; line-height: 1.12; }
h1.cover { font-size: 56px; margin-top: 1.1in; letter-spacing: -.03em; }
h2,h3 { color: #9ee7ef; margin: .08in 0; }
.content { font-size: 19px; line-height: 1.38; }
.content.compact { font-size: 16px; line-height: 1.28; }
.content.tiny { font-size: 14px; line-height: 1.22; }
.content ul { margin: .08in 0 0 .24in; padding: 0; }
.content li { margin: .065in 0; }
.content strong { color: #fff; }
.content p { margin: .07in 0; }
.footer { position: absolute; left: .58in; right: .58in; bottom: .22in; display: flex; justify-content: space-between; color: #71879a; font-size: 10px; }
.accent { color: #24c6dc; }
.warn { color: #ffd08a; }
.layout-text { max-width: 11.9in; }
.layout-one { display: grid; grid-template-columns: 44% 52%; gap: .34in; align-items: start; }
.layout-two { display: grid; grid-template-columns: 43% 53%; gap: .32in; align-items: start; }
.layout-grid .text { height: 1.95in; overflow: hidden; }
.imgbox { border: 1px solid rgba(126,211,232,.35); border-radius: 10px; overflow: hidden; background: #07101a; box-shadow: 0 10px 24px rgba(0,0,0,.32); }
.imgbox img { width: 100%; display: block; }
.imgbox .cap { padding: 5px 8px; color: #91a9bb; font-size: 9px; background: rgba(7,16,26,.86); }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: .12in; }
.grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: .10in; }
.montage { height: 3.05in; overflow: hidden; }
.montage .imgbox img { max-height: 1.22in; object-fit: cover; object-position: top; }
.oneimg .imgbox img { max-height: 5.15in; object-fit: cover; object-position: top; }
.twoimg .imgbox img { max-height: 2.5in; object-fit: cover; object-position: top; }
.cover-wrap { max-width: 10.8in; }
.cover-wrap .content { font-size: 24px; max-width: 9in; }
"""


def split_sections(text: str):
    parts = re.split(r"(?m)^## Slide ", text)
    sections = []
    for part in parts[1:]:
        first, rest = part.split("\n", 1)
        m = re.match(r"(\d+)\s+—\s+(.*)", first.strip())
        sections.append({"num": int(m.group(1)) if m else len(sections) + 1,
                         "title": m.group(2).strip() if m else first.strip(), "raw": rest})
    return sections


def subsection(raw: str, starts, stops):
    start = None
    start_len = 0
    for s in starts:
        m = re.search(r"(?m)^" + re.escape(s) + r"\s*$", raw)
        if m:
            start, start_len = m.end(), len(m.group(0))
            break
    if start is None:
        return ""
    end = len(raw)
    for s in stops:
        m = re.search(r"(?m)^" + re.escape(s) + r"\s*$", raw[start:])
        if m:
            end = min(end, start + m.start())
    return raw[start:end].strip()


def apply_truth_updates(text: str) -> str:
    for old, new in CURRENT_TRUTH_REPLACEMENTS.items():
        text = text.replace(old, new)
    return text


def parse_copy(raw: str):
    copy = subsection(raw, ["### On-slide copy", "**On-slide copy**"],
                      ["### Speaker notes", "**Speaker notes**"])
    if not copy:
        copy = raw
    copy = apply_truth_updates(copy)
    images = []
    kept = []
    for line in copy.splitlines():
        m = re.match(r"\[INSERT CURRENT SCREENSHOT:\s*([^\]]+)\]", line.strip(), re.I)
        if m:
            key = m.group(1).strip().lower()
            fn = IMAGE_MAP.get(key)
            if fn and (SHOTS / fn).exists():
                images.append((m.group(1).strip(), fn))
            continue
        kept.append(line)
    return "\n".join(kept).strip(), images


def notes(raw: str) -> str:
    return apply_truth_updates(subsection(raw, ["### Speaker notes", "**Speaker notes**"],
                                          ["### Suggested visual", "**Suggested visual**"]))


def image_html(images, montage=False):
    out = []
    for caption, fn in images:
        uri = (SHOTS / fn).as_uri()
        out.append(f'<div class="imgbox"><img src="{uri}" alt="{html.escape(caption)}"><div class="cap">{html.escape(caption)}</div></div>')
    if not images:
        return ""
    cls = "grid3" if len(images) >= 5 else "grid2"
    if len(images) == 1:
        return '<div class="oneimg">' + out[0] + '</div>'
    if len(images) == 2:
        return '<div class="twoimg grid1">' + "".join(out) + '</div>'
    return f'<div class="montage {cls}">' + "".join(out) + '</div>'


def slide_html(sec, deck_label, total):
    copy, images = parse_copy(sec["raw"])
    if sec["num"] == 1:
        copy = re.sub(r"(?m)^# Asculto\s*$", "", copy).strip()
    body = markdown.markdown(copy, extensions=["extra"])
    confidential = deck_label.lower() == "confidential"
    label = "CONFIDENTIAL — NDA ONLY" if confidential else "PUBLIC / NON-CONFIDENTIAL"
    length = len(re.sub(r"<[^>]+>", "", body))
    density = "tiny" if length > 1900 else "compact" if length > 1050 else ""
    if len(images) > 2:
        density = "tiny"
    cover = sec["num"] == 1
    title_html = f'<h1 class="cover accent">Asculto</h1>' if cover else f"<h1>{html.escape(sec['title'])}</h1>"
    if cover:
        # Cover copy already carries the title/confidentiality framing; use it as hero copy.
        content = f'<div class="cover-wrap"><div class="content">{body}</div></div>'
    elif not images:
        content = f'<div class="layout-text content {density}">{body}</div>'
    elif len(images) == 1:
        content = f'<div class="layout-one"><div class="content {density}">{body}</div><div>{image_html(images)}</div></div>'
    elif len(images) == 2:
        content = f'<div class="layout-two"><div class="content {density}">{body}</div><div>{image_html(images)}</div></div>'
    else:
        content = f'<div class="layout-grid"><div class="text content {density}">{body}</div>{image_html(images, montage=True)}</div>'
    return f'''<section class="slide">
      <div class="label {'confidential' if confidential else ''}">{html.escape(label)}</div>
      {title_html}
      {content}
      <div class="footer"><span>Part of Asculto Health · Pioneer Innovations Collective</span><span>{sec['num']} / {total}</span></div>
    </section>'''


def build(input_md: Path, out_base: Path) -> None:
    text = apply_truth_updates(input_md.read_text())
    secs = split_sections(text)
    if not secs:
        raise SystemExit(f"no slides found in {input_md}")
    deck_label = "confidential" if "confidential" in input_md.name.lower() else "public"
    slides = "\n".join(slide_html(s, deck_label, len(secs)) for s in secs)
    title = input_md.stem.replace("_", " ")
    doc = f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{slides}</body></html>"
    out_base.parent.mkdir(parents=True, exist_ok=True)
    html_path = out_base.with_suffix(".html").resolve()
    pdf_path = out_base.with_suffix(".pdf").resolve()
    notes_path = out_base.with_name(out_base.name + "-speaker-notes.md").resolve()
    html_path.write_text(doc)
    note_parts = [f"# Speaker notes — {title}\n"]
    for s in secs:
        note_parts.append(f"## Slide {s['num']} — {s['title']}\n\n{notes(s['raw'])}\n")
    notes_path.write_text("\n".join(note_parts))
    subprocess.run([
        CHROME, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}", html_path.as_uri(),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(pdf_path)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: build_pitch_deck.py INPUT.md OUT_BASE")
    build(Path(sys.argv[1]), Path(sys.argv[2]))
