"""Quasi-static path vs sudden process on p-V. Used by content/thermodynamics/first-law/quasi-static-processes.md.

Run: python figures/thermodynamics/first-law/quasi-static.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

V = np.linspace(1, 3, 100)
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(V, 3 / V, color=BLUE, label="quasi-static: a curve of equilibrium states")
ax.plot([1, 3], [3, 1], "o", color=INK)
ax.annotate("", xy=(3, 1.05), xytext=(1.05, 3), arrowprops=dict(arrowstyle="->", color=RED, ls="--", connectionstyle="arc3,rad=0.3"))
ax.text(2.1, 2.4, "sudden: no curve", color=RED)
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], ylim=(0.5, 3.5))
ax.legend(loc="upper right", fontsize=9)
save(fig)
