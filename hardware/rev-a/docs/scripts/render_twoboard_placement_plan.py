#!/usr/bin/env python3
"""Measured target-placement planning diagrams for the Asculto two-board puck concept."""
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Wedge

DOCS = Path(__file__).resolve().parents[1]
OUT = DOCS / 'renders' / 'asculto-twoboard-placement-plan.png'
STACK_OUT = DOCS / 'renders' / 'asculto-twoboard-stack-plan.png'


def rotated_rect(ax, center, wh, angle_deg, **kwargs):
    x, y = center
    w, h = wh
    r = Rectangle((x - w / 2, y - h / 2), w, h, angle=angle_deg, rotation_point='center', **kwargs)
    ax.add_patch(r)
    return r


def setup_panel(ax, radius, title, subtitle):
    ax.set_facecolor('#fbfaf7')
    ax.add_patch(Circle((0, 0), radius, facecolor='#e8f1ec', edgecolor='#263b35', linewidth=1.7, zorder=1))
    for g in range(-20, 21, 10):
        ax.plot([g, g], [-radius, radius], color='#7d918b', linewidth=0.22, alpha=0.35, zorder=1)
        ax.plot([-radius, radius], [g, g], color='#7d918b', linewidth=0.22, alpha=0.35, zorder=1)
    ax.plot([-2, 2], [0, 0], color='#263b35', linewidth=0.55, zorder=2)
    ax.plot([0, 0], [-2, 2], color='#263b35', linewidth=0.55, zorder=2)
    d = radius * 2
    y = radius + 1.5
    ax.annotate('', xy=(radius, y), xytext=(-radius, y), arrowprops=dict(arrowstyle='<->', color='#40524d', linewidth=0.8))
    ax.text(0, y + 0.35, f'{d:.1f} mm diameter', ha='center', va='bottom', fontsize=7.5, weight='bold', color='#40524d')
    ax.set_xlim(-radius - 3.4, radius + 3.4)
    ax.set_ylim(-radius - 3.0, radius + 4.2)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title + '\n' + subtitle, fontsize=10.5, weight='bold', color='#1f2926', pad=8)


fig, axes = plt.subplots(2, 2, figsize=(15.5, 13.6), dpi=145)
fig.patch.set_facecolor('#f7f5f0')
fig.text(0.5, 0.976, 'Asculto two-board target placement plan', ha='center', fontsize=19, weight='bold', color='#1f2926')
fig.text(0.5, 0.947, 'Measured concept-planning envelopes, not fabrication geometry. Grid lines are 10 mm apart; origin is board center. Dashed items are optional, assumed, or unresolved supplier envelopes.', ha='center', fontsize=10.2, color='#4e5a56')

# A: sensor board skin-facing surface.
ax = axes[0][0]
setup_panel(ax, 24, 'Sensor board: skin-facing surface', '48 mm diameter target; contact and acoustic constraints dominate')
ax.add_patch(Circle((0, 0), 3.5, facecolor='#101615', edgecolor='#caa037', linewidth=1.2, zorder=5))
ax.add_patch(Circle((0, 0), 0.45, facecolor='#050707', edgecolor='#050707', zorder=6))
ax.text(0, -5.2, 'central acoustic recess\nØ7.0 mm + Ø0.9 mm port', ha='center', fontsize=7, color='#303b37', weight='bold')
# Compliant perimeter seal.
ax.add_patch(Circle((0, 0), 22.7, fill=False, edgecolor='#202322', linewidth=4.0, alpha=0.85, zorder=3))
ax.text(-15.5, -18.7, 'rubber perimeter seal', fontsize=7, color='#202322', weight='bold', rotation=38)
# Perimeter contact pads, tangential orientation.
for i in range(8):
    a = math.radians(i * 45)
    x, y = 19.4 * math.cos(a), 19.4 * math.sin(a)
    rotated_rect(ax, (x, y), (4.0, 1.25), math.degrees(a) + 90, facecolor='#d3aa3d', edgecolor='#5d4a1f', linewidth=0.45, alpha=0.95, zorder=4)
ax.text(13.3, 15.3, '8 optional contact pads\nR19.4 mm, 4.0 x 1.25 mm', fontsize=6.8, color='#5d4a1f', weight='bold')
# Optional thermal/contact target.
a = math.radians(135)
x, y = 13.5 * math.cos(a), 13.5 * math.sin(a)
ax.add_patch(Circle((x, y), 2.0, fill=False, edgecolor='#9aa3a8', linewidth=1.2, linestyle='--', zorder=4))
ax.text(x - 4.0, y + 2.0, 'optional thermal/contact target', fontsize=6.5, color='#68727a')

