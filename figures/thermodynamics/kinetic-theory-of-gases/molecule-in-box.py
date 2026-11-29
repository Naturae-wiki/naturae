"""A molecule bouncing between walls. Used by content/thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md.

Run: python figures/thermodynamics/kinetic-theory-of-gases/molecule-in-box.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 3))
ax.add_patch(plt.Rectangle((0, 0), 4, 2.4, fill=False, ec=INK, lw=2))
pts = np.array([[0.5, 0.4], [4, 1.1], [1.2, 2.4], [0, 2.0]])
ax.plot(pts[:, 0], pts[:, 1], color=BLUE, ls="--", lw=1)
ax.plot(*pts[1], "o", color=BLUE)
arrow(ax, (3.2, 0.95), (0.7, 0.14), RED)
arrow(ax, (4, 1.1), (-0.7, 0.14), RED)
ax.text(2.9, 0.6, "$+v_x$", color=RED)
ax.text(3.05, 1.45, "$-v_x$", color=RED)
ax.text(4.1, 1.0, r"$\Delta p = 2mv_x$")
ax.annotate("", xy=(4, -0.25), xytext=(0, -0.25), arrowprops=dict(arrowstyle="<->", color=INK))
ax.text(1.9, -0.55, "$L$")
ax.set_xlim(-0.3, 5.6)
ax.set_ylim(-0.7, 2.6)
bare(ax)
save(fig)
