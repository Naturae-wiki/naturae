"""Osmotic equilibrium across a membrane. Used by content/thermodynamics/open-and-chemical-systems/osmotic-pressure.md.

Run: python figures/thermodynamics/open-and-chemical-systems/osmosis.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(4.5, 3.4))
ax.add_patch(plt.Rectangle((0, 0), 1.5, 1.5, fc="#d6e2ec", ec=INK))
ax.add_patch(plt.Rectangle((1.5, 0), 1.5, 2.3, fc="#e3d3e6", ec=INK))
ax.plot([1.5, 1.5], [0, 2.6], color=INK, lw=2, ls=(0, (3, 2)))
ax.annotate("", xy=(3.2, 2.3), xytext=(3.2, 1.5), arrowprops=dict(arrowstyle="<->", color=RED))
ax.text(3.3, 1.85, r"$\Pi = \rho g h$", color=RED)
ax.text(0.2, 0.7, "solvent")
ax.text(1.75, 0.7, "solution")
ax.text(1.1, 2.75, "membrane")
ax.set_xlim(-0.2, 4.4)
ax.set_ylim(-0.2, 3.0)
bare(ax)
save(fig)
