"""Forces on a block on an inclined plane. Used by content/mechanics/newtonian-dynamics/inclined-plane.md.

Run: python figures/mechanics/newtonian-dynamics/inclined-plane.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

th = np.radians(30)
u, n = np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])
fig, ax = plt.subplots(figsize=(5.5, 3.8))
ax.add_patch(plt.Polygon([[-2, 0], [2, 0], [2, 4 * np.tan(th)]], fc="none", ec=INK))
C = np.array([-2, 0]) + 2.3 * u + 0.3 * n
ax.add_patch(plt.Polygon([C - 0.35 * u - 0.3 * n, C + 0.35 * u - 0.3 * n, C + 0.35 * u + 0.3 * n, C - 0.35 * u + 0.3 * n], fc="#e8e2d8", ec=INK))
arrow(ax, C, (0, -1.2), INK)
arrow(ax, C, -1.2 * np.sin(th) * u, INK, linestyle=":")
arrow(ax, C, -1.2 * np.cos(th) * n, INK, linestyle=":")
arrow(ax, C, 1.2 * np.cos(th) * n, BLUE)
arrow(ax, C, 0.4 * u, GREEN)
ax.text(*(C + [0.05, -1.2]), "$mg$")
ax.text(*(C - 1.2 * np.sin(th) * u + [-0.75, -0.1]), r"$mg\sin\theta$")
ax.text(*(C - 1.2 * np.cos(th) * n + [0.1, -0.1]), r"$mg\cos\theta$")
ax.text(*(C + 1.1 * np.cos(th) * n + [-0.2, 0.1]), r"$N$", color=BLUE)
ax.text(*(C + 0.45 * u + [0, 0.05]), r"$f$", color=GREEN)
ax.text(-1.45, 0.08, r"$\theta$")
ax.set_xlim(-2.1, 2.1)
ax.set_ylim(-0.4, 2.5)
bare(ax)
save(fig)
