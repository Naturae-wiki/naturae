"""Polar unit vectors at two points. Used by content/mechanics/kinematics/kinematics-in-polar-coordinates.md.

Run: python figures/mechanics/kinematics/polar-unit-vectors.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 4))
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
th = np.linspace(0.1, 1.5, 100)
r = 2 + 0.6 * th
ax.plot(r * np.cos(th), r * np.sin(th), color=INK, lw=1, ls="--")
for t0 in (0.35, 1.15):
    r0 = 2 + 0.6 * t0
    P = r0 * np.array([np.cos(t0), np.sin(t0)])
    er, et = np.array([np.cos(t0), np.sin(t0)]), np.array([-np.sin(t0), np.cos(t0)])
    ax.plot([0, P[0]], [0, P[1]], color=INK, lw=0.6)
    arrow(ax, P, 0.7 * er, RED)
    arrow(ax, P, 0.7 * et, BLUE)
    ax.text(*(P + 0.85 * er), r"$\hat r$", color=RED)
    ax.text(*(P + 0.8 * et + [-0.15, 0.05]), r"$\hat\theta$", color=BLUE)
    ax.plot(*P, "o", color=INK)
ax.text(0.45, 0.05, r"$\theta$")
ax.set_xlim(-0.5, 3.6)
ax.set_ylim(-0.3, 3.6)
bare(ax)
save(fig)
