"""Ballistic pendulum in two stages. Used by content/mechanics/newtonian-dynamics/inelastic-collisions.md.

Run: python figures/mechanics/newtonian-dynamics/ballistic-pendulum.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot([-1.6, 1.6], [2, 2], color=INK, lw=3)
L, phi = 1.6, np.radians(30)
ax.plot([0, 0], [2, 2 - L], color=INK, lw=0.8, ls=":")
ax.add_patch(plt.Rectangle((-0.2, 2 - L - 0.3), 0.4, 0.3, fc="none", ec=INK, ls=":"))
P = np.array([L * np.sin(phi), 2 - L * np.cos(phi)])
ax.plot([0, P[0]], [2, P[1]], color=INK, lw=0.8)
ax.add_patch(plt.Rectangle((P[0] - 0.2, P[1] - 0.3), 0.4, 0.3, fc="#e8e2d8", ec=INK))
arrow(ax, (-1.5, 2 - L - 0.15), (0.9, 0), RED)
ax.text(-1.5, 2 - L - 0.05, "$m$, $v$", color=RED)
ax.plot([0.9, 0.9], [2 - L - 0.3, P[1] - 0.3], color=BLUE)
ax.text(0.95, 0.2, "$h$", color=BLUE)
ax.text(-0.25, 0.0, "$M$")
ax.set_xlim(-1.7, 1.5)
ax.set_ylim(-0.1, 2.1)
bare(ax)
save(fig)
