"""Four basic processes from one state. Used by content/thermodynamics/first-law/ideal-gas-processes.md.

Run: python figures/thermodynamics/first-law/four-processes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

p0, V0, g = 2.0, 1.0, 1.4
V = np.linspace(V0, 2.5, 100)
fig, ax = plt.subplots(figsize=(5, 3.6))
ax.plot([V0, 2.5], [p0, p0], color=GREEN, label="isobaric")
ax.plot([V0, V0], [p0, 3.2], color=OCHRE, label="isochoric")
ax.plot(V, p0 * V0 / V, color=BLUE, label="isothermal")
ax.plot(V, p0 * (V0 / V) ** g, color=RED, label="adiabatic")
ax.plot(V0, p0, "o", color=INK)
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], ylim=(0, 3.4))
ax.legend()
save(fig)
