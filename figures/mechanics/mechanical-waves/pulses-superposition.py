"""Two pulses passing through each other. Used by content/mechanics/mechanical-waves/superposition-of-waves.md.

Run: python figures/mechanics/mechanical-waves/pulses-superposition.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(-6, 6, 600)
p = lambda c, s: s * np.exp(-((x - c) ** 2) / 0.4)  # noqa: E731
fig, axs = plt.subplots(4, 1, figsize=(5.5, 4.5), sharex=True)
for ax, c in zip(axs, [-3, -1, 0, 3]):
    y1, y2 = p(c, 1), p(-c, 0.7)
    ax.plot(x, y1, color=BLUE, lw=1, ls=":")
    ax.plot(x, y2, color=RED, lw=1, ls=":")
    ax.plot(x, y1 + y2, color=INK)
    ax.set(yticks=[], ylim=(-0.2, 1.9))
    ax.spines["left"].set_visible(False)
axs[-1].set_xticks([])
axs[-1].set_xlabel("$x$")
save(fig)
