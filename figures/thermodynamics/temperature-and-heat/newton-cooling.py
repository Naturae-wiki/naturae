"""Exponential approach to ambient temperature. Used by content/thermodynamics/temperature-and-heat/convection.md.

Run: python figures/thermodynamics/temperature-and-heat/newton-cooling.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 90, 300)
tau = 24.7
fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.plot(t, 20 + 60 * np.exp(-t / tau), color=RED)
ax.axhline(20, color=INK, lw=0.6, ls=":")
ax.axvline(tau, color=INK, lw=0.6, ls=":")
ax.text(tau + 1, 70, r"$\tau = C/(hA)$")
ax.set(xlabel="time (min)", ylabel=r"temperature ($^\circ$C)", ylim=(0, 85))
save(fig)
