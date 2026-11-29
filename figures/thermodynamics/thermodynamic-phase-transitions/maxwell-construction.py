"""Equal-area Maxwell construction. Used by content/thermodynamics/thermodynamic-phase-transitions/maxwell-construction.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/maxwell-construction.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

from scipy.optimize import brentq  # noqa: E402
Tr = 0.9
p = lambda v: 8 * Tr / (3 * v - 1) - 3 / v**2  # noqa: E731
def mismatch(ps):
    r = np.roots([3 * ps, -(ps + 8 * Tr), 9, -3])
    r = np.sort(r[np.isreal(r)].real)
    vl, vg = r[0], r[-1]
    vv = np.linspace(vl, vg, 2000)
    return np.trapezoid(p(vv) - ps, vv), vl, vg
ps = brentq(lambda x: mismatch(x)[0], 0.45, 0.70)
_, vl, vg = mismatch(ps)
v = np.linspace(0.45, 5, 800)
fig, ax = plt.subplots(figsize=(5.5, 3.6))
ax.plot(v, p(v), color=BLUE)
vv = np.linspace(vl, vg, 400)
ax.fill_between(vv, p(vv), ps, where=p(vv) < ps, color=RED, alpha=0.3)
ax.fill_between(vv, p(vv), ps, where=p(vv) > ps, color=GREEN, alpha=0.3)
ax.plot([vl, vg], [ps, ps], color=INK)
ax.text(vg + 0.1, ps + 0.03, r"$p_v$")
ax.set(xlabel="$v / v_c$", ylabel="$p / p_c$", xlim=(0.4, 5), ylim=(0, 1.3))
save(fig)
