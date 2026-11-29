"""Average velocity as the slope of a chord of x(t), instantaneous velocity as the slope
of the tangent. Used by content/mechanics/kinematics/velocity.md.

Run: python figures/mechanics/kinematics/velocity-secant-tangent.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve()
FIGURES = next(p for p in HERE.parents if p.name == "figures")
plt.style.use(FIGURES / "naturae.mplstyle")


def x(t):
    """Position along a line (arbitrary units): speeds up, then slows down."""
    return 0.5 + 1.6 * t - 0.18 * t**2 + 0.004 * t**3


def v(t):
    return 1.6 - 0.36 * t + 0.012 * t**2


t = np.linspace(0, 6, 300)
t1, t2 = 1.2, 4.2
ink, red, blue = "#2b2724", "#8C3B2E", "#2F5D7C"

fig, ax = plt.subplots()
ax.plot(t, x(t), color=ink, label="position $x(t)$")

# Chord t1 -> t2: its slope is the average velocity over [t1, t2].
slope_avg = (x(t2) - x(t1)) / (t2 - t1)
tc = np.array([t1 - 0.6, t2 + 0.6])
ax.plot(tc, x(t1) + slope_avg * (tc - t1), color=red, linestyle="--",
        label=r"chord: slope $= v_\mathrm{avg}$")

# Tangent at t1: its slope is the instantaneous velocity v(t1).
tt = np.array([t1 - 1.0, t1 + 1.7])
ax.plot(tt, x(t1) + v(t1) * (tt - t1), color=blue,
        label=r"tangent: slope $= v(t_1)$")

for ti, name in ((t1, "t_1"), (t2, "t_2")):
    ax.plot([ti], [x(ti)], "o", color=ink, zorder=5)
    ax.plot([ti, ti], [0, x(ti)], color=ink, linewidth=0.7, linestyle=":")
    ax.annotate(f"${name}$", (ti, 0), xytext=(0, -16), textcoords="offset points",
                ha="center", va="top")

# Δt and Δx on the chord's triangle.
ax.plot([t1, t2], [x(t1), x(t1)], color=red, linewidth=0.9)
ax.plot([t2, t2], [x(t1), x(t2)], color=red, linewidth=0.9)
ax.annotate(r"$\Delta t$", ((t1 + t2) / 2, x(t1)), xytext=(0, -6),
            textcoords="offset points", ha="center", va="top", color=red)
ax.annotate(r"$\Delta x$", (t2, (x(t1) + x(t2)) / 2), xytext=(6, 0),
            textcoords="offset points", ha="left", va="center", color=red)

ax.set_xlim(0, 6)
ax.set_ylim(0, 5)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("time $t$")
ax.set_ylabel("position $x$")
ax.legend(loc="lower right")

fig.savefig(HERE.with_suffix(".svg"), metadata={"Date": None})
