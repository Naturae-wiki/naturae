"""Molar Gibbs energy of three phases vs T. Used by content/thermodynamics/thermodynamic-phase-transitions/phases-of-matter.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/gibbs-phases.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(0, 10, 200)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for g0, s, col, lab in [(0.0, 0.5, BLUE, "solid"), (1.5, 1.0, GREEN, "liquid"), (5.0, 1.6, RED, "gas")]:
    ax.plot(T, g0 - s * T, color=col, label=lab)
ax.axvline(3.0, color=INK, lw=0.6, ls=":")
ax.axvline(35 / 6, color=INK, lw=0.6, ls=":")
ax.text(1.0, -5.3, "solid stable", fontsize=9)
ax.text(3.4, -5.3, "liquid", fontsize=9)
ax.text(7.2, -5.3, "gas", fontsize=9)
ax.set(xlabel="$T$", ylabel="molar $G$", xticks=[3.0, 35 / 6], xticklabels=["$T_m$", "$T_b$"], yticks=[], ylim=(-12, 3))
ax.legend(loc="lower left")
save(fig)
