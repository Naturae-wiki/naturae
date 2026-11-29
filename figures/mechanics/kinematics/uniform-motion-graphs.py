"""x(t) and v(t) for uniform motion. Used by content/mechanics/kinematics/uniform-rectilinear-motion.md.

Run: python figures/mechanics/kinematics/uniform-motion-graphs.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 5, 50)
x0, v = 1.0, 0.8
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3))
a1.plot(t, x0 + v * t, color=BLUE)
a1.set(xlabel="$t$", ylabel="$x$", xticks=[], yticks=[x0], yticklabels=["$x_0$"], ylim=(0, 5.5))
a1.annotate("slope $v$", (3, x0 + 3 * v), xytext=(10, -20), textcoords="offset points")
a2.plot(t, np.full_like(t, v), color=RED)
a2.fill_between(t[(t >= 1) & (t <= 4)], v, color=RED, alpha=0.2)
a2.text(2.5, v / 2, r"$\Delta x = v\,\Delta t$", ha="center")
a2.set(xlabel="$t$", ylabel="$v$", xticks=[1, 4], xticklabels=["$t_1$", "$t_2$"], yticks=[], ylim=(0, 1.2))
fig.tight_layout()
save(fig)
