"""Resonance curves for several Q. Used by content/mechanics/oscillations/quality-factor.md.

Run: python figures/mechanics/oscillations/quality-factor.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

w = np.linspace(0.01, 2, 1000)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for Q, col in [(2, OCHRE), (5, BLUE), (20, RED)]:
    A = 1 / np.sqrt((1 - w**2) ** 2 + (w / Q) ** 2)
    ax.plot(w, A, color=col, label=f"$Q = {Q}$")
ax.set(xlabel=r"$\omega / \omega_0$", ylabel=r"amplitude / $(F_0/k)$", ylim=(0, 22))
ax.legend()
save(fig)
