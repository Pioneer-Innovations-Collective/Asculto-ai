"""Render the duplicate-aware benchmark chart used by landing/index.html."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "landing" / "assets" / "screenshots" / "benchmark.png"

rows = [
    ("Sound routing · 3-class", 0.908, 0.892, None),
    ("Heart normal/abnormal", 0.564, 0.538, None),
    ("Lung normal/abnormal", 0.915, 0.860, None),
    ("Heart typing · 10-class", 0.639, None, 0.373),
    ("Lung typing · 6-class", 0.917, None, 0.395),
]
series = [
    ("Best classical", "#2C8F91"),
    ("CNN", "#4C72B0"),
    ("Transformer", "#C8102E"),
]

fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=160)
fig.patch.set_facecolor("#F9F8F6")
ax.set_facecolor("#F9F8F6")

y = np.arange(len(rows))
height = 0.22
offsets = [-height, 0, height]
for idx, ((label, color), offset) in enumerate(zip(series, offsets)):
    vals = [row[idx + 1] for row in rows]
    positions = y + offset
    for pos, val in zip(positions, vals):
        if val is None:
            continue
        ax.barh(pos, val, height=height * 0.82, color=color, alpha=0.92)
        ax.text(val + 0.012, pos, f"{val:.3f}", va="center", fontsize=8.5, color="#263240")

ax.set_yticks(y)
ax.set_yticklabels([row[0] for row in rows], fontsize=10)
ax.invert_yaxis()
ax.set_xlim(0, 1.04)
ax.set_xlabel("Balanced accuracy (higher is better)", fontsize=10, color="#263240")
ax.xaxis.grid(True, color="#D8DEE6", linewidth=0.8)
ax.set_axisbelow(True)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis="x", colors="#526274")
ax.tick_params(axis="y", length=0, colors="#263240")

handles = [plt.Rectangle((0, 0), 1, 1, color=color) for _, color in series]
ax.legend(handles, [name for name, _ in series], loc="lower right", frameon=False, ncol=3, fontsize=9)
ax.set_title(
    "Asculto duplicate-aware HLS-CMDS benchmark",
    loc="left",
    fontsize=15,
    fontweight="bold",
    color="#0F1720",
    pad=14,
)
fig.text(
    0.01,
    0.015,
    "Grouped 5-fold CV; repeated recordings cannot cross train/test splits. Missing bars: tier not rerun in the duplicate-aware campaign.",
    fontsize=8.5,
    color="#66788C",
)
fig.tight_layout(rect=(0, 0.045, 1, 1))
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, facecolor=fig.get_facecolor(), bbox_inches="tight")
print(OUT)
