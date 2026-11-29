"""Schematic p-T phase diagram of water. Used by content/thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/phase-diagram-water.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

fig, ax = plt.subplots(figsize=(5.5, 4))
Tt, pt = 0.0, 0.0  # schematic log-like coordinates
T = np.linspace(-3, 0, 50); ax.plot(T, 1.4 * T, color=INK)               # sublimation (steeper than vaporization)
T = np.linspace(0, 4, 50); ax.plot(T, 0.6 * T + 0.05 * T**2, color=INK)  # vaporization
ax.plot(4, 0.6 * 4 + 0.05 * 16, "o", color=RED)
ax.text(4.1, 3.0, "critical point", color=RED)
ax.plot([0, -0.35], [0, 4.5], color=INK)                                # melting, negative slope
ax.plot(0, 0, "o", color=BLUE)
ax.text(0.15, -0.45, "triple point", color=BLUE)
ax.text(-2.4, 2.5, "solid (ice)")
ax.text(1.0, 3.2, "liquid")
ax.text(1.8, 0.2, "gas")
ax.set(xlabel="$T$", ylabel="$p$", xticks=[], yticks=[], xlim=(-3, 6), ylim=(-4.4, 4.8))
save(fig)
