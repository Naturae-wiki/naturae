"""First four normal modes of a string. Used by content/mechanics/mechanical-waves/normal-modes-of-a-string.md.

Run: python figures/mechanics/mechanical-waves/string-modes.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(0, 1, 300)
fig, axs = plt.subplots(4, 1, figsize=(5, 4.2), sharex=True)
for n, ax in enumerate(axs, start=1):
    ax.fill_between(x, np.sin(n * np.pi * x), -np.sin(n * np.pi * x), color=BLUE, alpha=0.15)
    ax.plot(x, np.sin(n * np.pi * x), color=BLUE)
    ax.plot(x, -np.sin(n * np.pi * x), color=BLUE, ls=":")
    ax.text(1.03, 0, f"$f_{n} = {n}f_1$" if n > 1 else "$f_1$", va="center")
    ax.set(yticks=[], xticks=[], ylim=(-1.2, 1.2))
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
save(fig)
