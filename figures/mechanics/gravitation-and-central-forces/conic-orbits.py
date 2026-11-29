"""Orbits with same perihelion and increasing energy. Used by content/mechanics/gravitation-and-central-forces/orbital-energy.md.

Run: python figures/mechanics/gravitation-and-central-forces/conic-orbits.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

p0 = 1.0  # perihelion distance
fig, ax = plt.subplots(figsize=(5.5, 4))
for e, col, lab in [(0.0, INK, "circle"), (0.6, BLUE, "ellipse"), (1.0, GREEN, "parabola"), (1.5, RED, "hyperbola")]:
    p = p0 * (1 + e)
    lim = np.pi if e < 1 else np.arccos(-1 / e) - 0.05
    th = np.linspace(-lim, lim, 600)
    r = p / (1 + e * np.cos(th))
    ok = r < 8
    ax.plot((r * np.cos(th))[ok], (r * np.sin(th))[ok], color=col, label=f"{lab}, $e = {e:g}$")
ax.plot(0, 0, "o", color=OCHRE, ms=9)
ax.set_xlim(-5, 1.6)
ax.set_ylim(-3.5, 3.5)
bare(ax)
ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=9)
save(fig)
