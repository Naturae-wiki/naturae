"""Acceleration as the slope of v(t). Used by content/mechanics/kinematics/acceleration.md.

Run: python figures/mechanics/kinematics/acceleration-slope.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 10, 400)
v = 4 * np.sin(0.5 * t) + 0.3 * t
fig, ax = plt.subplots()
ax.plot(t, v, color=INK)
for t0, col in [(1.0, BLUE), (6.5, RED)]:
    v0 = 4 * np.sin(0.5 * t0) + 0.3 * t0
    a0 = 2 * np.cos(0.5 * t0) + 0.3
    tt = np.array([t0 - 1.3, t0 + 1.3])
    ax.plot(tt, v0 + a0 * (tt - t0), color=col)
    ax.plot([t0], [v0], "o", color=col)
    ax.annotate(f"slope $a = {a0:.1f}$", (t0, v0), xytext=(8, 12 if a0 > 0 else -22),
                textcoords="offset points", color=col)
ax.axhline(0, color=INK, lw=0.6)
ax.set_xlabel("$t$")
ax.set_ylabel("$v$")
ax.set_xticks([])
ax.set_yticks([])
save(fig)
