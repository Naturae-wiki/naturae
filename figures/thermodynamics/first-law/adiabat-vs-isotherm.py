"""Adiabat steeper than isotherm. Used by content/thermodynamics/first-law/adiabatic-process.md.

Run: python figures/thermodynamics/first-law/adiabat-vs-isotherm.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

V = np.linspace(0.6, 3, 200)
fig, ax = plt.subplots(figsize=(5, 3.4))
for T in (0.6, 1, 1.6):
    ax.plot(V, T / V, color=BLUE, lw=0.8, ls=":")
ax.plot(V, 1 / V, color=BLUE, label="isotherm $pV$ = const")
ax.plot(V, V ** -1.4, color=RED, label=r"adiabat $pV^\gamma$ = const")
ax.plot(1, 1, "o", color=INK)
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], ylim=(0, 2.4))
ax.legend()
save(fig)
