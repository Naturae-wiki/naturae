"""Lissajous figures. Used by content/mechanics/oscillations/superposition-of-harmonic-motions.md.

Run: python figures/mechanics/oscillations/lissajous.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 2 * np.pi, 1000)
fig, axs = plt.subplots(1, 3, figsize=(7, 2.5))
for ax, (a, b) in zip(axs, [(1, 1), (1, 2), (2, 3)]):
    ax.plot(np.cos(a * t), np.cos(b * t + np.pi / 4), color=BLUE)
    ax.set_title(f"{a}:{b}")
    bare(ax)
save(fig)
