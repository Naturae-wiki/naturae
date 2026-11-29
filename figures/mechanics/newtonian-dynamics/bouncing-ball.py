"""Height of a bouncing ball with e = 0.8. Used by content/mechanics/newtonian-dynamics/coefficient-of-restitution.md.

Run: python figures/mechanics/newtonian-dynamics/bouncing-ball.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, e, h0 = 9.81, 0.8, 1.0
ts, ys = [], []
t0 = np.sqrt(2 * h0 / g)
t = np.linspace(0, t0, 100)
ts.append(t); ys.append(h0 - g * t**2 / 2)
v, start = e * g * t0, t0
for _ in range(8):
    T = 2 * v / g
    t = np.linspace(0, T, 100)
    ts.append(start + t); ys.append(v * t - g * t**2 / 2)
    start += T; v *= e
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(np.concatenate(ts), np.concatenate(ys), color=BLUE)
ax.set(xlabel="$t$ (s)", ylabel="height (m)", ylim=(0, 1.05))
save(fig)
