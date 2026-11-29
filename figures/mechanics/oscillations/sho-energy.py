"""Kinetic and potential energy of a harmonic oscillator. Used by content/mechanics/oscillations/energy-of-the-harmonic-oscillator.md.

Run: python figures/mechanics/oscillations/sho-energy.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 1, 400)
fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.plot(t, np.cos(2 * np.pi * t) ** 2, color=BLUE, label="$U$")
ax.plot(t, np.sin(2 * np.pi * t) ** 2, color=RED, label="$K$")
ax.plot(t, np.ones_like(t), color=INK, label="$E = K + U$")
ax.set(xlabel="$t / T$", ylabel="energy / $E$", ylim=(0, 1.25))
ax.legend(ncol=3, loc="upper center")
save(fig)
