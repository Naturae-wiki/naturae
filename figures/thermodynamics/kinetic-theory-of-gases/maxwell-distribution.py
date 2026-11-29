"""Maxwell speed distribution of N2. Used by content/thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md.

Run: python figures/thermodynamics/kinetic-theory-of-gases/maxwell-distribution.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

k, m = 1.381e-23, 28 * 1.6605e-27
v = np.linspace(0, 2000, 400)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for T, col in [(100, BLUE), (300, GREEN), (1000, RED)]:
    f = 4 * np.pi * (m / (2 * np.pi * k * T)) ** 1.5 * v**2 * np.exp(-m * v**2 / (2 * k * T))
    ax.plot(v, f * 1e3, color=col, label=f"{T} K")
ax.set(xlabel="speed $v$ (m/s)", ylabel=r"$f(v)$ (s/km)")
ax.legend()
save(fig)