# B: sensor board inward side.
ax = axes[0][1]
setup_panel(ax, 24, 'Sensor board: inward-facing electronics', 'Microphone, optional front-end zone, test access, and flex landing')
rotated_rect(ax, (0, 0), (4.0, 3.0), 0, facecolor='#0d7a73', edgecolor='#202624', linewidth=0.6, zorder=5)
ax.text(0, 0, 'MIC1', color='white', ha='center', va='center', fontsize=7, weight='bold', zorder=6)
rotated_rect(ax, (-4.1, 2.5), (1.6, 1.0), 0, facecolor='#2f80c1', edgecolor='#202624', linewidth=0.35, zorder=4)
rotated_rect(ax, (4.1, 2.5), (1.6, 1.0), 0, facecolor='#2f80c1', edgecolor='#202624', linewidth=0.35, zorder=4)
ax.text(-4.1, 4.0, 'local mic decoupling', fontsize=6.5, color='#40524d', ha='center')
# Flex landing at top perimeter, opposite battery side.
rotated_rect(ax, (0, 18.0), (12.0, 4.0), 0, facecolor='#c9872e', edgecolor='#5e3f16', linewidth=0.8, zorder=4)
ax.text(0, 18.0, 'FLEX LANDING\n12 x 4 mm', color='white', ha='center', va='center', fontsize=6.8, weight='bold')
# Optional expansion front-end zone.
rotated_rect(ax, (-8.5, -10.5), (9.0, 9.0), 0, facecolor='#9aa3a8', edgecolor='#5a6267', linewidth=1.0, linestyle='--', alpha=0.55, zorder=3)
ax.text(-8.5, -10.5, 'optional B2\nfront-end zone', color='#394247', ha='center', va='center', fontsize=7, weight='bold')
rotated_rect(ax, (-13.0, 7.5), (2.2, 2.2), 0, facecolor='#9aa3a8', edgecolor='#5a6267', linewidth=0.7, linestyle='--', alpha=0.7, zorder=3)
ax.text(-13.0, 10.0, 'optional TMP117', fontsize=6.5, color='#5a6267', ha='center')
for x in [5.5, 8.0, 10.5]:
    ax.add_patch(Circle((x, -14.5), 0.7, facecolor='#f2c94c', edgecolor='#8a6b13', linewidth=0.4, zorder=4))
ax.text(8.0, -16.5, 'test access', fontsize=6.5, color='#6d5b18', ha='center')

# C: compute/display board user-facing side.
ax = axes[1][0]
setup_panel(ax, 22, 'Compute/display board: user-facing side', '44 mm diameter target; display, indicators, apertures, access')
# Circular display module and active glass assumptions.
ax.add_patch(Circle((0, 1.0), 18.0, facecolor='#111820', edgecolor='#05080b', linewidth=1.2, zorder=4))
ax.add_patch(Circle((0, 1.0), 16.2, facecolor='#203d59', edgecolor='#5d83aa', linewidth=0.7, zorder=5))
ax.text(0, 1.0, 'assumed circular display\nmodule envelope Ø36 mm\nactive glass Ø32.4 mm', color='white', ha='center', va='center', fontsize=7.2, weight='bold')
# Alternative square dev display envelope comparison.
rotated_rect(ax, (0, 1.0), (20, 20), 0, fill=False, edgecolor='#d8e2e6', linewidth=0.9, linestyle='--', zorder=6)
# Status LEDs near top rim.
for x, color, label in [(-5.5, '#3ba35f', 'PWR'), (0, '#3c78b5', 'CHG'), (5.5, '#c84b42', 'REC')]:
    rotated_rect(ax, (x, 20.0), (1.6, 1.0), 0, facecolor=color, edgecolor='#263b35', linewidth=0.3, zorder=7)
ax.text(0, 21.4, 'status LED / light-pipe zone', ha='center', fontsize=6.3, color='#40524d')
# Noise microphone aperture/mesh on right perimeter.
rotated_rect(ax, (19.2, 0), (2.4, 4.2), 0, facecolor='#d3aa3d', edgecolor='#5d4a1f', linewidth=0.5, zorder=7)
for yy in [-1.3, 0, 1.3]:
    ax.add_patch(Circle((20.0, yy), 0.28, facecolor='#111820', edgecolor='none', zorder=8))
