"""Velocity field of a wheel rolling without slipping. Used by content/mechanics/rigid-body/rigid-body-kinematics.md.

Run: python figures/mechanics/rigid-body/rolling-velocity-field.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 3.6))
R, v = 1.0, 0.6
ax.plot([-1.8, 1.8], [-R, -R], color=INK)
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(R * np.cos(th), R * np.sin(th), color=INK)
for a in np.radians([90, 45, 0, 135, 180, 225, 315]):
    P = np.array([R * np.cos(a), R * np.sin(a)]) * 0.999
    vel = np.array([v, 0]) + (v / R) * np.array([P[1], -P[0]])
    arrow(ax, P, vel, RED, lw=1.5)
arrow(ax, (0, 0), (v, 0), RED, lw=1.5)
ax.plot(0, 0, "o", color=INK)
ax.plot(0, -R, "o", color=BLUE)
ax.text(0.1, -R - 0.25, "contact point: $v = 0$", color=BLUE)
ax.text(0.05, R + 0.15, "$2v$", color=RED)
ax.text(0.1, 0.12, "$v$", color=RED)
ax.set_xlim(-1.8, 2.2)
ax.set_ylim(-1.4, 1.5)
bare(ax)
save(fig)
