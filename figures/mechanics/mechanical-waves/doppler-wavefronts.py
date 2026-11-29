"""Wavefronts from a moving source. Used by content/mechanics/mechanical-waves/doppler-effect.md.

Run: python figures/mechanics/mechanical-waves/doppler-wavefronts.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

v, vs = 1.0, 0.5
fig, ax = plt.subplots(figsize=(5.5, 3.6))
for k in range(6):
    t_emit = -k * 1.0
    c = vs * t_emit
    r = v * (0 - t_emit)
    ax.add_patch(plt.Circle((c, 0), r, fill=False, ec=BLUE, lw=1))
ax.plot(0, 0, "o", color=RED)
arrow(ax, (0, 0), (0.9, 0), RED)
ax.text(0.15, 0.2, "$v_s$", color=RED)
ax.text(3.3, 1.6, "higher $f$")
ax.text(-7.2, 1.6, "lower $f$")
ax.set_xlim(-8, 5.5)
ax.set_ylim(-5.2, 5.2)
bare(ax)
save(fig)
