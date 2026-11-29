"""Vapour pressure of water (Clausius-Clapeyron with constant L). Used by content/thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/vapour-pressure.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

R, L, T0, p0 = 8.314, 40.7e3, 373.15, 101.325
T = np.linspace(273, 393, 200)
p = p0 * np.exp(-L / R * (1 / T - 1 / T0))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3))
a1.plot(T - 273.15, p, color=BLUE)
a1.set(xlabel=r"$T$ ($^\circ$C)", ylabel="$p$ (kPa)")
a2.plot(1000 / T, np.log(p), color=RED)
a2.set(xlabel=r"$1000/T$ (K$^{-1}$)", ylabel=r"$\ln(p/\mathrm{kPa})$")
fig.tight_layout()
save(fig)
