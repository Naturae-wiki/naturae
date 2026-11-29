"""Field lines of two masses. Used by content/mechanics/gravitation-and-central-forces/gravitational-field.md.

Run: python figures/mechanics/gravitation-and-central-forces/gravitational-field-lines.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x, y = np.meshgrid(np.linspace(-3, 3, 300), np.linspace(-2, 2, 200))
gx, gy = np.zeros_like(x), np.zeros_like(y)
for (cx, m) in [(-1.0, 1.0), (1.2, 0.35)]:
    dx, dy = x - cx, y
    r3 = (dx**2 + dy**2) ** 1.5 + 1e-3
    gx -= m * dx / r3
    gy -= m * dy / r3
fig, ax = plt.subplots(figsize=(6, 4))
ax.streamplot(x, y, gx, gy, color=BLUE, density=1.2, linewidth=0.8, arrowsize=0.8)
ax.add_patch(plt.Circle((-1.0, 0), 0.18, color=INK))
ax.add_patch(plt.Circle((1.2, 0), 0.11, color=INK))
ax.set_xlim(-3, 3)
ax.set_ylim(-2, 2)
bare(ax)
save(fig)
