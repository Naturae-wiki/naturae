"""Quasi-periodic orbit on an invariant torus. Used by content/mechanics/integrable-systems-and-perturbations/integrable-systems.md.

Run: python figures/mechanics/integrable-systems-and-perturbations/torus-orbit.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

R, r = 2.0, 0.7
t = np.linspace(0, 40, 6000)
th1, th2 = t, np.sqrt(2) * t
fig = plt.figure(figsize=(5, 3.6))
ax = fig.add_subplot(projection="3d")
u, v = np.mgrid[0:2 * np.pi:40j, 0:2 * np.pi:20j]
ax.plot_wireframe((R + r * np.cos(v)) * np.cos(u), (R + r * np.cos(v)) * np.sin(u), r * np.sin(v), color="#ddd6cb", lw=0.3)
ax.plot((R + r * np.cos(th2)) * np.cos(th1), (R + r * np.cos(th2)) * np.sin(th1), r * np.sin(th2), color=BLUE, lw=0.6)
ax.set_box_aspect((1, 1, 0.35))
ax.set_axis_off()
ax.view_init(elev=55, azim=30)
save(fig)
