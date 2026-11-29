"""Heating curve of water from ice to steam. Used by content/thermodynamics/temperature-and-heat/latent-heat.md.

Run: python figures/thermodynamics/temperature-and-heat/heating-curve.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

m, ci, cw, cs, Lf, Lv = 1.0, 2.09, 4.186, 2.01, 334, 2256  # kJ
Q = [0]; T = [-20]
for dq, t in [(m * ci * 20, 0), (Lf, 0), (m * cw * 100, 100), (Lv, 100), (m * cs * 20, 120)]:
    Q.append(Q[-1] + dq); T.append(t)
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(np.array(Q) / 1000, T, color=RED)
ax.text(0.12, 5, "melting", fontsize=9)
ax.text(1.5, 105, "boiling", fontsize=9)
ax.set(xlabel="heat added per kg (MJ)", ylabel=r"temperature ($^\circ$C)")
save(fig)
