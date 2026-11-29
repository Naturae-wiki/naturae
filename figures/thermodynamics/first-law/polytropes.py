"""Polytropic curves for several indices. Used by content/thermodynamics/first-law/polytropic-process.md.

Run: python figures/thermodynamics/first-law/polytropes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

V = np.linspace(0.5, 2.5, 200)
fig, ax = plt.subplots(figsize=(5, 3.4))
for k, col in [(0, GREEN), (0.5, OCHRE), (1, BLUE), (1.4, RED), (3, INK)]:
    ax.plot(V, V ** -k, color=col, label=f"$k = {k}$")
ax.axvline(1, color=INK, lw=0.8, ls=":", label=r"$k \to \infty$")
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], ylim=(0, 3))
ax.legend(fontsize=9)
save(fig)
