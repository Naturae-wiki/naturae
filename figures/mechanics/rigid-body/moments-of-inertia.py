"""Moments of inertia of common bodies. Used by content/mechanics/rigid-body/moments-of-inertia-of-common-bodies.md.

Run: python figures/mechanics/rigid-body/moments-of-inertia.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

names = ["hoop", "spherical\nshell", "disc,\ncylinder", "solid\nsphere", "rod about\nend", "rod about\ncentre"]
vals = [1, 2 / 3, 1 / 2, 2 / 5, 1 / 3, 1 / 12]
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.bar(names, vals, color=[BLUE] * 4 + [RED] * 2)
for i, v in enumerate(vals):
    ax.text(i, v + 0.02, ["1", "2/3", "1/2", "2/5", "1/3", "1/12"][i], ha="center")
ax.set_ylabel(r"$I / MR^2$  (rods: $I / M\ell^2$)")
ax.set_ylim(0, 1.15)
save(fig)
