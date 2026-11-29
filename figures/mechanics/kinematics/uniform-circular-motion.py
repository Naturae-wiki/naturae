"""Velocity and centripetal acceleration on a circle. Used by content/mechanics/kinematics/uniform-circular-motion.md.

Run: python figures/mechanics/kinematics/uniform-circular-motion.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(4.5, 4.5))
th = np.linspace(0, 2 * np.pi, 300)
ax.plot(np.cos(th), np.sin(th), color=INK, lw=1)
ax.plot(0, 0, "+", color=INK)
for t0 in np.radians([20, 140, 250]):
    P = np.array([np.cos(t0), np.sin(t0)])
    arrow(ax, P, 0.55 * np.array([-np.sin(t0), np.cos(t0)]), BLUE)
    arrow(ax, P, -0.45 * P, RED)
    ax.plot(*P, "o", color=INK)
P = np.array([np.cos(np.radians(20)), np.sin(np.radians(20))])
ax.text(*(P + [0.0, 0.55]), r"$\vec v$", color=BLUE)
ax.text(*(0.45 * P + [0, -0.17]), r"$\vec a$", color=RED)
ax.text(-0.25, -0.15, "$r$")
ax.plot([0, -np.cos(np.radians(70))], [0, -np.sin(np.radians(70))], color=INK, lw=0.6)
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.4, 1.6)
bare(ax)
save(fig)
