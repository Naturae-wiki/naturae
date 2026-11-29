"""a(t), v(t), x(t) for constant acceleration. Used by content/mechanics/kinematics/uniformly-accelerated-motion.md.

Run: python figures/mechanics/kinematics/constant-acceleration-graphs.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 4, 200)
a, v0, x0 = 1.0, 0.5, 0.5
fig, axs = plt.subplots(1, 3, figsize=(9, 2.8))
for ax, y, lab, col in [(axs[0], np.full_like(t, a), "$a$", INK), (axs[1], v0 + a * t, "$v$", RED),
                         (axs[2], x0 + v0 * t + a * t**2 / 2, "$x$", BLUE)]:
    ax.plot(t, y, color=col)
    ax.set(xlabel="$t$", ylabel=lab, xticks=[], yticks=[], ylim=(0, None))
axs[1].fill_between(t, v0 + a * t, color=RED, alpha=0.15)
axs[1].text(2, 0.8, "area = $\\Delta x$", ha="center")
t1 = 2.5
axs[2].plot([t1 - 1, t1 + 1], [x0 + v0 * t1 + a * t1**2 / 2 + s * (v0 + a * t1) for s in (-1, 1)], color=RED, lw=1)
axs[2].annotate("slope $= v(t)$", (t1, x0 + v0 * t1 + a * t1**2 / 2), xytext=(-70, 15), textcoords="offset points", color=RED)
fig.tight_layout()
save(fig)
