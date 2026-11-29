"""Rocket delta-v versus mass ratio. Used by content/mechanics/newtonian-dynamics/rocket-equation.md.

Run: python figures/mechanics/newtonian-dynamics/rocket-equation.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

R = np.linspace(1, 20, 300)
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(R, np.log(R), color=RED)
ax.set(xlabel="mass ratio $m_0/m_f$", ylabel=r"$\Delta v / v_{ex}$", xlim=(1, 20), ylim=(0, 3.2))
save(fig)
