"""Free-body diagram of a block pulled by a rope on a rough floor. Used by content/mechanics/newtonian-dynamics/free-body-diagrams.md.

Run: python figures/mechanics/newtonian-dynamics/free-body-diagram.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 4))
ax.add_patch(plt.Rectangle((-0.5, -0.35), 1.0, 0.7, fc="#e8e2d8", ec=INK))
th = np.radians(30)
arrow(ax, (0, 0), (0, -1.4), INK)
arrow(ax, (0, 0), (0, 1.1), BLUE)
arrow(ax, (0, 0), (1.5 * np.cos(th), 1.5 * np.sin(th)), RED)
arrow(ax, (0, 0), (-0.8, 0), GREEN)
ax.text(0.08, -1.35, r"$m\vec g$")
ax.text(0.08, 1.0, r"$\vec N$", color=BLUE)
ax.text(1.35, 0.8, r"$\vec T$", color=RED)
ax.text(-1.0, 0.1, r"$\vec f_k$", color=GREEN)
ax.text(0.55, 0.1, r"$\theta$")
ax.set_xlim(-1.3, 1.8)
ax.set_ylim(-1.6, 1.3)
bare(ax)
save(fig)
