"""A load hanging from two ropes. Used by content/mechanics/newtonian-dynamics/tension.md.

Run: python figures/mechanics/newtonian-dynamics/tension-two-ropes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 3))
th = np.radians(30)
L = 1.6
ax.plot([-L * np.cos(th), 0, L * np.cos(th)], [L * np.sin(th), 0, L * np.sin(th)], color=INK, lw=1.2)
ax.plot([-1.7, 1.7], [L * np.sin(th)] * 2, color=INK, lw=3)
arrow(ax, (0, 0), (-0.9 * np.cos(th), 0.9 * np.sin(th)), RED)
arrow(ax, (0, 0), (0.9 * np.cos(th), 0.9 * np.sin(th)), RED)
arrow(ax, (0, 0), (0, -0.9), INK)
ax.plot(0, 0, "o", color=INK, ms=10)
ax.text(-0.95, 0.15, r"$\vec T_1$", color=RED)
ax.text(0.8, 0.15, r"$\vec T_2$", color=RED)
ax.text(0.08, -0.85, r"$m\vec g$")
ax.text(1.0, 0.68, r"$\theta$")
ax.set_xlim(-1.8, 1.8)
ax.set_ylim(-1.0, 1.0)
bare(ax)
save(fig)
