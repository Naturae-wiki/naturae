"""Ideal gas isotherms. Used by content/thermodynamics/temperature-and-heat/ideal-gas-law.md.

Run: python figures/thermodynamics/temperature-and-heat/ideal-gas-isotherms.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

V = np.linspace(0.3, 4, 300)
fig, ax = plt.subplots(figsize=(5, 3.4))
for T, col in [(1, BLUE), (2, GREEN), (3, RED)]:
    ax.plot(V, T / V, color=col, label=f"$T_{T}$")
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], ylim=(0, 6))
ax.legend(title="$T_1 < T_2 < T_3$")
save(fig)