ax.text(17.4, -4.0, 'noise-mic aperture\nleading candidate', fontsize=6.5, ha='center', color='#5d4a1f', weight='bold')
# Edge access assumptions.
rotated_rect(ax, (-21.0, -4), (2.8, 7.0), 0, facecolor='#d9dcdd', edgecolor='#5d6265', linewidth=0.6, zorder=7)
ax.text(-18.8, -8.2, 'USB-C edge access', fontsize=6.5, color='#4f585c', ha='center')
rotated_rect(ax, (11.5, 20.0), (9.5, 2.2), 0, facecolor='#d9dcdd', edgecolor='#5d6265', linewidth=0.6, zorder=7)
ax.text(11.5, 17.2, 'microSD/service slot', fontsize=6.5, color='#4f585c', ha='center')
# Projected antenna keepout sector at the bottom module edge. The overlap with the assumed display envelope is intentional and unresolved.
ax.add_patch(Wedge((0, -15.4), 8.5, 200, 340, width=8.5, facecolor='#c43d31', alpha=0.16, edgecolor='#c43d31', linestyle='--', linewidth=1.0, zorder=6))
ax.text(0, -15.4, 'projected\nantenna center', ha='center', va='center', fontsize=5.8, color='#8f2e24', weight='bold', zorder=7)
ax.text(0, -20.8, 'RF keepout projection conflict\nno metal, battery, display metal, or flex copper', ha='center', fontsize=6.3, color='#8f2e24', weight='bold')

# D: compute/display board inward side.
ax = axes[1][1]
setup_panel(ax, 22, 'Compute/display board: inward electronics', 'ESP32, power, storage, battery interface, flex connector, service access')
# Battery contextual zone under board/stack.
rotated_rect(ax, (14.0, 0), (10.0, 20.0), 0, facecolor='#243342', edgecolor='#58708d', linewidth=1.1, linestyle='--', alpha=0.22, zorder=2)
ax.text(14.0, -13.2, 'peripheral pouch battery zone below\n10 x 20 mm planning envelope', color='#314d68', ha='center', va='center', fontsize=6.6, weight='bold')
# ESP32 module, vertically oriented along bottom RF perimeter.
rotated_rect(ax, (0, -4.5), (18.0, 25.5), 0, facecolor='#c9cdcf', edgecolor='#4f585c', linewidth=0.8, zorder=4)
rotated_rect(ax, (0, -15.4), (18.0, 3.4), 0, facecolor='#2f3436', edgecolor='#1b1f20', linewidth=0.5, zorder=5)
ax.text(0, -3.0, 'ESP32-S3\n18 x 25.5 mm', color='#303638', ha='center', va='center', fontsize=7.3, weight='bold')
ax.text(0, -15.4, 'antenna', color='white', ha='center', va='center', fontsize=6.3, weight='bold')
# PDM source resistor near ESP32 edge, exact pin-side location to be resolved in schematic/footprint.
rotated_rect(ax, (7.4, -11.6), (1.6, 1.0), 90, facecolor='#e88735', edgecolor='#202624', linewidth=0.35, zorder=6)
ax.text(9.2, -11.6, 'R40 33R\nwithin 3 mm', fontsize=6.2, color='#8f4f18', va='center')
# Power cluster.
for ref, xy, wh, color in [
    ('U3 charger', (-12.0, 10.5), (4.5, 4.5), '#24485f'),
    ('U4 LDO', (-5.0, 12.2), (3.0, 2.0), '#24485f'),
    ('U5 LDO', (1.8, 12.2), (3.0, 2.0), '#24485f'),
    ('U7 gauge', (8.5, 9.8), (3.0, 2.6), '#24485f'),
]:
    rotated_rect(ax, xy, wh, 0, facecolor=color, edgecolor='#202624', linewidth=0.5, zorder=5)
    ax.text(xy[0], xy[1], ref, color='white', ha='center', va='center', fontsize=6.1, weight='bold', zorder=6)
