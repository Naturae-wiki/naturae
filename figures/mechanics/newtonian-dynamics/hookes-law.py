"""Hooke's law and the elastic limit. Used by content/mechanics/newtonian-dynamics/spring-force.md.

Run: python figures/mechanics/newtonian-dynamics/hookes-law.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(-1, 1.6, 300)
F = np.where(x < 1.0, -x, -1.0 - 0.3 * (x - 1.0) + 0.0)
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.plot(x[x < 1.0], F[x < 1.0], color=BLUE, label="$F = -kx$")
ax.plot(x[x >= 1.0], F[x >= 1.0], color=RED, ls="--", label="beyond the elastic limit")
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
ax.set(xlabel="extension $x$", ylabel="spring force $F$", xticks=[], yticks=[])
ax.legend(loc="upper right")
save(fig)
