"""Height and vertical velocity for a vertical throw. Used by content/mechanics/kinematics/free-fall.md.

Run: python figures/mechanics/kinematics/vertical-throw.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

g, v0 = 9.81, 15.0
t = np.linspace(0, 2 * v0 / g, 200)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3))
a1.plot(t, v0 * t - g * t**2 / 2, color=BLUE)
a1.axvline(v0 / g, color=INK, lw=0.7, ls=":")
a1.set(xlabel="$t$ (s)", ylabel="$y$ (m)")
a1.annotate(f"$h_{{max}} = {v0**2 / (2 * g):.1f}$ m", (v0 / g, v0**2 / (2 * g)), xytext=(5, -15), textcoords="offset points")
a2.plot(t, v0 - g * t, color=RED)
a2.axhline(0, color=INK, lw=0.7)
a2.axvline(v0 / g, color=INK, lw=0.7, ls=":")
a2.set(xlabel="$t$ (s)", ylabel="$v_y$ (m/s)")
fig.tight_layout()
save(fig)
