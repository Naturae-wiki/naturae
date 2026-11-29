"""Gravitational potential energy and the mgh approximation. Used by content/mechanics/gravitation-and-central-forces/gravitational-potential.md.

Run: python figures/mechanics/gravitation-and-central-forces/gravitational-potential.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

R = 1.0
r = np.linspace(R, 5, 300)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(r, -1 / r, color=BLUE, label=r"$U = -GMm/r$")
ax.plot(r[r < 2.2], -1 / R + (r[r < 2.2] - R) / R**2, color=RED, ls="--", label=r"$U \approx U(R) + mgh$")
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(R, color=INK, lw=0.6, ls=":")
ax.text(R + 0.05, -0.95, "surface $r = R$")
ax.set(xlabel="$r$", ylabel="$U$", xticks=[], yticks=[0], ylim=(-1.1, 0.4))
ax.legend(loc="lower right")
save(fig)
