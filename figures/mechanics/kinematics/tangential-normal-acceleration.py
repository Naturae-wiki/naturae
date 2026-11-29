"""Tangential and normal acceleration on a curved path. Used by content/mechanics/kinematics/tangential-and-normal-acceleration.md.

Run: python figures/mechanics/kinematics/tangential-normal-acceleration.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

s = np.linspace(-1.6, 1.6, 200)
x, y = s, 0.45 * s**2
fig, ax = plt.subplots(figsize=(5.5, 3.8))
ax.plot(x, y, color=INK)
P = np.array([0.6, 0.45 * 0.36])
tvec = np.array([1, 0.9 * 0.6]); tvec /= np.linalg.norm(tvec)
nvec = np.array([-tvec[1], tvec[0]])
rho = (1 + (0.9 * 0.6) ** 2) ** 1.5 / 0.9
C = P + rho * nvec
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(C[0] + rho * np.cos(th), C[1] + rho * np.sin(th), color=INK, lw=0.7, ls=":")
ax.plot(*C, "+", color=INK)
ax.text(C[0] + 0.05, C[1], "centre of curvature")
arrow(ax, P, 0.7 * tvec, BLUE)
arrow(ax, P, 0.9 * nvec, RED)
arrow(ax, P, 0.7 * tvec + 0.9 * nvec, INK)
ax.text(*(P + 0.75 * tvec + [0, -0.18]), r"$a_t\,\hat t$", color=BLUE)
ax.text(*(P + 0.9 * nvec + [-0.45, 0]), r"$a_n\,\hat n$", color=RED)
ax.text(*(P + 0.7 * tvec + 0.9 * nvec + [0.05, 0]), r"$\vec a$")
ax.plot(*P, "o", color=INK)
ax.set_xlim(-2.6, 3.0)
ax.set_ylim(-0.3, 3.2)
bare(ax)
save(fig)
