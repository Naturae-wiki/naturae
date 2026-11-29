"""Random zig-zag path between collisions. Used by content/thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md.

Run: python figures/thermodynamics/kinetic-theory-of-gases/mean-free-path.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

rng = np.random.default_rng(7)
P = [np.array([0.0, 0.0])]
for _ in range(10):
    while True:  # random steps, kept inside the frame
        L, a = rng.exponential(1.0) + 0.3, rng.uniform(0, 2 * np.pi)
        q = P[-1] + L * np.array([np.cos(a), np.sin(a)])
        if abs(q[0]) < 3 and abs(q[1]) < 2:
            break
    P.append(q)
P = np.array(P)
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.plot(P[:, 0], P[:, 1], color=BLUE)
for p, p_prev in zip(P[1:-1], P[:-2]):
    d = (p - p_prev) / np.linalg.norm(p - p_prev)
    ax.add_patch(plt.Circle(p + 0.18 * d, 0.15, fc="#e8e2d8", ec=INK, lw=0.8))
ax.plot(*P[0], "o", color=RED)
ax.text(P[0, 0] + 0.1, P[0, 1] - 0.35, "start", color=RED)
ax.set_xlim(-3.3, 3.3)
ax.set_ylim(-2.3, 2.3)
bare(ax)
save(fig)
