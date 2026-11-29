"""Speed and period of circular Earth orbits vs altitude. Used by content/mechanics/gravitation-and-central-forces/circular-orbits.md.

Run: python figures/mechanics/gravitation-and-central-forces/circular-orbit-speed.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

GM, R = 3.986e14, 6.371e6
h = np.logspace(5, 8, 300)
r = R + h
v = np.sqrt(GM / r) / 1e3
T = 2 * np.pi * np.sqrt(r**3 / GM) / 3600
fig, a1 = plt.subplots(figsize=(6, 3.4))
a1.semilogx(h / 1e3, v, color=BLUE)
a1.set(xlabel="altitude (km)", ylabel="speed (km/s)")
a1.yaxis.label.set_color(BLUE)
a2 = a1.twinx()
a2.semilogx(h / 1e3, T, color=RED)
a2.set_ylabel("period (h)", color=RED)
a2.spines["right"].set_visible(True)
a2.axhline(23.93, color=RED, lw=0.6, ls=":")
a2.text(120, 26, "1 sidereal day", color=RED)
save(fig)
