"""Free expansion into vacuum. Used by content/thermodynamics/first-law/free-expansion.md.

Run: python figures/thermodynamics/first-law/free-expansion.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 2.4))
rng = np.random.default_rng(1)
for ax, xmax, title in [(a1, 1.0, "before"), (a2, 2.0, "after")]:
    ax.add_patch(plt.Rectangle((0, 0), 2, 1, fill=False, ec=INK, lw=2))
    ax.plot([1, 1], [0, 1], color=INK, lw=2 if xmax == 1 else 0.5, ls="-" if xmax == 1 else ":")
    pts = rng.uniform([0.05, 0.05], [xmax - 0.05, 0.95], size=(40, 2))
    ax.plot(pts[:, 0], pts[:, 1], "o", color=BLUE, ms=3)
    ax.set_title(title)
    ax.set_xlim(-0.1, 2.1)
    ax.set_ylim(-0.1, 1.1)
    bare(ax)
a1.text(1.3, 0.45, "vacuum")
save(fig)
