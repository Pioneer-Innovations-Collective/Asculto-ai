"""Render the duplicate-aware benchmark chart used by landing/index.html."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "landing" / "assets" / "screenshots" / "benchmark.png"

BG = "#121D29"
PANEL = "#192738"
TEXT = "#E8EEF5"
MUTED = "#9CB0C4"
rows = [
    ("Sound routing · 3-class", 0.908, 0.892, None),
    ("Heart normal/abnormal", 0.564, 0.538, None),
    ("Lung normal/abnormal", 0.915, 0.860, None),
    ("Heart typing · 10-class", 0.639, None, 0.373),
    ("Lung typing · 6-class", 0.917, None, 0.395),
]
series = [
    ("MFCC classical baseline", "#4CC2C4"),
    ("CNN", "#60A5FA"),
    ("Transformer", "#F26D7D"),
]

plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(figsize=(12.4, 7.1), dpi=160)
fig.patch.set_facecolor(BG)
ax.set_facecolor(PANEL)

y = np.arange(len(rows))
height = 0.22
offsets = [-height, 0, height]
for idx, ((label, color), offset) in enumerate(zip(series, offsets)):
    vals = [row[idx + 1] for row in rows]
    positions = y + offset
    for pos, val in zip(positions, vals):
        if val is None:
            continue
        ax.barh(pos, val, height=height * 0.82, color=color, alpha=0.96, zorder=3)
        ax.text(val + 0.012, pos, f"{val:.3f}", va="center", fontsize=9, color=TEXT, zorder=4)

ax.axvline(0.5, color="#F0B35E", linewidth=1.2, linestyle="--", alpha=0.85, zorder=2)
ax.text(0.505, 0.985, "binary chance line", color="#F0B35E", fontsize=8.5, va="top", transform=ax.get_xaxis_transform())

ax.set_yticks(y)
ax.set_yticklabels([row[0] for row in rows], fontsize=10.5, color=TEXT)
ax.invert_yaxis()
ax.set_xlim(0, 1.04)
ax.set_xticks(np.arange(0, 1.1, 0.2))
ax.set_xlabel("Balanced accuracy · grouped duplicate-aware 5-fold CV", fontsize=10, color=MUTED, labelpad=10)
ax.xaxis.grid(True, color="#2A3B50", linewidth=0.8)
ax.set_axisbelow(True)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis="x", colors=MUTED, labelsize=9)
ax.tick_params(axis="y", length=0, colors=TEXT)
for label in ax.get_xticklabels():
    label.set_color(MUTED)
for label in ax.get_yticklabels():
    label.set_color(TEXT)

handles = [plt.Rectangle((0, 0), 1, 1, color=color) for _, color in series]
legend = fig.legend(
    handles,
    [name for name, _ in series],
    loc="center left",
    frameon=False,
    ncol=1,
    fontsize=9.5,
    labelcolor=TEXT,
    bbox_to_anchor=(0.875, 0.5),
)
ax.set_title(
    "Duplicate-aware HLS-CMDS benchmark",
    loc="left",
    fontsize=17,
    fontweight="bold",
    color=TEXT,
    pad=16,
)
ax.text(
    0,
    1.015,
    "Classical MFCC baselines currently lead on small, leakage-safe splits; deep tiers are shown honestly, not cherry-picked.",
    transform=ax.transAxes,
    fontsize=9.7,
    color=MUTED,
)
fig.text(
    0.012,
    0.018,
    "Repeated recordings are grouped before splitting. Missing bars: tier not rerun in the duplicate-aware campaign. Heart binary is limited by 12 distinct normal recordings.",
    fontsize=8.5,
    color=MUTED,
)
fig.tight_layout(rect=(0.01, 0.055, 0.855, 0.98))
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, facecolor=fig.get_facecolor(), bbox_inches="tight")
WEBP_OUT = OUT.with_suffix(".webp")
with Image.open(OUT) as img:
    img.convert("RGB").save(WEBP_OUT, "WEBP", quality=84, method=6)
print(OUT)
print(WEBP_OUT)