# Connectors and service access.
rotated_rect(ax, (-19.0, -4), (4.0, 8.0), 0, facecolor='#7252a3', edgecolor='#35235a', linewidth=0.6, zorder=6)
ax.text(-15.8, -4, 'USB-C', color='#35235a', fontsize=6.5, va='center', weight='bold')
rotated_rect(ax, (11.5, 17.5), (10.0, 3.0), 0, facecolor='#7252a3', edgecolor='#35235a', linewidth=0.6, zorder=6)
ax.text(11.5, 14.8, 'microSD', color='#35235a', fontsize=6.5, ha='center', weight='bold')
rotated_rect(ax, (-4.0, 16.5), (10.0, 4.0), 0, facecolor='#c9872e', edgecolor='#5e3f16', linewidth=0.8, zorder=6)
ax.text(-4.0, 16.5, 'FLEX CONNECTOR\n10 x 4 mm', color='white', ha='center', va='center', fontsize=6.2, weight='bold')
rotated_rect(ax, (17.0, 5.0), (3.5, 5.5), 0, facecolor='#7252a3', edgecolor='#35235a', linewidth=0.5, zorder=6)
ax.text(17.0, 1.0, 'battery\ninterface', color='#35235a', fontsize=6.2, ha='center', weight='bold')
# Noise microphone element, board-side coupling to exterior aperture.
rotated_rect(ax, (17.0, -2.5), (4.0, 3.0), 0, facecolor='#0d7a73', edgecolor='#202624', linewidth=0.5, zorder=6)
ax.text(17.0, -2.5, 'MIC2', color='white', ha='center', va='center', fontsize=6.4, weight='bold')
# Service/test pads.
for x in [10.0, 12.3, 14.6]:
    ax.add_patch(Circle((x, -8.8), 0.7, facecolor='#f2c94c', edgecolor='#8a6b13', linewidth=0.4, zorder=5))
ax.text(12.3, -10.6, 'service pads', fontsize=6.3, color='#6d5b18', ha='center')

for panel in axes.flat:
    for text in panel.texts:
        text.set_zorder(20)
plt.subplots_adjust(left=0.025, right=0.975, top=0.91, bottom=0.045, wspace=0.08, hspace=0.12)
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, facecolor=fig.get_facecolor(), bbox_inches='tight')
plt.close(fig)

# Side-view stack planning diagram.
fig, ax = plt.subplots(figsize=(13.5, 7.2), dpi=145)
fig.patch.set_facecolor('#f7f5f0')
ax.set_facecolor('#fbfaf7')
layers = [
    ('skin contact surface + rubber rim', 0.0, 0.5, '#202322', 49, 0.0),
    ('sensor/contact PCB Ø48 mm', 0.7, 1.2, '#17533f', 48, 0.0),
    ('acoustic cavity / compliant spacer zone', 2.1, 1.0, '#d8e4df', 30, 0.0),
    ('thermal insulating spacer', 3.3, 0.3, '#242827', 30, 0.0),
    ('lower metal heat spreader', 3.8, 0.3, '#c9ced1', 30, 0.0),
    ('peripheral pouch battery 9-12 x 20-24 mm', 4.3, 1.2, '#243342', 10, 14.0),
    ('upper metal heat spreader / midframe', 5.7, 0.3, '#d7dbdd', 34, 0.0),
    ('compute/display PCB Ø44 mm target', 6.4, 1.2, '#17533f', 44, 0.0),
    ('display module + glass', 7.9, 1.5, '#203d59', 36, 0.0),
]
for label, z, thick, color, width, xcenter in layers:
    ax.add_patch(Rectangle((xcenter - width/2, z), width, thick, facecolor=color, edgecolor='#202624', linewidth=0.45, alpha=0.92))
    ax.text(xcenter + width/2 + 1.2, z + thick/2, f'{label}\n{thick:.1f} mm nominal', va='center', fontsize=8.2, color='#303b37')
# Flex route at left/top perimeter.
x = [-23, -22, -20, -18, -16]
z = [1.7, 2.8, 4.5, 5.8, 6.9]
ax.plot(x, z, color='#c9872e', linewidth=5, solid_capstyle='round')
ax.text(-25.5, 4.0, 'perimeter flex route\npreferred opposite battery', rotation=90, va='center', fontsize=8, color='#8a5519', weight='bold')
# Central acoustic channel.
ax.add_patch(Rectangle((-3.5, -0.1), 7.0, 2.6, facecolor='#f7f5f0', edgecolor='#c43d31', linewidth=1.1, linestyle='--', zorder=5))
ax.text(0, 1.1, 'central acoustic channel\nmust remain open', ha='center', va='center', fontsize=7.5, color='#8f2e24', weight='bold', zorder=6)
ax.text(0, 9.9, 'Asculto two-board battery/thermal/flex stack planning section', ha='center', fontsize=17, weight='bold', color='#1f2926')
ax.text(0, 9.35, 'Concept massing only. Thicknesses and battery envelope are unresolved; metal is a testable heat-spreading path, not assumed cooling.', ha='center', fontsize=9.5, color='#4e5a56')
ax.set_xlim(-30, 43)
ax.set_ylim(-0.8, 10.2)
ax.axis('off')
plt.tight_layout()
plt.savefig(STACK_OUT, facecolor=fig.get_facecolor(), bbox_inches='tight')
plt.close(fig)
print(OUT)
print(STACK_OUT)
