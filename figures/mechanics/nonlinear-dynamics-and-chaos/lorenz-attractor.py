"""The Lorenz attractor. Used by content/mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md.

Run: python figures/mechanics/nonlinear-dynamics-and-chaos/lorenz-attractor.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

from scipy.integrate import solve_ivp  # noqa: E402
s, b, r = 10, 8 / 3, 28
sol = solve_ivp(lambda t, u: [s * (u[1] - u[0]), u[0] * (r - u[2]) - u[1], u[0] * u[1] - b * u[2]],
                (0, 60), [1, 1, 1], t_eval=np.linspace(5, 60, 12000), rtol=1e-9)
fig, ax = plt.subplots(figsize=(5, 4))
ax.plot(sol.y[0], sol.y[2], color=BLUE, lw=0.4)
ax.set(xlabel="$x$", ylabel="$z$")
save(fig)
