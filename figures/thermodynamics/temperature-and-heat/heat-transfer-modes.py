"""Conduction, convection and radiation from a hot plate. Used by content/thermodynamics/temperature-and-heat/heat-transfer.md.

Run: python figures/thermodynamics/temperature-and-heat/heat-transfer-modes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.add_patch(plt.Rectangle((-2, -0.3), 4, 0.3, fc=RED, alpha=0.7))
ax.add_patch(plt.Rectangle((-2, -1.0), 4, 0.7, fc="#e8e2d8", ec=INK))
for x in (-1.2, 0, 1.2):
    arrow(ax, (x, -0.35), (0, -0.5), INK, lw=1.2)
ax.text(2.1, -0.75, "conduction")
for x0 in (-1.0, 0.6):
    t = np.linspace(0, 1, 50)
    ax.plot(x0 + 0.25 * np.sin(6 * t), 0.1 + 1.6 * t, color=BLUE)
    arrow(ax, (x0 + 0.25 * np.sin(6), 1.6), (0, 0.15), BLUE, lw=1.2)
ax.text(-1.6, 1.9, "convection", color=BLUE)
for a in np.radians([20, 40, 140, 160]):
    t = np.linspace(0, 1.3, 80)
    d = np.array([np.cos(a), np.sin(a)])
    perp = np.array([-d[1], d[0]])
    pts = np.outer(t, d) + np.outer(0.06 * np.sin(25 * t), perp)
    ax.plot(pts[:, 0] + 1.9 * np.sign(np.cos(a)), pts[:, 1] + 0.05, color=OCHRE, lw=1)
ax.text(2.1, 1.2, "radiation", color=OCHRE)
ax.set_xlim(-3.5, 3.8)
ax.set_ylim(-1.2, 2.2)
bare(ax)
save(fig)
