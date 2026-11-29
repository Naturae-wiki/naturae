"""Bent resonance curve of a hardening Duffing oscillator. Used by content/mechanics/nonlinear-dynamics-and-chaos/duffing-oscillator.md.

Run: python figures/mechanics/nonlinear-dynamics-and-chaos/duffing-resonance.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, beta, F = 0.08, 0.12, 0.3
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for FF, col in [(0.05, OCHRE), (F, BLUE)]:
    pts = []
    for A in np.linspace(0.01, 4.5, 3000):
        # A^2[(1 - w^2 + 3/4 beta A^2)^2 + g^2 w^2] = FF^2 -> quadratic in W = w^2
        c = 1 + 0.75 * beta * A**2
        a2, a1, a0 = 1.0, -2 * c + g**2, c**2 - (FF / A) ** 2
        disc = a1**2 - 4 * a2 * a0
        if disc >= 0:
            for W in [(-a1 + sgn * np.sqrt(disc)) / 2 for sgn in (1, -1)]:
                if W > 0:
                    pts.append((np.sqrt(W), A))
    pts = np.array(pts)
    ax.plot(pts[:, 0], pts[:, 1], ".", ms=1, color=col)

ax.set(xlabel=r"driving frequency $\omega / \omega_0$", ylabel="amplitude $A$", xlim=(0.6, 2.2), ylim=(0, 4.2))
save(fig)
