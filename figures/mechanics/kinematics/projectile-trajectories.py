"""Projectile trajectories for several launch angles. Used by content/mechanics/kinematics/projectile-motion.md.

Run: python figures/mechanics/kinematics/projectile-trajectories.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, v0 = 9.81, 20.0
fig, ax = plt.subplots()
for deg, col, ls in [(15, OCHRE, "-"), (30, BLUE, "-"), (45, INK, "-"), (60, BLUE, "--"), (75, RED, "-")]:
    th = np.radians(deg)
    t = np.linspace(0, 2 * v0 * np.sin(th) / g, 200)
    ax.plot(v0 * np.cos(th) * t, v0 * np.sin(th) * t - g * t**2 / 2, color=col, ls=ls, label=f"{deg}°")
ax.set(xlabel="$x$ (m)", ylabel="$y$ (m)", ylim=(0, None))
ax.set_aspect("equal")
ax.legend(title=r"$v_0 = 20$ m/s", ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.25))
save(fig)
