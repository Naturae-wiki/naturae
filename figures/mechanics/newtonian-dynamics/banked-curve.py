"""Forces on a car on a banked curve. Used by content/mechanics/newtonian-dynamics/dynamics-of-circular-motion.md.

Run: python figures/mechanics/newtonian-dynamics/banked-curve.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

th = np.radians(20)
fig, ax = plt.subplots(figsize=(5, 3.6))
ax.plot([-1.5, 1.5], [-1.5 * np.tan(th), 1.5 * np.tan(th)], color=INK)
C = np.array([0, 0.15])
ax.add_patch(plt.Circle(C, 0.15, fc="#e8e2d8", ec=INK))
N = 1.4
arrow(ax, C, (-N * np.sin(th), N * np.cos(th)), BLUE)
arrow(ax, C, (0, -N * np.cos(th)), INK)
arrow(ax, C, (-N * np.sin(th), 0), RED, linestyle="--")
ax.plot([-N * np.sin(th), -N * np.sin(th)], [C[1], C[1] + N * np.cos(th)], ":", color=BLUE, lw=1)
ax.text(-0.75, 1.5, r"$\vec N$", color=BLUE)
ax.text(0.05, -1.1, r"$m\vec g$")
ax.text(-1.25, 0.0, r"$mv^2/r$", color=RED)
ax.text(-1.4, 0.5, "to centre", color=RED, fontsize=9)
ax.text(0.9, 0.12, r"$\theta$")
ax.set_xlim(-1.6, 1.6)
ax.set_ylim(-1.3, 1.8)
bare(ax)
save(fig)
