"""Distance travelled down an incline by rolling bodies. Used by content/mechanics/rigid-body/rolling-motion.md.

Run: python figures/mechanics/rigid-body/rolling-race.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 1, 100)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for f, lab, col in [(1, "sliding block, no friction", INK), (5 / 7, "solid sphere", BLUE), (2 / 3, "solid cylinder", GREEN),
                    (3 / 5, "spherical shell", OCHRE), (1 / 2, "hoop", RED)]:
    ax.plot(t, 0.5 * f * t**2, color=col, label=lab)
ax.set(xlabel="time", ylabel=r"distance along the slope", xticks=[], yticks=[])
ax.legend(fontsize=9)
save(fig)
