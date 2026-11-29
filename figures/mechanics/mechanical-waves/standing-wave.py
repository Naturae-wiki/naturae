"""Standing wave at several instants. Used by content/mechanics/mechanical-waves/standing-waves.md.

Run: python figures/mechanics/mechanical-waves/standing-wave.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(0, 2, 400)
fig, ax = plt.subplots(figsize=(6, 2.8))
for ph, a in zip(np.linspace(0, np.pi, 7), [1, 0.8, 0.6, 0.45, 0.6, 0.8, 1]):
    ax.plot(x, np.sin(2 * np.pi * x) * np.cos(ph), color=BLUE, alpha=a, lw=1.2)
for n in [0, 0.5, 1, 1.5, 2]:
    ax.plot(n, 0, "o", color=RED)
ax.text(0.5, -1.35, "nodes", color=RED, ha="center")
ax.text(0.25, 1.1, "antinode", ha="center")
ax.annotate("", xy=(1.5, -1.15), xytext=(1.0, -1.15), arrowprops=dict(arrowstyle="<->", color=INK))
ax.text(1.18, -1.4, r"$\lambda/2$")
ax.set(xticks=[], yticks=[], ylim=(-1.5, 1.3))
ax.axhline(0, color=INK, lw=0.5)
save(fig)
