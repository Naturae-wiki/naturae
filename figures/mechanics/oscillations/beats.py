"""Beats from two close frequencies. Used by content/mechanics/oscillations/superposition-of-harmonic-motions.md.

Run: python figures/mechanics/oscillations/beats.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

t = np.linspace(0, 2, 4000)
f1, f2 = 20, 22
y = np.cos(2 * np.pi * f1 * t) + np.cos(2 * np.pi * f2 * t)
env = 2 * np.abs(np.cos(np.pi * (f2 - f1) * t))
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.plot(t, y, color=BLUE, lw=0.8)
ax.plot(t, env, color=RED, lw=1.5)
ax.plot(t, -env, color=RED, lw=1.5)
ax.set(xlabel="$t$ (s)", yticks=[])
ax.text(0.27, 2.2, r"$f_{beat} = f_2 - f_1$", color=RED)
save(fig)
