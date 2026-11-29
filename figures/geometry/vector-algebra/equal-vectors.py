"""Equal vectors drawn at different places, and the opposite vector. Used by content/geometry/vector-algebra/vectors.md.

Run: python figures/geometry/vector-algebra/equal-vectors.py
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


fig, ax = plt.subplots(figsize=(6, 3))
A = np.array([2.0, 1.0])
for start in [(0, 0), (2.8, 0.6), (5.4, -0.2)]:
    arrow(ax, start, A, BLUE)
    ax.text(start[0] + A[0] / 2 - 0.15, start[1] + A[1] / 2 + 0.25, r"$\vec A$", color=BLUE)
arrow(ax, (10.2, 0.8), -A, RED)
ax.text(9.0, 0.6, r"$-\vec A$", color=RED)
ax.set_xlim(-0.3, 10.6)
ax.set_ylim(-0.6, 2.0)
bare(ax)
save(fig)
