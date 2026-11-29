"""A vector in the plane and its Cartesian components. Used by content/geometry/vector-algebra/vector-components.md.

Run: python figures/geometry/vector-algebra/vector-components.py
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


fig, ax = plt.subplots(figsize=(5, 3.6))
A = np.array([3.0, 2.0])
ax.axhline(0, color=INK, lw=0.8)
ax.axvline(0, color=INK, lw=0.8)
arrow(ax, (0, 0), A, INK)
arrow(ax, (0, 0), (A[0], 0), BLUE)
arrow(ax, (0, 0), (0, A[1]), RED)
ax.plot([A[0], A[0]], [0, A[1]], ":", color=INK, lw=1)
ax.plot([0, A[0]], [A[1], A[1]], ":", color=INK, lw=1)
th = np.linspace(0, np.arctan2(A[1], A[0]), 30)
ax.plot(0.8 * np.cos(th), 0.8 * np.sin(th), color=INK, lw=1)
ax.text(0.9, 0.18, r"$\theta$")
ax.text(1.3, 1.25, r"$\vec A$")
ax.text(1.3, -0.35, r"$A_x = A\cos\theta$", color=BLUE)
ax.text(-1.55, 1.0, r"$A_y = A\sin\theta$", color=RED)
ax.text(3.45, -0.1, "$x$")
ax.text(-0.1, 2.45, "$y$")
ax.set_xlim(-1.7, 3.7)
ax.set_ylim(-0.6, 2.6)
bare(ax)
save(fig)
