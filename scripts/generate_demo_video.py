#!/usr/bin/env python3
"""Generate the narrated Asculto demo walkthrough video.

Requires ffmpeg plus the optional artifact-generation dependency:
  python3 -m pip install --user edge-tts

The video uses current product screenshots and explicit demo/evidence boundaries.
"""
from __future__ import annotations

import asyncio
import os
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "docs" / "walkthrough"
OUT = ROOT / "reports" / "demo-artifacts" / "video"
FINAL = ROOT / "reports" / "demo-artifacts" / "Asculto_Narrated_Platform_Demo.mp4"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H = 1280, 720
DISCLAIMER = "Educational/research prototype · not a medical device/diagnosis · smoke/demo outputs are unvalidated interface demonstrations"

SCENES = [
    {
        "title": "Asculto platform walkthrough",
        "image": "landing_analyze.png",
        "caption": "Inspectable auscultation education and research tooling",
        "narration": "Welcome to the Asculto platform walkthrough. Asculto is an educational and research prototype for inspectable auscultation analysis. It is not a medical device, not a diagnosis, not clinically validated, and not regulatory cleared. This demonstration uses curated manikin recordings and smoke-grade checkpoints, so model outputs are interface demonstrations, not validated evidence.",
    },
    {
        "title": "Sign in and repeat-use history",
        "image": "signin_google.png",
        "caption": "Local email sign-in, plus Google sign-in when OAuth credentials are configured",
        "narration": "To simplify repeat use, Asculto supports local email sign-in and Google sign-in when OAuth credentials are configured. A signed-in user can save analysis metadata without storing audio. This demo account contains only teaching history generated from built-in manikin samples, not patient data.",
    },
    {
        "title": "Analyze a recording",
        "image": "landing_upload.png",
        "caption": "Upload or record audio; choose heads, explanation, figures, temporal sweep, narrative, and history saving",
        "narration": "From Analyze, users can upload one or more WAV files, or record phone or computer microphone audio for exploratory use. They can choose prediction heads, explanation depth, figures, temporal sweep, separation, personalized narrative, placement site, recording time, and whether to save the result to history. Phone microphone capture is quality gated, but it is not validation-grade input.",
    },
    {
        "title": "Report overview and audit actions",
        "image": "report_summary.png",
        "caption": "Summary, export, and print actions with the demo-checkpoint boundary visible",
        "narration": "The report opens with verdict routing, file metadata, export actions, and a clear smoke checkpoint warning. Print and PDF output now render the report instead of the blank page seen in the earlier build. The verdict and summary are interface language, not a diagnosis.",
    },
    {
        "title": "Condition analysis",
        "image": "condition_analysis.png",
        "caption": "Ranked classes, uncertainty whiskers, and plain-language explanations",
        "narration": "Condition analysis ranks class probabilities and exposes fold-model disagreement as whiskers. Clicking a class provides a plain-language explanation and highlights the timeline. These are smoke/demo checkpoint outputs, not clinical or validated evidence, and the typing heads remain educational rather than diagnostic.",
    },
    {
        "title": "Signal Explorer",
        "image": "signal_explorer.png",
        "caption": "Waveform, spectrogram, audio playback, and probability over time on one time axis",
        "narration": "Signal Explorer aligns waveform, log-mel spectrogram, audio playback, and probability over time. The transformer path now uses variable-length inference instead of padding every short window to fifteen seconds, and the trace shows visible oscillation. The variation remains modest because the demo heads are weak and this sample is highly periodic. Release-grade training is still required.",
    },
    {
        "title": "Quantified audio report",
        "image": "quantified_report.png",
        "caption": "Signal quality, spectrum, rhythm, energy, SNR, clipping, and model-certainty descriptors",
        "narration": "The quantified report summarizes recording duration, quality, spectrum, rhythm, energy distribution, signal-to-noise ratio, clipping, and model certainty. These are descriptive signal-analysis measurements. They are not clinical measurements and should not be interpreted as validated vital signs.",
    },
    {
        "title": "Audit summary and personalized narrative",
        "image": "composite_summary_ai.png",
        "caption": "Plain-language audit summary plus offline educational narrative",
        "narration": "The audit summary states what was analyzed and where uncertainty remains. The personalized AI narrative adds educational medical, diet, environment, and next-step prompts. It uses an offline synthesizer by default, with an external language model only as an explicit configuration choice. It remains educational and non-diagnostic.",
    },
    {
        "title": "Reproducible static figures",
        "image": "static_figures_crop.png",
        "caption": "Matplotlib views generated from the same analysis for teaching, review, and reports",
        "narration": "Static figures reproducibly render the same analysis for teaching, review, and documents. They make the output easier to inspect outside the app, but they are views of the same pipeline output, not independent validation evidence.",
    },
    {
        "title": "Sound matrix and learning game",
        "image": "composite_education.png",
        "caption": "Compare reference sounds, hide labels, and practice with scored listening rounds",
        "narration": "The sound matrix lets users compare heart and lung sounds with audio, spectrograms, cues, and label hiding. The learn game turns listening practice into scored rounds with explanations. This education layer is useful before any model output is trusted.",
    },
    {
        "title": "History and longitudinal rhythm metrics",
        "image": "composite_history.png",
        "caption": "Audio-free exam metadata, repeatability trends, exports, and cycle-to-cycle rhythm metrics",
        "narration": "The signed-in history dashboard saves audio-free exam metadata and tracks repeatability over time. It includes same-day agreement, abnormal-probability spread, daily and weekly trends, export, deletion, and cycle-to-cycle rhythm metrics such as beat-interval variability and periodicity. These rhythm metrics describe signal rhythm only. They do not measure recovery or health.",
    },
    {
        "title": "Current readiness and next milestones",
        "image": "landing_analyze.png",
        "caption": "Internal demo ready; release artifacts, hosted inference, hardware bench validation, and governed data come next",
        "narration": "Asculto is ready for internal demonstrations and carefully scoped research conversations, not unmoderated clinical use. The next milestones are release-grade model artifacts, hosted inference, hardware bench validation, governed real-world datasets, and pilot partnerships. Part of Asculto Health, Pioneer Innovations Collective.",
    },
]


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def contain(im, size, crop_tall=False):
    im = im.convert("RGB")
    if crop_tall and im.height > im.width * 1.25:
        im = im.crop((0, 0, im.width, int(im.width * 1.15)))
    return ImageOps.contain(im, size, Image.Resampling.LANCZOS)


