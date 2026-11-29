"""Straight inertial path seen from a rotating platform. Used by content/mechanics/kinematics/coriolis-force.md.

Run: python figures/mechanics/kinematics/coriolis-deflection.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

w, v = 0.5, 1.0
t = np.linspace(0, 2.0, 200)
xi, yi = -1 + v * t, np.zeros_like(t)  # straight line in the inertial frame
c, s = np.cos(-w * t), np.sin(-w * t)  # rotate back by the platform angle
xr, yr = c * xi - s * yi, s * xi + c * yi
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 3.5))
for ax, (x, y), title in [(a1, (xi, yi), "inertial frame"), (a2, (xr, yr), "rotating frame")]:
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(1.1 * np.cos(th), 1.1 * np.sin(th), color=INK, lw=1)
    ax.plot(x, y, color=RED)
    ax.plot(x[0], y[0], "o", color=INK)
    ax.set_title(title)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    bare(ax)
a1.annotate("", xy=(0.95, 0.55), xytext=(0.55, 0.95),
            arrowprops=dict(arrowstyle="<-", color=BLUE, connectionstyle="arc3,rad=-0.3"))
a1.text(0.85, 0.85, r"$\omega$", color=BLUE)
save(fig)
