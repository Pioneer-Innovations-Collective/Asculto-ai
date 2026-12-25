#!/usr/bin/env python3
"""Automated walkthrough screenshots of the Asculto web app.

Starts the FastAPI server if it is not already reachable, then captures the
surfaces used in walkthroughs and pitch materials into docs/walkthrough/.

Usage:
  python scripts/screenshot_walkthrough.py
  ASCULTO_URL=http://localhost:8010 python scripts/screenshot_walkthrough.py
  ASCULTO_DEMO_EMAIL=demo@asculto.local ASCULTO_DEMO_PASSWORD=demo-password-123 \
    python scripts/screenshot_walkthrough.py
"""
from __future__ import annotations

import os
import subprocess
import shutil
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "walkthrough")
BASE = os.environ.get("ASCULTO_URL", os.environ.get("CARDIASENSE_URL", "http://localhost:8010"))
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
REPORT_PATH = ("/demo/report?sample_id=M_S3_LLSB&task=heart&scheme=10class"
               "&explanation=detailed&figures=all&separate=off")


def _reachable(url: str, timeout: float = 2.0) -> bool:
    try:
        urllib.request.urlopen(url + "/health", timeout=timeout)
        return True
    except Exception:
        return False


def _wait(url: str, timeout: float = 60.0) -> None:
    t0 = time.time()
    while time.time() - t0 < timeout:
        if _reachable(url):
            return
        time.sleep(1.0)
    raise RuntimeError(f"server at {url} not reachable")


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    proc = None
    if not _reachable(BASE):
        print(f"[shots] starting server on {BASE}")
        env = dict(os.environ, ASCULTO_DEVICE=os.environ.get("ASCULTO_DEVICE", os.environ.get("CARDIASENSE_DEVICE", "cpu")))
        python_bin = os.path.join(ROOT, ".venv", "bin", "python")
        if not os.path.exists(python_bin):
            python_bin = sys.executable
        proc = subprocess.Popen(
            [python_bin, "-m", "uvicorn", "webapp.app.main:app", "--host", "0.0.0.0", "--port", "8010"],
            cwd=ROOT, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        _wait(BASE)
    print(f"[shots] capturing from {BASE} -> {OUT}")

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True,
                                    args=["--no-sandbox", "--disable-dev-shm-usage"])
        page = browser.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=1)

        def goto(path, wait_ms=1500):
            page.goto(BASE + path, wait_until="load", timeout=120000)
            page.wait_for_timeout(wait_ms)

        def shot(name, full=False):
            page.screenshot(path=os.path.join(OUT, name), full_page=full)
            print("  ", name)

        def element_shot(selector, name, padding=8):
            loc = page.locator(selector).first
            loc.scroll_into_view_if_needed()
            page.wait_for_timeout(700)
            loc.screenshot(path=os.path.join(OUT, name))
            print("  ", name)

        # Product entry points.
        goto("/")
        shot("landing_analyze.png", full=True)
        element_shot(".demo-library-card", "curated_demo_samples.png")
        element_shot("#analyze-form", "landing_upload.png")
        goto("/login")
        shot("signin_google.png", full=False)

        # Sample report. The app needs a few seconds to draw panels/tracks.
        goto(REPORT_PATH, wait_ms=5000)
        page.locator("#panels .panel").first.wait_for(timeout=20000)
        shot("report_full.png", full=True)
        element_shot("xpath=//div[@id='panels']/ancestor::section[1]", "condition_analysis.png")
        element_shot("section.explorer", "signal_explorer.png")
        element_shot("css=#trk-prob", "probability_timeline.png")
        element_shot("#quant", "quantified_report.png")
        element_shot("xpath=//h2[normalize-space()='Summary']/ancestor::div[contains(@class,'card')][1]",
                     "report_summary.png")
        if page.locator("#ai-narrative").count():
            element_shot("#ai-narrative", "ai_narrative.png")
        if page.locator("details.card").count():
            details = page.locator("details.card").first
            details.evaluate("el => el.open = true")
            page.wait_for_timeout(700)
            details.screenshot(path=os.path.join(OUT, "static_figures.png"))
            print("   static_figures.png")

        # Educational/supporting surfaces.
        goto("/matrix")
        shot("sound_matrix.png", full=True)
        goto("/game")
        shot("learn_game.png", full=True)
        goto("/course")
        shot("course.png", full=True)
        goto("/demo/batch?n=4", wait_ms=4000)
        shot("batch.png", full=True)

        # Seeded account history if local demo credentials are available.
        email = os.environ.get("ASCULTO_DEMO_EMAIL", "demo@asculto.local")
        password = os.environ.get("ASCULTO_DEMO_PASSWORD", "demo-password-123")
        goto("/login")
        page.fill("#email", email)
        page.fill("#password", password)
        page.click("button[type=submit]")
        page.wait_for_timeout(1800)
        if "/exams" in page.url:
            shot("exam_history_overview.png", full=False)
            shot("exam_history.png", full=True)
            page.evaluate("window.scrollTo(0, 850)")
            page.wait_for_timeout(500)
            shot("exam_history_rhythm.png", full=False)
            page.evaluate("window.scrollTo(0, 1900)")
            page.wait_for_timeout(500)
            shot("exam_history_table.png", full=False)
        else:
            print("  [shots] exam history skipped: demo account login unavailable")

        browser.close()

    if proc is not None:
        proc.terminate()
    print("[shots] done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