def make_composites():
    OUT.mkdir(parents=True, exist_ok=True)
    # Static figures: crop the tall details capture to the first figure rows.
    sf = Image.open(SHOTS / "static_figures.png").convert("RGB")
    sf.crop((0, 0, sf.width, min(sf.height, 1280))).save(SHOTS / "static_figures_crop.png")

    def pair(files, out_name):
        imgs = [contain(Image.open(SHOTS / f), (650, 560), crop_tall=True) for f in files]
        canvas = Image.new("RGB", (1360, 620), (7, 16, 26))
        x = 20
        for im in imgs:
            canvas.paste(im, (x, 25))
            x += im.width + 25
        canvas.save(SHOTS / out_name, quality=94)

    pair(["report_summary.png", "ai_narrative.png"], "composite_summary_ai.png")
    pair(["sound_matrix.png", "learn_game.png"], "composite_education.png")
    pair(["exam_history_overview.png", "exam_history_rhythm.png"], "composite_history.png")


def frame(scene, index):
    bg = Image.new("RGB", (W, H), (7, 16, 26))
    draw = ImageDraw.Draw(bg)
    title_f = font(38, True)
    cap_f = font(21)
    foot_f = font(15)
    small_f = font(16)

    # Title and caption.
    draw.text((48, 28), scene["title"], font=title_f, fill=(238, 247, 252))
    y = 80
    for line in wrap(draw, scene["caption"], cap_f, 1160)[:2]:
        draw.text((50, y), line, font=cap_f, fill=(87, 211, 229))
        y += 28

    # Image panel.
    img_path = SHOTS / scene["image"]
    im = Image.open(img_path).convert("RGB")
    if index in (0, len(SCENES) - 1):
        im = contain(im, (760, 430), crop_tall=True)
    else:
        im = contain(im, (1110, 490), crop_tall=True)
    panel = Image.new("RGB", (im.width + 12, im.height + 12), (24, 51, 70))
    panel.paste(im, (6, 6))
    x = (W - panel.width) // 2
    if index in (0, len(SCENES) - 1):
        x = 450
    bg.paste(panel, (x, 135))

    if index in (0, len(SCENES) - 1):
        # Editorial side panel for opening/closing.
        draw.rounded_rectangle((48, 155, 405, 565), radius=18, fill=(9, 28, 43), outline=(27, 118, 145), width=2)
        brand = "Asculto" if index == 0 else "Next milestones"
        draw.text((75, 190), brand, font=font(46, True), fill=(32, 198, 220))
        body = ("Evidence-first smart auscultation research" if index == 0 else
                "Release-grade artifacts\nHosted inference\nHardware bench validation\nGoverned real-world data\nScoped pilots")
        yy = 265
        for line in body.splitlines():
            draw.text((78, yy), line, font=font(22, index == 0), fill=(235, 244, 249))
            yy += 48
        draw.text((78, 505), "Part of Asculto Health", font=small_f, fill=(126, 157, 178))
        draw.text((78, 528), "Pioneer Innovations Collective", font=small_f, fill=(126, 157, 178))

    # Footer disclaimer.
    draw.rectangle((0, H - 54, W, H), fill=(5, 12, 20))
    footer_lines = wrap(draw, DISCLAIMER, foot_f, 1120)
    draw.text((48, H - 40), footer_lines[0], font=foot_f, fill=(238, 190, 110))
    draw.text((1110, H - 40), f"{index + 1}/{len(SCENES)}", font=foot_f, fill=(112, 136, 154))
    path = OUT / f"frame_{index + 1:02d}.png"
    bg.save(path)
    return path


