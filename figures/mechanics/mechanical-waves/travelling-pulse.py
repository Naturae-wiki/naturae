"""A pulse translating at speed v. Used by content/mechanics/mechanical-waves/wave-motion.md.

Run: python figures/mechanics/mechanical-waves/travelling-pulse.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(-1, 7, 500)
f = lambda s: np.exp(-((s - 1.0) ** 2) / 0.15)  # noqa: E731
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.plot(x, f(x), color=BLUE, label="$t$")
ax.plot(x, f(x - 3.5), color=RED, label=r"$t + \Delta t$")
ax.annotate("", xy=(4.5, 1.08), xytext=(1.0, 1.08), arrowprops=dict(arrowstyle="->", color=INK))
ax.text(2.4, 1.15, r"$v\,\Delta t$")
ax.axhline(0, color=INK, lw=0.6)
ax.set(xlabel="$x$", ylabel="$y$", xticks=[], yticks=[], ylim=(-0.1, 1.4))
ax.legend(loc="upper right")
save(fig)
