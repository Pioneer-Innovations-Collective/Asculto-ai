#!/usr/bin/env /usr/bin/python3
"""Render a placement-audit diagram for the canonical Asculto Rev A PCB."""
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import pcbnew

DOCS = Path(__file__).resolve().parents[1]
PCB = DOCS.parent / 'kicad' / 'Asculto.kicad_pcb'
OUT = DOCS / 'renders' / 'asculto-placement-orientation-audit.png'

board = pcbnew.LoadBoard(str(PCB))
edge_points = []
for drawing in board.GetDrawings():
    if drawing.GetLayer() != pcbnew.Edge_Cuts:
        continue
    for point in (drawing.GetStart(), drawing.GetEnd()):
        edge_points.append((pcbnew.ToMM(point.x), pcbnew.ToMM(point.y)))
if edge_points:
    bx0 = min(x for x, y in edge_points)
    by0 = min(y for x, y in edge_points)
    bx1 = max(x for x, y in edge_points)
    by1 = max(y for x, y in edge_points)
else:
    edge = board.GetBoardEdgesBoundingBox()
    bx0, by0 = pcbnew.ToMM(edge.GetLeft()), pcbnew.ToMM(edge.GetTop())
    bx1, by1 = pcbnew.ToMM(edge.GetRight()), pcbnew.ToMM(edge.GetBottom())
bw, bh = bx1 - bx0, by1 - by0

items = []
for fp in board.GetFootprints():
    ref = fp.GetReference()
    if ref.startswith('MH'):
        continue
    bb = fp.GetBoundingBox(False, False)
    item = {
        'ref': ref,
        'value': fp.GetValue(),
        'side': 'B' if fp.IsFlipped() else 'F',
        'dnp': fp.IsDNP(),
        'tp': ref.startswith('TP'),
        'rot': fp.GetOrientationDegrees() % 360,
        'x1': pcbnew.ToMM(bb.GetLeft()) - bx0,
        'y1': pcbnew.ToMM(bb.GetTop()) - by0,
        'x2': pcbnew.ToMM(bb.GetRight()) - bx0,
        'y2': pcbnew.ToMM(bb.GetBottom()) - by0,
    }
    items.append(item)

fig, axes = plt.subplots(1, 2, figsize=(15.5, 7.2), dpi=140)
fig.patch.set_facecolor('#f7f5f0')

