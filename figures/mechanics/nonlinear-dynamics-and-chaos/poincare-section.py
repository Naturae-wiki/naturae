"""Stroboscopic sections of a driven damped pendulum. Used by content/mechanics/nonlinear-dynamics-and-chaos/poincare-sections.md.

Run: python figures/mechanics/nonlinear-dynamics-and-chaos/poincare-section.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

from scipy.integrate import solve_ivp  # noqa: E402
w, q = 2 / 3, 2.0
fig, axs = plt.subplots(1, 2, figsize=(7.5, 3.4))
for ax, F, title in [(axs[0], 0.9, "periodic ($F = 0.9$)"), (axs[1], 1.15, "chaotic ($F = 1.15$)")]:
    f = lambda t, y: [y[1], -y[1] / q - np.sin(y[0]) + F * np.cos(w * t)]  # noqa: E731
    T = 2 * np.pi / w
    ts = np.arange(200, 2200) * T
    sol = solve_ivp(f, (0, ts[-1]), [0.2, 0.0], t_eval=ts, rtol=1e-8, atol=1e-8)
    th = (sol.y[0] + np.pi) % (2 * np.pi) - np.pi
    ax.plot(th, sol.y[1], ".", ms=1.5 if F > 1 else 8, color=BLUE)
    ax.set(title=title, xlabel=r"$\theta$", ylabel=r"$\dot\theta$", xlim=(-np.pi, np.pi), ylim=(-1.0, 3.2))
fig.tight_layout()
save(fig)
