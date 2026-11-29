"""Approach to terminal velocity with linear and quadratic drag. Used by content/mechanics/newtonian-dynamics/terminal-velocity.md.

Run: python figures/mechanics/newtonian-dynamics/terminal-velocity.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, vt = 9.81, 1.0
t = np.linspace(0, 0.6, 300)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(t, g * t, color=INK, ls=":", label="no drag")
ax.plot(t, vt * (1 - np.exp(-g * t / vt)), color=BLUE, label="linear drag")
ax.plot(t, vt * np.tanh(g * t / vt), color=RED, label="quadratic drag")
ax.axhline(vt, color=INK, lw=0.6, ls="--")
ax.set(xlabel="$t$", ylabel="$v$", xticks=[], yticks=[vt], ylim=(0, 1.3))
ax.set_yticklabels(["$v_t$"])
ax.legend(loc="lower right")
save(fig)
