"""Raoult's law for an ideal binary solution. Used by content/thermodynamics/open-and-chemical-systems/solutions.md.

Run: python figures/thermodynamics/open-and-chemical-systems/raoult.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(0, 1, 50)
pA, pB = 101, 39
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.plot(x, x * pA, color=RED, label="benzene $x p^*_A$")
ax.plot(x, (1 - x) * pB, color=BLUE, label="toluene $(1-x) p^*_B$")
ax.plot(x, x * pA + (1 - x) * pB, color=INK, label="total")
ax.set(xlabel="mole fraction of benzene in the liquid", ylabel="vapour pressure (kPa)")
ax.legend()
save(fig)
