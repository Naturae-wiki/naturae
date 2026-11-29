"""Angular momentum of a particle moving in a straight line. Used by content/mechanics/angular-momentum/angular-momentum.md.

Run: python figures/mechanics/angular-momentum/angular-momentum-particle.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 3))
ax.plot(0, 0, "o", color=INK)
ax.text(-0.25, -0.2, "$O$")
ax.plot([-1.5, 3.5], [1, 1], color=INK, lw=0.7, ls=":")
for x in (-0.8, 1.8):
    ax.plot([0, x], [0, 1], color=INK, lw=0.8)
    arrow(ax, (x, 1), (0.9, 0), RED)
    ax.plot(x, 1, "o", color=INK)
ax.plot([0, 0], [0, 1], color=BLUE, lw=1.5)
ax.text(0.05, 0.45, "$b$", color=BLUE)
ax.text(2.3, 1.1, r"$\vec p$", color=RED)
ax.text(1.0, 0.35, r"$\vec r$")
ax.text(1.0, 1.4, "$L = pb$ at every point")
ax.set_xlim(-1.6, 3.6)
ax.set_ylim(-0.4, 1.7)
bare(ax)
save(fig)
