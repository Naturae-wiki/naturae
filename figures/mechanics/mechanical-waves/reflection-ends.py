"""Reflection at fixed and free ends. Used by content/mechanics/mechanical-waves/reflection-and-transmission-of-waves.md.

Run: python figures/mechanics/mechanical-waves/reflection-ends.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(0, 6, 400)
p = lambda c, s: s * np.exp(-((x - c) ** 2) / 0.2)  # noqa: E731
fig, axs = plt.subplots(2, 2, figsize=(7, 3.4), sharex=True)
for col, (title, sgn) in enumerate([("fixed end", -1), ("free end", 1)]):
    axs[0, col].plot(x, p(3, 1), color=BLUE)
    axs[0, col].set_title(title)
    axs[1, col].plot(x, p(3, sgn), color=RED)
    for row in (0, 1):
        ax = axs[row, col]
        ax.axvline(6, color=INK, lw=3 if sgn < 0 else 1)
        ax.set(yticks=[], xticks=[], ylim=(-1.3, 1.3))
    arrow(axs[0, col], (3.6, 0.6), (1.0, 0), INK, lw=1)
    arrow(axs[1, col], (2.4, 0.6 * sgn), (-1.0, 0), INK, lw=1)
axs[0, 0].set_ylabel("before")
axs[1, 0].set_ylabel("after")
save(fig)
