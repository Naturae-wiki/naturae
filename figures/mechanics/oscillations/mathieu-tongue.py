"""Instability tongue of the Mathieu equation near Omega = 2 omega0. Used by content/mechanics/oscillations/parametric-resonance.md.

Run: python figures/mechanics/oscillations/mathieu-tongue.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

h = np.linspace(0, 0.6, 200)
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.fill_betweenx(h, 2 - h / 2, 2 + h / 2, color=RED, alpha=0.25)
ax.plot(2 - h / 2, h, color=RED)
ax.plot(2 + h / 2, h, color=RED)
ax.text(2, 0.45, "unstable", ha="center", color=RED)
ax.text(1.55, 0.2, "stable")
ax.text(2.3, 0.2, "stable")
ax.set(xlabel=r"$\Omega / \omega_0$", ylabel="modulation depth $h$", xlim=(1.4, 2.6), ylim=(0, 0.6))
save(fig)
