"""G of a reacting mixture vs extent of reaction. Used by content/thermodynamics/open-and-chemical-systems/chemical-equilibrium.md.

Run: python figures/thermodynamics/open-and-chemical-systems/reaction-gibbs.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

xi = np.linspace(1e-4, 1 - 1e-4, 300)
G = 0.0 * (1 - xi) - 1.0 * xi + 0.8 * (xi * np.log(xi) + (1 - xi) * np.log(1 - xi))
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(xi, G, color=BLUE)
ax.plot([0, 1], [0, -1], color=INK, lw=0.7, ls=":")
i = np.argmin(G)
ax.plot(xi[i], G[i], "o", color=RED)
ax.text(xi[i] - 0.2, G[i] - 0.12, "equilibrium", color=RED)
ax.set(xlabel=r"extent of reaction $\xi$", ylabel="$G$", xticks=[0, 1], xticklabels=["reactants", "products"], yticks=[])
save(fig)
