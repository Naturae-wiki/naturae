"""Angular velocity vector and v = omega x r. Used by content/mechanics/kinematics/angular-velocity-vector.md.

Run: python figures/mechanics/kinematics/angular-velocity-vector.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig = plt.figure(figsize=(4.5, 4.5))
ax = fig.add_subplot(projection="3d")
ax.quiver(0, 0, 0, 0, 0, 1.8, color=BLUE, linewidth=2, arrow_length_ratio=0.1)
ax.text(0.05, 0, 1.85, r"$\vec\omega$", color=BLUE)
th = np.linspace(0, 2 * np.pi, 200)
R, z = 1.0, 1.0
ax.plot(R * np.cos(th), R * np.sin(th), z, color=INK, lw=1)
ax.plot([0, R], [0, 0], [z, z], color=INK, lw=0.7, ls=":")
ax.text(0.4, 0, z + 0.08, "$R$")
ax.quiver(0, 0, 0, R, 0, z, color=INK, linewidth=1.5, arrow_length_ratio=0.08)
ax.text(0.55, 0, 0.4, r"$\vec r$")
ax.quiver(R, 0, z, 0, 0.8, 0, color=RED, linewidth=2, arrow_length_ratio=0.15)
ax.text(R - 0.9, 0.9, z + 0.25, r"$\vec v = \vec\omega\times\vec r$", color=RED)
ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_zlim(0, 2)
ax.view_init(elev=20, azim=-55)
ax.set_axis_off()
save(fig)
