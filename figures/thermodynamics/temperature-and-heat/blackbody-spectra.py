"""Planck spectra at several temperatures. Used by content/thermodynamics/temperature-and-heat/thermal-radiation.md.

Run: python figures/thermodynamics/temperature-and-heat/blackbody-spectra.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

h, c, k = 6.626e-34, 2.998e8, 1.381e-23
lam = np.linspace(100e-9, 3000e-9, 500)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for T, col in [(3500, RED), (4500, OCHRE), (5800, BLUE)]:
    B = 2 * h * c**2 / lam**5 / (np.exp(h * c / (lam * k * T)) - 1)
    ax.plot(lam * 1e9, B / 1e13, color=col, label=f"{T} K")
    ax.plot(2.898e-3 / T * 1e9, (2 * h * c**2 / (2.898e-3 / T) ** 5 / (np.exp(h * c / (2.898e-3 * k)) - 1)) / 1e13, "o", color=col, ms=4)
ax.axvspan(380, 750, color="#efe9df")
ax.set(xlabel="wavelength (nm)", ylabel="spectral radiance (arb.)", yticks=[])
ax.legend()
save(fig)
