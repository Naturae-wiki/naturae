"""Molar entropy of mixing vs mole fraction. Used by content/thermodynamics/open-and-chemical-systems/entropy-of-mixing.md.

Run: python figures/thermodynamics/open-and-chemical-systems/mixing-entropy.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(1e-4, 1 - 1e-4, 300)
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(x, -(x * np.log(x) + (1 - x) * np.log(1 - x)), color=BLUE)
ax.axhline(np.log(2), color=INK, lw=0.6, ls=":")
ax.set(xlabel="mole fraction $x_A$", ylabel=r"$\Delta S_{mix} / nR$", yticks=[0, np.log(2)], yticklabels=["0", r"$\ln 2$"])
save(fig)
