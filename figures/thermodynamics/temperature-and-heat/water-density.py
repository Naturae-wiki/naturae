"""Density of water near 4 C. Used by content/thermodynamics/temperature-and-heat/thermal-expansion.md.

Run: python figures/thermodynamics/temperature-and-heat/water-density.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(0, 12, 200)
# empirical polynomial fit near the maximum (kg/m^3), within 0.01 kg/m^3 of tabulated values for 0-12 C
rho = 999.972 - 0.0080 * (T - 3.98) ** 2 + 0.00006 * (T - 3.98) ** 3
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(T, rho, color=BLUE)
ax.axvline(3.98, color=INK, lw=0.6, ls=":")
ax.set(xlabel=r"temperature ($^\circ$C)", ylabel=r"density (kg/m$^3$)")
ax.ticklabel_format(useOffset=False)
save(fig)
