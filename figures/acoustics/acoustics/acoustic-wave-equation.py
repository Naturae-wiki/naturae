"""Snapshot of a harmonic sound wave: displaced fluid parcels, pressure and displacement.
Used by content/acoustics/acoustics/acoustic-wave-equation.md.

Run: python figures/acoustics/acoustics/acoustic-wave-equation.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

# Wave travelling in +x, seen at t = 0, with wavelength 1:
#   p'  =  p_m cos(kx)        (pressure, and v = p'/(rho0 c) in phase with it)
#   xi  = -xi_m sin(kx)       (displacement, a quarter cycle behind)
k = 2 * np.pi
xi_m = 0.085  # displacement amplitude, exaggerated for visibility (in wavelengths)
x_max = 2.0

fig, (top, bot) = plt.subplots(2, 1, figsize=(6.4, 4.2), sharex=True,
                               gridspec_kw=dict(height_ratios=[1, 1.4], hspace=0.12))

# Top: parcels that were evenly spaced, now moved by xi(x0)
x0 = np.arange(0.0, x_max + 1e-9, 1 / 20)
for row in range(5):
    top.plot(x0 - xi_m * np.sin(k * x0), np.full_like(x0, row), "o", color=INK, ms=3.6)
top.set(ylim=(-0.8, 4.8), yticks=[])
top.spines["left"].set_visible(False)
top.spines["bottom"].set_visible(False)
top.tick_params(bottom=False)
for xc in (0.0, 1.0, 2.0):
    top.text(xc, 5.0, "C", ha="center", va="bottom", fontsize=10)
for xr in (0.5, 1.5):
    top.text(xr, 5.0, "R", ha="center", va="bottom", fontsize=10)
arrow(top, (1.62, -0.55), (0.3, 0), color=INK, lw=1.4)
top.text(1.95, -0.55, "$c$", va="center")

# Bottom: pressure (solid) and displacement (dashed)
x = np.linspace(0, x_max, 241)
bot.axhline(0, color=INK, lw=0.6)
bot.plot(x, np.cos(k * x), color=RED, label=r"pressure $p'$ (and velocity $v$)")
bot.plot(x, -np.sin(k * x), color=BLUE, ls="--", label=r"displacement $\xi$")
bot.set(ylim=(-1.35, 1.75), yticks=[], xticks=[0, 0.5, 1, 1.5, 2])
bot.set_xticklabels(["0", r"$\lambda/2$", r"$\lambda$", r"$3\lambda/2$", r"$2\lambda$"])
bot.set_xlabel("$x$")
bot.legend(loc="upper center", ncol=2, fontsize=9.5)

save(fig)
