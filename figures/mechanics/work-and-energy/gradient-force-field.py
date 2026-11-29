"""Equipotentials and the force field -grad U. Used by content/mechanics/work-and-energy/force-and-potential-energy.md.

Run: python figures/mechanics/work-and-energy/gradient-force-field.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x, y = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-1.5, 1.5, 150))
U = 0.5 * x**2 + y**2 + 0.3 * x * y
fig, ax = plt.subplots(figsize=(5, 3.8))
ax.contour(x, y, U, levels=8, colors=INK, linewidths=0.8)
X, Y = np.meshgrid(np.linspace(-1.8, 1.8, 9), np.linspace(-1.3, 1.3, 7))
ax.quiver(X, Y, -(X + 0.3 * Y), -(2 * Y + 0.3 * X), color=RED, angles="xy", scale=18, width=0.005)
ax.set(xticks=[], yticks=[])
ax.set_aspect("equal")
save(fig)
