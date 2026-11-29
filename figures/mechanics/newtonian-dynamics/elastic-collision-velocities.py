"""Velocities after a 1D elastic collision vs mass ratio. Used by content/mechanics/newtonian-dynamics/elastic-collisions.md.

Run: python figures/mechanics/newtonian-dynamics/elastic-collision-velocities.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

r = np.logspace(-2, 2, 300)  # m2/m1
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.semilogx(r, (1 - r) / (1 + r), color=BLUE, label=r"$v_1'/v_1$ (projectile)")
ax.semilogx(r, 2 / (1 + r), color=RED, label=r"$v_2'/v_1$ (target)")
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(1, color=INK, lw=0.6, ls=":")
ax.set(xlabel="mass ratio $m_2/m_1$", ylabel="velocity after / $v_1$")
ax.legend()
save(fig)