async def synthesize():
    import edge_tts
    voices = ["en-US-AndrewNeural", "en-US-ChristopherNeural", "en-US-GuyNeural"]
    for i, scene in enumerate(SCENES):
        mp3 = OUT / f"voice_{i + 1:02d}.mp3"
        if mp3.exists() and mp3.stat().st_size > 1000:
            continue
        last_error = None
        for attempt in range(6):
            voice = voices[attempt % len(voices)]
            try:
                await edge_tts.Communicate(scene["narration"], voice=voice, rate="-2%").save(str(mp3))
                if mp3.exists() and mp3.stat().st_size > 1000:
                    last_error = None
                    break
            except Exception as exc:  # transient service/rate-limit failures are common
                last_error = exc
            await asyncio.sleep(1.5 * (attempt + 1))
        if last_error is not None:
            raise last_error
        await asyncio.sleep(0.8)


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def render_video():
    segments = []
    for i in range(len(SCENES)):
        frame_path = OUT / f"frame_{i + 1:02d}.png"
        audio = OUT / f"voice_{i + 1:02d}.mp3"
        seg = OUT / f"segment_{i + 1:02d}.mp4"
        run(["ffmpeg", "-y", "-loop", "1", "-i", str(frame_path), "-i", str(audio),
             "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage", "-c:a", "aac", "-b:a", "128k",
             "-pix_fmt", "yuv420p", "-vf", "scale=1280:720,fps=30", "-shortest", str(seg)])
        segments.append(seg)
    concat = OUT / "concat.txt"
    concat.write_text("".join(f"file '{p}'\n" for p in segments))
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "128k",
         "-movflags", "+faststart", str(FINAL)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    make_composites()
    for i, scene in enumerate(SCENES):
        frame(scene, i)
    print("synthesizing narration")
    asyncio.run(synthesize())
    print("rendering video")
    render_video()
    print(FINAL)


if __name__ == "__main__":
    main()
