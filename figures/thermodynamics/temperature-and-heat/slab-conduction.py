"""Linear temperature profile across a slab. Used by content/thermodynamics/temperature-and-heat/thermal-conduction.md.

Run: python figures/thermodynamics/temperature-and-heat/slab-conduction.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5, 3.2))
ax.axvspan(0, 1, color="#e8e2d8")
x = np.linspace(0, 1, 50)
ax.plot(x, 80 - 60 * x, color=RED)
ax.plot([-0.5, 0], [80, 80], color=RED, ls=":")
ax.plot([1, 1.5], [20, 20], color=RED, ls=":")
arrow(ax, (0.2, 40), (0.6, 0), INK)
ax.text(0.33, 44, "$P = kA\\,\\Delta T / d$")
ax.set(xlabel="position", ylabel="$T$", xticks=[0, 1], xticklabels=["0", "$d$"], yticks=[20, 80], yticklabels=["$T_2$", "$T_1$"], xlim=(-0.5, 1.5))
save(fig)
