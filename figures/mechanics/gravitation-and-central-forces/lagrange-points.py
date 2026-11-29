"""Effective potential contours and Lagrange points. Used by content/mechanics/gravitation-and-central-forces/lagrange-points.md.

Run: python figures/mechanics/gravitation-and-central-forces/lagrange-points.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

mu = 0.1
x, y = np.meshgrid(np.linspace(-1.6, 1.6, 500), np.linspace(-1.4, 1.4, 440))
r1 = np.hypot(x + mu, y)
r2 = np.hypot(x - 1 + mu, y)
Phi = -(1 - mu) / r1 - mu / r2 - 0.5 * (x**2 + y**2)
fig, ax = plt.subplots(figsize=(5.5, 4.8))
from scipy.optimize import brentq  # noqa: E402
f = lambda X: X - (1 - mu) * (X + mu) / abs(X + mu) ** 3 - mu * (X - 1 + mu) / abs(X - 1 + mu) ** 3  # noqa: E731
L1 = brentq(f, -mu + 0.05, 1 - mu - 0.05)
L2 = brentq(f, 1 - mu + 0.05, 2)
L3 = brentq(f, -2, -mu - 0.05)
pts = {"$L_1$": (L1, 0), "$L_2$": (L2, 0), "$L_3$": (L3, 0),
       "$L_4$": (0.5 - mu, np.sqrt(3) / 2), "$L_5$": (0.5 - mu, -np.sqrt(3) / 2)}
vals = sorted(-(1 - mu) / np.hypot(px + mu, py) - mu / np.hypot(px - 1 + mu, py) - 0.5 * (px**2 + py**2)
              for px, py in pts.values())
levels = sorted(set([vals[0] - 0.3, vals[0] - 0.12] + vals + [vals[-1] - 0.02]))
ax.contour(x, y, Phi, levels=levels, colors=INK, linewidths=0.8, linestyles="solid")
for lab, (px, py) in pts.items():
    ax.plot(px, py, "x", color=RED, ms=8, mew=2)
    ax.text(px + 0.05, py + 0.08, lab, color=RED, fontsize=13)
ax.plot(-mu, 0, "o", color=OCHRE, ms=12)
ax.plot(1 - mu, 0, "o", color=BLUE, ms=7)
ax.set_xlim(-1.6, 1.6)
ax.set_ylim(-1.4, 1.4)
bare(ax)
save(fig)