for ax, side, title in [
    (axes[0], 'F', 'Front: active assembly and connectors'),
    (axes[1], 'B', 'Back: DNP optional sensors plus testpoints'),
]:
    ax.set_facecolor('#fbfaf7')
    ax.add_patch(Rectangle((0, 0), bw, bh, facecolor='#e8f1ec', edgecolor='#263b35', linewidth=1.8))
    for gx in range(10, int(math.ceil(bw)), 10):
        ax.plot([gx, gx], [0, bh], color='#7d918b', linewidth=0.25, alpha=0.35, zorder=1)
    for gy in range(10, int(math.ceil(bh)), 10):
        ax.plot([0, bw], [gy, gy], color='#7d918b', linewidth=0.25, alpha=0.35, zorder=1)
    for it in items:
        if it['side'] != side:
            continue
        ref = it['ref']
        x, y = it['x1'], it['y1']
        w, h = it['x2'] - it['x1'], it['y2'] - it['y1']
        if it['tp']:
            color, alpha, z = '#f2c94c', 0.95, 3
        elif it['dnp']:
            color, alpha, z = '#9aa3a8', 0.48, 2
        elif ref[0] in 'RC':
            vertical = round(it['rot']) % 180 == 90
            color, alpha, z = ('#e88735' if vertical else '#2f80c1'), 0.92, 4
        elif ref[0] == 'D':
            color, alpha, z = '#d65c72', 0.9, 4
        elif ref[0] == 'J' or ref.startswith('JP'):
            color, alpha, z = '#7252a3', 0.88, 4
        elif ref.startswith('MIC'):
            color, alpha, z = '#0d7a73', 0.95, 5
        elif ref[0] == 'U':
            color, alpha, z = '#24485f', 0.92, 5
        else:
            color, alpha, z = '#4d655d', 0.82, 3
        ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor='#202624', linewidth=0.35, alpha=alpha, zorder=z))
    for ref in ['U1', 'U3', 'U8', 'MIC1', 'MIC2', 'J1', 'J2', 'J3', 'J6', 'U4', 'U5', 'U7']:
        matches = [it for it in items if it['ref'] == ref and it['side'] == side]
        if not matches:
            continue
        it = matches[0]
        cx, cy = (it['x1'] + it['x2']) / 2, (it['y1'] + it['y2']) / 2
        ax.text(cx, cy, ref, color='white', fontsize=7, weight='bold', ha='center', va='center', zorder=8)
    # Mark nearest-edge active passives and dense front power cluster.
    if side == 'F':
        for ref in ['R7', 'R20', 'R29', 'C21']:
            it = next((x for x in items if x['ref'] == ref and x['side'] == side), None)
            if it:
                cx, cy = (it['x1'] + it['x2']) / 2, (it['y1'] + it['y2']) / 2
                ax.text(cx + 0.4, cy + 0.5, ref, color='#8f2e24', fontsize=6.5, weight='bold', zorder=8)
        ax.add_patch(Rectangle((34, 14), 12, 18, fill=False, edgecolor='#c43d31', linewidth=1.5, linestyle='--', zorder=7))
        ax.text(35, 15, 'dense power / decoupling cluster', color='#8f2e24', fontsize=7, weight='bold', zorder=8)
    else:
        ax.text(29, 23, 'DNP optional sensor sheet', color='#5a6267', fontsize=8, weight='bold', zorder=8)
    panel_items = [it for it in items if it['side'] == side]
    margin = 1.2
    xmin = min(min(it['x1'] for it in panel_items), 0) - margin
    xmax = max(max(it['x2'] for it in panel_items), bw) + margin
    ymin = min(min(it['y1'] for it in panel_items), 0) - margin
    ymax = max(max(it['y2'] for it in panel_items), bh) + margin
    dim_y = ymin + 0.55
    ax.annotate('', xy=(bw, dim_y), xytext=(0, dim_y), arrowprops=dict(arrowstyle='<->', color='#40524d', linewidth=0.8), zorder=9)
    ax.text(bw / 2, dim_y - 0.15, f'{bw:.1f} mm board width', color='#40524d', fontsize=7, weight='bold', ha='center', va='bottom', zorder=9)
    dim_x = xmin + 0.55
    ax.annotate('', xy=(dim_x, bh), xytext=(dim_x, 0), arrowprops=dict(arrowstyle='<->', color='#40524d', linewidth=0.8), zorder=9)
    ax.text(dim_x - 0.15, bh / 2, f'{bh:.1f} mm board height', color='#40524d', fontsize=7, weight='bold', ha='right', va='center', rotation=90, zorder=9)
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymax, ymin)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=13, weight='bold', color='#1f2926', pad=10)

legend_x = 0.04
fig.text(0.5, 0.965, 'Asculto Rev A placement orientation and production-density audit', ha='center', fontsize=18, weight='bold', color='#1f2926')
fig.text(0.5, 0.928, 'Exact rotations are axis-aligned; pale grid lines are 10 mm apart. Mixed 0/90 degree passive orientation is a rework and inspection concern, not a pick-and-place defect by itself.', ha='center', fontsize=10.5, color='#4e5a56')
legend = [
    ('#2f80c1', 'active horizontal passive'),
    ('#e88735', 'active vertical passive'),
    ('#24485f', 'IC / microphone'),
    ('#7252a3', 'connector'),
    ('#9aa3a8', 'DNP optional sheet'),
    ('#f2c94c', 'testpoint'),
]
x = 0.08
for color, label in legend:
    fig.lines.append(plt.Line2D([x, x + 0.018], [0.035, 0.035], color=color, linewidth=5, transform=fig.transFigure))
    fig.text(x + 0.023, 0.029, label, fontsize=8.5, color='#35413d')
    x += 0.145
plt.subplots_adjust(left=0.025, right=0.975, top=0.86, bottom=0.09, wspace=0.06)
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, facecolor=fig.get_facecolor(), bbox_inches='tight')
print(OUT)
