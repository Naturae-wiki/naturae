"""Molar heat capacity of H2 vs temperature (schematic, from rotational and vibrational freezing). Used by content/thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md.

Run: python figures/thermodynamics/kinetic-theory-of-gases/hydrogen-heat-capacity.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.logspace(1, 4, 400)
rot = 1 / (1 + np.exp(-4 * (np.log(T) - np.log(170))))  # smooth step for rotation (schematic)
xv = 6000 / T
vib = xv**2 * np.exp(-xv) / (-np.expm1(-xv)) ** 2  # Einstein function, overflow-safe form
cv = 1.5 + rot + vib
fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.semilogx(T, cv, color=BLUE)
for y, lab in [(1.5, r"$\frac{3}{2}R$"), (2.5, r"$\frac{5}{2}R$"), (3.5, r"$\frac{7}{2}R$")]:
    ax.axhline(y, color=INK, lw=0.5, ls=":")
    ax.text(11, y + 0.05, lab)
ax.text(30, 1.65, "translation")
ax.text(400, 2.65, "+ rotation")
ax.text(4000, 3.2, "+ vibration")
ax.set(xlabel="$T$ (K)", ylabel="$C_V / R$", ylim=(1, 4))
save(fig)
