"""Tip-to-tail and parallelogram addition of two vectors. Used by content/geometry/vector-algebra/vector-addition.md.

Run: python figures/geometry/vector-algebra/vector-addition.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve()
FIGURES = next(p for p in HERE.parents if p.name == "figures")
plt.style.use(FIGURES / "naturae.mplstyle")
INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"


def arrow(ax, start, vec, color=INK, **kw):
    ax.annotate("", xy=(start[0] + vec[0], start[1] + vec[1]), xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2, shrinkA=0, shrinkB=0, **kw))


def bare(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def save(fig):
    fig.savefig(HERE.with_suffix(".svg"), metadata={"Date": None})


fig, ax = plt.subplots(figsize=(6, 3.6))
A, B = np.array([3.0, 0.8]), np.array([1.0, 2.0])
O = np.array([0.0, 0.0])
arrow(ax, O, A, BLUE)
arrow(ax, A, B, RED)
arrow(ax, O, B, RED, linestyle="--")
arrow(ax, B, A, BLUE, linestyle="--")
arrow(ax, O, A + B, INK)
ax.text(1.5, -0.25, r"$\vec A$", color=BLUE)
ax.text(3.7, 1.7, r"$\vec B$", color=RED)
ax.text(0.15, 1.2, r"$\vec B$", color=RED)
ax.text(2.0, 2.75, r"$\vec A$", color=BLUE)
ax.text(1.55, 1.75, r"$\vec A+\vec B$", color=INK, rotation=36)
ax.set_xlim(-0.3, 4.4)
ax.set_ylim(-0.5, 3.1)
bare(ax)
save(fig)
