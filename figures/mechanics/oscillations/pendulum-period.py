"""Pendulum period vs amplitude. Used by content/mechanics/oscillations/large-amplitude-pendulum.md.

Run: python figures/mechanics/oscillations/pendulum-period.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

from scipy.special import ellipk  # noqa: E402
deg = np.linspace(0.1, 175, 400)
k = np.sin(np.radians(deg) / 2)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(deg, 2 / np.pi * ellipk(k**2), color=BLUE, label="exact")
ax.plot(deg, 1 + np.radians(deg) ** 2 / 16, color=RED, ls="--", label=r"$1 + \theta_0^2/16$")
ax.set(xlabel=r"amplitude $\theta_0$ (degrees)", ylabel="$T / T_0$", ylim=(0.95, 2.6), xlim=(0, 180))
ax.legend()
save(fig)
