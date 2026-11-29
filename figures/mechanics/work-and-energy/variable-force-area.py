"""Work as area under F(x); spring triangle. Used by content/mechanics/work-and-energy/work-of-a-variable-force.md.

Run: python figures/mechanics/work-and-energy/variable-force-area.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3))
x = np.linspace(0, 4, 300)
F = 1 + np.sin(1.5 * x) * 0.6 + 0.2 * x
m = (x > 0.8) & (x < 3.2)
a1.plot(x, F, color=INK)
a1.fill_between(x[m], F[m], color=BLUE, alpha=0.25)
a1.text(2.0, 0.4, "$W$", ha="center", color=BLUE)
a1.set(xlabel="$x$", ylabel="$F_x$", xticks=[0.8, 3.2], xticklabels=["$x_A$", "$x_B$"], yticks=[], ylim=(0, 2.2))
a2.plot(x, x, color=RED)
a2.fill_between(x[x < 3], x[x < 3], color=RED, alpha=0.2)
a2.text(2.0, 0.6, r"$\frac{1}{2}kx^2$", ha="center", color=RED)
a2.set(xlabel="extension", ylabel="force $kx$", xticks=[3], xticklabels=["$x$"], yticks=[])
fig.tight_layout()
save(fig)
