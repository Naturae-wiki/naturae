"""Field of a uniform shell and of a uniform solid sphere. Used by content/mechanics/gravitation-and-central-forces/shell-theorem.md.

Run: python figures/mechanics/gravitation-and-central-forces/shell-theorem.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

R = 1.0
r = np.linspace(0.001, 3, 400)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(r, np.where(r < R, 0, 1 / r**2), color=BLUE, label="thin shell")
ax.plot(r, np.where(r < R, r / R**3, 1 / r**2), color=RED, ls="--", label="uniform solid sphere")
ax.axvline(R, color=INK, lw=0.6, ls=":")
ax.set(xlabel="distance from centre $r$", ylabel="$|g|$", xticks=[R], xticklabels=["$R$"], yticks=[], ylim=(0, 1.3))
ax.legend()
save(fig)
