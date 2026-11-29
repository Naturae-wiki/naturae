"""Friction force versus applied force. Used by content/mechanics/newtonian-dynamics/static-friction.md.

Run: python figures/mechanics/newtonian-dynamics/friction-vs-applied-force.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

F = np.linspace(0, 10, 300)
ms, mk = 6.0, 4.5
f = np.where(F < ms, F, mk)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(F[F < ms], F[F < ms], color=BLUE, label="static: $f_s = F$")
ax.plot(F[F >= ms], f[F >= ms], color=RED, label=r"kinetic: $f_k = \mu_k N$")
ax.plot([ms, ms], [ms, mk], color=INK, lw=0.8, ls=":")
ax.set_yticks([mk, ms], [r"$\mu_k N$", r"$\mu_s N$"])
ax.set_xticks([ms], [r"$\mu_s N$"])
ax.set(xlabel="applied force $F$", ylabel="friction force", ylim=(0, 7.5))
ax.legend()
save(fig)
