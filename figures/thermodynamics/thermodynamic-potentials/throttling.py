"""Throttling through a porous plug. Used by content/thermodynamics/thermodynamic-potentials/joule-thomson-effect.md.

Run: python figures/thermodynamics/thermodynamic-potentials/throttling.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(6, 2.4))
ax.add_patch(plt.Rectangle((0, 0), 6, 1.2, fill=False, ec=INK, lw=2))
ax.add_patch(plt.Rectangle((2.8, 0), 0.4, 1.2, fc="#cfc8bd", ec=INK, hatch="////"))
ax.add_patch(plt.Rectangle((0.4, 0), 0.2, 1.2, fc=INK))
ax.add_patch(plt.Rectangle((5.2, 0), 0.2, 1.2, fc=INK))
arrow(ax, (-0.4, 0.6), (0.7, 0), RED)
arrow(ax, (5.6, 0.6), (0.7, 0), BLUE)
ax.text(1.2, 0.5, "$p_1,\\ T_1$", color=RED)
ax.text(3.8, 0.5, "$p_2 < p_1,\\ T_2$", color=BLUE)
ax.text(2.25, -0.4, "porous plug: $H_1 = H_2$")
ax.set_xlim(-0.6, 6.5)
ax.set_ylim(-0.6, 1.4)
bare(ax)
save(fig)
