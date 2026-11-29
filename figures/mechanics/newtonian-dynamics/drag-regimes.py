"""Linear and quadratic drag versus speed. Used by content/mechanics/newtonian-dynamics/drag-forces.md.

Run: python figures/mechanics/newtonian-dynamics/drag-regimes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

v = np.linspace(0, 3, 200)
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.plot(v, v, color=BLUE, label=r"linear: $F = bv$")
ax.plot(v, v**2, color=RED, label=r"quadratic: $F = \frac{1}{2}C_D\rho A v^2$")
ax.set(xlabel="speed $v$", ylabel="drag force", xticks=[], yticks=[], ylim=(0, 6))
ax.legend()
save(fig)
