"""Carnot and Otto cycles on the T-S diagram. Used by content/thermodynamics/second-law/temperature-entropy-diagrams.md.

Run: python figures/thermodynamics/second-law/ts-diagram.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3.2), sharey=True)
a1.fill([1, 3, 3, 1], [1, 1, 2.5, 2.5], color=RED, alpha=0.2)
a1.plot([1, 3, 3, 1, 1], [2.5, 2.5, 1, 1, 2.5], color=RED)
a1.fill_between([1, 3], [2.5, 2.5], color=INK, alpha=0.06)
a1.text(1.6, 1.65, "$W$")
a1.text(1.6, 0.45, "$Q_c$")
a1.set_title("Carnot")
S = np.linspace(1, 3, 100)
top = 1.2 * np.exp((S - 1) / 2.2) + 0.4
bot = 0.6 * np.exp((S - 1) / 2.2) + 0.2
a2.fill_between(S, bot, top, color=BLUE, alpha=0.2)
a2.plot(S, top, color=BLUE)
a2.plot(S, bot, color=BLUE)
a2.plot([1, 1], [bot[0], top[0]], color=BLUE)
a2.plot([3, 3], [bot[-1], top[-1]], color=BLUE)
a2.text(1.8, 1.2, "$W$")
a2.set_title("Otto")
for ax in (a1, a2):
    ax.set(xlabel="$S$", xticks=[], yticks=[], ylim=(0, 3))
a1.set_ylabel("$T$")
save(fig)
