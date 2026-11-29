"""Work as area under two different paths. Used by content/thermodynamics/first-law/thermodynamic-work.md.

Run: python figures/thermodynamics/first-law/pv-work.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 3), sharey=True)
V1, V2, p1, p2 = 1, 3, 3, 1
a1.fill_between([V1, V2], [p1, p1], color=BLUE, alpha=0.25)
a1.plot([V1, V2, V2], [p1, p1, p2], color=BLUE)
a2.fill_between([V1, V2], [p2, p2], color=RED, alpha=0.25)
a2.plot([V1, V1, V2], [p1, p2, p2], color=RED)
for ax in (a1, a2):
    ax.plot([V1, V2], [p1, p2], "o", color=INK)
    ax.set(xlabel="$V$", xticks=[], yticks=[], ylim=(0, 3.5), xlim=(0.5, 3.5))
a1.set_ylabel("$p$")
a1.text(1.6, 1.4, "$W$ large")
a2.text(1.6, 0.4, "$W$ small")
save(fig)
