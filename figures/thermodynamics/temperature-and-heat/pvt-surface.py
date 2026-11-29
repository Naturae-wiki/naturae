"""p-V-T surface of an ideal gas. Used by content/thermodynamics/temperature-and-heat/equations-of-state.md.

Run: python figures/thermodynamics/temperature-and-heat/pvt-surface.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

V, T = np.meshgrid(np.linspace(0.5, 4, 40), np.linspace(1, 4, 40))
fig = plt.figure(figsize=(5, 4))
ax = fig.add_subplot(projection="3d")
ax.plot_surface(V, T, T / V, cmap="Blues", alpha=0.8, linewidth=0)
for t in (1.5, 2.5, 3.5):
    v = np.linspace(0.5, 4, 100)
    ax.plot(v, np.full_like(v, t), t / v, color=RED, lw=1.5)
ax.set(xlabel="$V$", ylabel="$T$", zlabel="$p$", xticks=[], yticks=[], zticks=[])
ax.view_init(elev=25, azim=-60)
save(fig)
