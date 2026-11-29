"""Constant-volume gas thermometer extrapolation to absolute zero. Used by content/thermodynamics/temperature-and-heat/thermometry.md.

Run: python figures/thermodynamics/temperature-and-heat/gas-thermometer.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(-273.15, 150, 200)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for s, col in [(1.0, BLUE), (0.7, RED), (0.45, GREEN)]:
    p = s * (T + 273.15) / 273.15
    ax.plot(T[T > -200], p[T > -200], color=col)
    ax.plot(T[T <= -200], p[T <= -200], color=col, ls=":")
ax.axvline(-273.15, color=INK, lw=0.6)
ax.text(-268, 1.3, r"$-273.15\,^\circ$C")
ax.set(xlabel=r"temperature ($^\circ$C)", ylabel="pressure (arb. units)", ylim=(0, 1.6), xlim=(-290, 160))
save(fig)
