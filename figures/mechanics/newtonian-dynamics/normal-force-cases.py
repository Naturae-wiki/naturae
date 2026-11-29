"""Normal force on level ground and on an incline. Used by content/mechanics/newtonian-dynamics/normal-force.md.

Run: python figures/mechanics/newtonian-dynamics/normal-force-cases.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 3.2))
a1.plot([-1.2, 1.2], [-0.3, -0.3], color=INK)
a1.add_patch(plt.Rectangle((-0.3, -0.3), 0.6, 0.5, fc="#e8e2d8", ec=INK))
arrow(a1, (0, -0.05), (0, -0.9), INK)
arrow(a1, (0, -0.05), (0, 0.9), BLUE)
a1.text(0.05, -0.9, "$mg$")
a1.text(0.05, 0.8, "$N = mg$", color=BLUE)
th = np.radians(30)
u, n = np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])
a2.plot([-1.3, 1.3], [-1.3 * np.tan(th) - 0.3, 1.3 * np.tan(th) - 0.3], color=INK)
C = np.array([0.0, -0.3]) + 0.25 * n
a2.add_patch(plt.Polygon([C - 0.3 * u - 0.25 * n, C + 0.3 * u - 0.25 * n, C + 0.3 * u + 0.25 * n, C - 0.3 * u + 0.25 * n], fc="#e8e2d8", ec=INK))
arrow(a2, C, (0, -0.9), INK)
arrow(a2, C, 0.9 * np.cos(th) * n, BLUE)
arrow(a2, C, -0.9 * np.cos(th) * n, INK, linestyle=":")
a2.text(*(C + [0.05, -0.9]), "$mg$")
a2.text(*(C + 0.8 * n + [-0.9, 0.05]), r"$N = mg\cos\theta$", color=BLUE)
for ax in (a1, a2):
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.3, 1.1)
    bare(ax)
save(fig)
