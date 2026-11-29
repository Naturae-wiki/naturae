"""Tidal acceleration field of the Moon on the Earth. Used by content/mechanics/gravitation-and-central-forces/tides.md.

Run: python figures/mechanics/gravitation-and-central-forces/tidal-field.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 3.6))
ax.add_patch(plt.Circle((0, 0), 1, fc="#dfe8ef", ec=INK))
for th in np.linspace(0, 2 * np.pi, 16, endpoint=False):
    s = np.array([np.cos(th), np.sin(th)])
    a = np.array([2 * s[0], -s[1]]) * 0.35
    arrow(ax, s, a, RED, lw=1.5)
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(1.15 * np.cos(th) * (1 + 0.12 * np.cos(2 * th)), 1.0 * np.sin(th) * (1 + 0.12 * np.cos(2 * th)), color=BLUE, ls="--")
ax.add_patch(plt.Circle((3.3, 0), 0.27, color=INK))
ax.text(3.1, -0.55, "Moon")
ax.set_xlim(-2, 3.7)
ax.set_ylim(-1.6, 1.6)
bare(ax)
save(fig)
