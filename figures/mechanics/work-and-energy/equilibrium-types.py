"""Stable, unstable and neutral equilibrium. Used by content/mechanics/work-and-energy/stability-of-equilibrium.md.

Run: python figures/mechanics/work-and-energy/equilibrium-types.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, axs = plt.subplots(1, 3, figsize=(8, 2.4))
x = np.linspace(-1, 1, 200)
for ax, y, title in [(axs[0], x**2, "stable"), (axs[1], -x**2, "unstable"), (axs[2], 0 * x, "neutral")]:
    ax.plot(x, y, color=INK)
    ax.plot(0, 0.12 if title != "unstable" else 0.12, "o", color=RED, ms=10)
    ax.set_title(title)
    ax.set(xticks=[], yticks=[], ylim=(-1.1, 1.1))
save(fig)
