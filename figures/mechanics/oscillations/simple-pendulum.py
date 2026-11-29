"""Simple pendulum with the restoring component of gravity. Used by content/mechanics/oscillations/simple-pendulum.md.

Run: python figures/mechanics/oscillations/simple-pendulum.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

L, th = 2.0, np.radians(28)
P = np.array([L * np.sin(th), -L * np.cos(th)])
fig, ax = plt.subplots(figsize=(4, 4))
ax.plot([-0.6, 0.6], [0, 0], color=INK, lw=3)
ax.plot([0, 0], [0, -L - 0.2], color=INK, lw=0.7, ls=":")
ax.plot([0, P[0]], [0, P[1]], color=INK)
a = np.linspace(-np.pi / 2, -np.pi / 2 + th, 30)
ax.plot(0.6 * np.cos(a), 0.6 * np.sin(a), color=INK, lw=1)
ax.text(0.12, -0.8, r"$\theta$")
ax.text(P[0] / 2 + 0.1, P[1] / 2, "$L$")
arrow(ax, P, (0, -0.9), INK)
ut = np.array([-np.cos(th), -np.sin(th)])
arrow(ax, P, 0.9 * np.sin(th) * ut, RED)
ax.plot(*P, "o", color=INK, ms=12)
ax.text(P[0] + 0.08, P[1] - 0.85, "$mg$")
ax.text(P[0] - 0.75, P[1] - 0.45, r"$mg\sin\theta$", color=RED)
ax.set_xlim(-0.8, 1.6)
ax.set_ylim(-3.0, 0.2)
bare(ax)
save(fig)
