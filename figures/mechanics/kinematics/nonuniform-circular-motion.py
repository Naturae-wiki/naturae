"""Acceleration in non-uniform circular motion. Used by content/mechanics/kinematics/non-uniform-circular-motion.md.

Run: python figures/mechanics/kinematics/nonuniform-circular-motion.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, axs = plt.subplots(1, 2, figsize=(7, 3.4))
for ax, at, title in [(axs[0], 0.5, "speeding up"), (axs[1], -0.5, "slowing down")]:
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color=INK, lw=1)
    t0 = np.radians(60)
    P = np.array([np.cos(t0), np.sin(t0)])
    et = np.array([-np.sin(t0), np.cos(t0)])
    arrow(ax, P, -0.6 * P, RED)
    arrow(ax, P, at * et, BLUE)
    arrow(ax, P, -0.6 * P + at * et, INK)
    ax.plot(*P, "o", color=INK)
    ax.plot(0, 0, "+", color=INK)
    ax.set_title(title)
    ax.text(*(0.4 * P + [0.12, -0.1]), r"$a_r$", color=RED)
    ax.text(*(P + at * et + [0.05, 0.05]), r"$a_t$", color=BLUE)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.2, 1.5)
    bare(ax)
save(fig)
