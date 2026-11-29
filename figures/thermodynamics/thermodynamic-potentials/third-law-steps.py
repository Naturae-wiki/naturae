"""Entropy curves of a paramagnet converging at T = 0, with cooling steps. Used by content/thermodynamics/thermodynamic-potentials/third-law.md.

Run: python figures/thermodynamics/thermodynamic-potentials/third-law-steps.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(0.001, 1, 400)
def s(T, B):
    x = B / np.asarray(T)
    return np.log(2 * np.cosh(x)) - x * np.tanh(x)
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(T, s(T, 0.05), color=BLUE, label="low field")
ax.plot(T, s(T, 0.25), color=RED, label="high field")
Tk = 0.8
for _ in range(4):
    s_hi = s(Tk, 0.25)
    ax.plot([Tk, Tk], [s(Tk, 0.05), s_hi], color=INK, lw=1)
    Tn = 0.05 / 0.25 * Tk  # adiabatic demagnetization keeps B/T fixed
    ax.plot([Tk, Tn], [s_hi, s_hi], color=INK, lw=1)
    Tk = Tn
ax.set(xlabel="$T$", ylabel="$S / Nk_B$", xticks=[0], yticks=[0, np.log(2)], yticklabels=["0", "$\\ln 2$"], xlim=(0, 1))
ax.legend(loc="lower right")
save(fig)
