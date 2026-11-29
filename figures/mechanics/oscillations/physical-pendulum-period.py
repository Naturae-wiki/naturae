"""Physical pendulum period vs pivot distance. Used by content/mechanics/oscillations/physical-pendulum.md.

Run: python figures/mechanics/oscillations/physical-pendulum-period.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

d = np.linspace(0.08, 3, 400)  # in units of the radius of gyration k
fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.plot(d, np.sqrt(d + 1 / d), color=BLUE)
ax.axvline(1, color=INK, lw=0.6, ls=":")
ax.text(1.05, 2.6, "$d = k$")
ax.set(xlabel="pivot distance $d / k$", ylabel=r"$T$ (units of $2\pi\sqrt{k/g}$)", ylim=(1, 3.7))
save(fig)
