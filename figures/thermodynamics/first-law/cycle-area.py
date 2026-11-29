"""Net work of a cycle as enclosed area. Used by content/thermodynamics/first-law/cyclic-processes.md.

Run: python figures/thermodynamics/first-law/cycle-area.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 2 * np.pi, 200)
fig, ax = plt.subplots(figsize=(5, 3.4))
V, p = 2 + np.cos(t), 2 + 0.8 * np.sin(t) + 0.2 * np.cos(2 * t)
ax.fill(V, p, color=BLUE, alpha=0.2)
ax.plot(V, p, color=BLUE)
for i in (30, 130):
    ax.annotate("", xy=(V[i], p[i]), xytext=(V[i + 3], p[i + 3]), arrowprops=dict(arrowstyle="->", color=BLUE, lw=2))
ax.text(1.75, 1.95, r"$W_{net}$")
ax.text(2.9, 2.8, "clockwise: engine")
ax.set(xlabel="$V$", ylabel="$p$", xticks=[], yticks=[], xlim=(0.5, 4), ylim=(0.8, 3.3))
save(fig)
