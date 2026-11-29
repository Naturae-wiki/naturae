"""Wave packet: carrier and envelope. Used by content/mechanics/mechanical-waves/phase-and-group-velocity.md.

Run: python figures/mechanics/mechanical-waves/group-velocity.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(-10, 10, 2000)
env = np.exp(-x**2 / 12)
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.plot(x, env * np.cos(4 * x), color=BLUE, lw=1)
ax.plot(x, env, color=RED)
ax.plot(x, -env, color=RED)
ax.annotate("", xy=(7, 0.9), xytext=(4, 0.9), arrowprops=dict(arrowstyle="->", color=RED))
ax.text(4.2, 1.0, "envelope: $v_g$", color=RED)
ax.annotate("", xy=(0.9, -1.15), xytext=(0, -1.15), arrowprops=dict(arrowstyle="->", color=BLUE))
ax.text(1.1, -1.25, "crests: $v_p$", color=BLUE)
ax.set(xticks=[], yticks=[], ylim=(-1.4, 1.3))
save(fig)
