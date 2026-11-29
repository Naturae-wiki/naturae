"""Energy curves on the angular-momentum sphere. Used by content/mechanics/rigid-body/torque-free-rigid-body.md.

Run: python figures/mechanics/rigid-body/intermediate-axis.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

I1, I2, I3 = 1.0, 2.0, 3.0
# Energy 2K = L1^2/I1 + L2^2/I2 + L3^2/I3 on the unit sphere |L| = 1, contoured on a lat-long grid.
th, ph = np.meshgrid(np.linspace(0, np.pi, 300), np.linspace(-np.pi, np.pi, 600))
L1, L2, L3 = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)
E = L1**2 / I1 + L2**2 / I2 + L3**2 / I3
levels = [0.36, 0.40, 0.45, 0.5, 0.6, 0.72, 0.85]
cs = plt.figure().add_subplot().contour(th, ph, E, levels=levels)
plt.close("all")
view = np.array([np.cos(np.radians(20)) * np.cos(np.radians(35)), np.cos(np.radians(20)) * np.sin(np.radians(35)), np.sin(np.radians(20))])
fig = plt.figure(figsize=(4.8, 4.8))
ax = fig.add_subplot(projection="3d")
tt = np.linspace(0, 2 * np.pi, 200)
for a in np.linspace(0, np.pi, 7):  # faint meridians for the sphere
    ax.plot(np.cos(tt) * np.cos(a), np.cos(tt) * np.sin(a), np.sin(tt), color="#e0d9ce", lw=0.5)
for lev, segs in zip(cs.levels, cs.allsegs):
    for seg in segs:
        t_, p_ = seg[:, 0], seg[:, 1]
        P = np.stack([np.sin(t_) * np.cos(p_), np.sin(t_) * np.sin(p_), np.cos(t_)])
        front = P.T @ view > -0.05
        P = np.where(front, P, np.nan)
        ax.plot(*P, color=RED if abs(lev - 0.5) < 1e-9 else BLUE, lw=1.8 if abs(lev - 0.5) < 1e-9 else 1.2)
for vec, lab in [((1.2, 0, 0), "$I_1$ (stable)"), ((0, 1.1, -0.15), "$I_2$"), ((0, 0, 1.2), "$I_3$ (stable)")]:
    ax.text(*vec, lab)
ax.set_box_aspect((1, 1, 1))
ax.set_axis_off()
ax.view_init(elev=20, azim=35)
save(fig)
