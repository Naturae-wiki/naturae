"""ln K vs 1/T. Used by content/thermodynamics/open-and-chemical-systems/law-of-mass-action.md.

Run: python figures/thermodynamics/open-and-chemical-systems/van-t-hoff.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(2.5, 3.5, 50)
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(x, 4 * (x - 3), color=RED, label=r"exothermic: $\Delta_r H^\circ < 0$")
ax.plot(x, -4 * (x - 3), color=BLUE, label=r"endothermic: $\Delta_r H^\circ > 0$")
ax.set(xlabel="$1/T$", ylabel=r"$\ln K$", xticks=[], yticks=[])
ax.legend()
save(fig)
