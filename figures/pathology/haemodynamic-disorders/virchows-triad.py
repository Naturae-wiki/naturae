"""Virchow's triad: the three groups of conditions that favour thrombosis, with examples.
Used by content/pathology/haemodynamic-disorders/thrombosis.md.

Run: python figures/pathology/haemodynamic-disorders/virchows-triad.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, GREEN, bare, save  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch  # noqa: E402

fig, ax = plt.subplots(figsize=(8.4, 5.8))
bare(ax)
ax.set(xlim=(0, 12.0), ylim=(-0.3, 8.0))

CENTRE = (6.0, 4.1)
R = 1.35
LINE = 0.4   # line spacing
PAD = 0.22   # space between text and box

# (centre of box, title, lines, colour); a line starting with "+" continues the bullet above
BOXES = [
    ((6.0, 6.95), "Endothelial injury",
     ["rupture of an atherosclerotic plaque",
      "inflammation or trauma of the wall",
      "catheters, artificial heart valves"], RED),
    ((2.85, 0.95), "Abnormal blood flow",
     ["stasis: immobility, heart failure",
      "stasis: atrial fibrillation, valve pockets",
      "turbulence: bifurcations, aneurysms"], BLUE),
    ((9.15, 0.95), "Hypercoagulability",
     ["inherited: factor V Leiden,",
      "+prothrombin G20210A, lack of",
      "+antithrombin, protein C or S",
      "acquired: cancer, pregnancy, surgery"], GREEN),
]

ax.add_patch(Circle(CENTRE, R, facecolor="#f3ece4", edgecolor=INK, lw=1.6))
ax.text(*CENTRE, "Thrombosis", ha="center", va="center", fontsize=12.5, fontweight="bold")

for (cx, cy), title, lines, colour in BOXES:
    h = 0.8 + LINE * len(lines)
    top = cy + h / 2
    texts = [ax.text(cx, top - 0.35, title, ha="center", va="center", fontsize=11.5,
                     fontweight="bold", color=colour)]
    body = []
    for i, line in enumerate(lines):
        text = "   " + line[1:] if line.startswith("+") else "• " + line
        body.append(ax.text(0, top - 0.85 - LINE * i, text, ha="left", va="center", fontsize=9.5))

    # measure the text, then centre the block of lines and size the box around it
    fig.draw_without_rendering()
    inv = ax.transData.inverted()
    def width(t):
        (x0, _), (x1, _) = inv.transform(t.get_window_extent().get_points())
        return x1 - x0
    w_body = max(width(t) for t in body)
    W = max(w_body, width(texts[0])) + 2 * PAD
    for t in body:
        t.set_x(cx - w_body / 2)
    ax.add_patch(FancyBboxPatch((cx - W / 2, cy - h / 2), W, h,
                                boxstyle="round,pad=0.02,rounding_size=0.18",
                                facecolor="none", edgecolor=colour, lw=1.8))

    # arrow from the box edge facing the centre to the circle
    if cy > CENTRE[1]:
        start = (cx, cy - h / 2)
    else:
        start = (cx + (1.2 if cx < CENTRE[0] else -1.2), cy + h / 2)
    dx, dy = CENTRE[0] - start[0], CENTRE[1] - start[1]
    d = (dx ** 2 + dy ** 2) ** 0.5
    end = (CENTRE[0] - dx / d * (R + 0.08), CENTRE[1] - dy / d * (R + 0.08))
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=colour, lw=1.8, shrinkA=2, shrinkB=0))

save(fig)
