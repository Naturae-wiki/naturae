"""Binomial count of microstates for N = 100. Used by content/thermodynamics/second-law/entropy-and-irreversibility.md.

Run: python figures/thermodynamics/second-law/microstates-binomial.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

from math import comb  # noqa: E402
N = 100
n = np.arange(N + 1)
W = np.array([comb(N, k) for k in n], dtype=float)
fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.bar(n, W / W.max(), color=BLUE, width=0.9)
ax.set(xlabel="molecules in the left half, $n$", ylabel=r"$\Omega(n)/\Omega_{max}$")
ax.text(2, 0.8, r"$\Omega(0) / \Omega(50) \approx 10^{-29}$")
save(fig)
