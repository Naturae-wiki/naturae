"""A thermocouple circuit. Used by content/thermodynamics/irreversible-thermodynamics/thermoelectric-effects.md.

Run: python figures/thermodynamics/irreversible-thermodynamics/thermocouple.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 2.8))
ax.plot([0, 4], [1, 1], color=RED, lw=3)
ax.plot([0, 1.6], [0, 0], color=BLUE, lw=3)
ax.plot([2.4, 4], [0, 0], color=BLUE, lw=3)
ax.plot([0, 0], [0, 1], color=BLUE, lw=3)
ax.plot([4, 4], [0, 1], color=BLUE, lw=3)
ax.add_patch(plt.Circle((2, 0), 0.4, fc="white", ec=INK))
ax.text(2, 0, "V", ha="center", va="center")
for x, lab in [(0, "$T_1$"), (4, "$T_2$")]:
    ax.plot(x, 1, "o", color=INK, ms=9)
    ax.text(x - 0.15, 1.2, lab)
ax.text(1.7, 1.15, "metal A", color=RED)
ax.text(0.4, -0.35, "metal B", color=BLUE)
ax.set_xlim(-0.6, 4.6)
ax.set_ylim(-0.7, 1.5)
bare(ax)
save(fig)
