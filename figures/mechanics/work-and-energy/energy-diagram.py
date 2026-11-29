"""Potential energy curve with bound and unbound energies. Used by content/mechanics/work-and-energy/energy-diagrams.md.

Run: python figures/mechanics/work-and-energy/energy-diagram.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(0.75, 4, 400)
U = 4 * ((1 / x) ** 12 - (1 / x) ** 6) * 1.0
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(x, U, color=INK, label="$U(x)$")
for E, col, lab in [(-0.5, BLUE, "$E_1$"), (0.4, RED, "$E_2$")]:
    ok = U <= E
    ax.plot(x[ok], np.full(ok.sum(), E), color=col)
    ax.text(3.7, E + 0.05, lab, color=col)
ax.axhline(0, color=INK, lw=0.5)
ax.set(xlabel="$x$", ylabel="energy", xticks=[], yticks=[], ylim=(-1.2, 1.2))
save(fig)
