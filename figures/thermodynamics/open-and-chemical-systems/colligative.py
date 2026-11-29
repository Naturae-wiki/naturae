"""Chemical potentials of solid, liquid, gas solvent; solute lowers liquid line. Used by content/thermodynamics/open-and-chemical-systems/colligative-properties.md.

Run: python figures/thermodynamics/open-and-chemical-systems/colligative.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(0, 10, 200)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(T, -0.5 * T, color=BLUE, label="solid")
ax.plot(T, 1.5 - T, color=GREEN, label="pure liquid")
ax.plot(T, 1.5 - T - 0.6, color=GREEN, ls="--", label="liquid with solute")
ax.plot(T, 5 - 1.6 * T, color=RED, label="gas")
for t in (3.0, 1.8, 35 / 6, (5 - 0.9) / 0.6):
    ax.axvline(t, color=INK, lw=0.5, ls=":")
ax.set(xlabel="$T$", ylabel=r"$\mu$ of solvent", xticks=[], yticks=[], ylim=(-12, 3))
ax.legend(loc="lower left", fontsize=9)
save(fig)
