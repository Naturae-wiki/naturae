"""Parallel axis theorem geometry. Used by content/mechanics/rigid-body/parallel-axis-theorem.md.

Run: python figures/mechanics/rigid-body/parallel-axis.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 3.4))
t = np.linspace(0, 2 * np.pi, 200)
ax.fill(1.3 * np.cos(t) + 0.2 * np.cos(3 * t), 0.9 * np.sin(t), color="#e8e2d8", ec=INK)
ax.plot(0, 0, "o", color=RED)
ax.text(0.08, 0.1, "CM", color=RED)
P = np.array([0.9, -0.45])
ax.plot(*P, "o", color=BLUE)
ax.plot([0, P[0]], [0, P[1]], color=INK, lw=1, ls="--")
ax.text(0.5, -0.12, "$d$")
ax.text(-1.25, 0.95, r"$I = I_{cm} + Md^2$")
ax.text(P[0] + 0.07, P[1] - 0.15, "axis", color=BLUE)
ax.set_xlim(-1.7, 1.7)
ax.set_ylim(-1.1, 1.2)
bare(ax)
save(fig)
