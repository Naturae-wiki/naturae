"""The dot product as length times projection. Used by content/geometry/vector-algebra/dot-product.md.

Run: python figures/geometry/vector-algebra/dot-product-projection.py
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


fig, ax = plt.subplots(figsize=(5.5, 3))
A, B = np.array([4.0, 0.0]), np.array([2.2, 1.8])
arrow(ax, (0, 0), A, BLUE)
arrow(ax, (0, 0), B, RED)
ax.plot([B[0], B[0]], [0, B[1]], ":", color=INK, lw=1)
ax.plot([0, B[0]], [-0.25, -0.25], color=INK, lw=3, solid_capstyle="butt")
th = np.linspace(0, np.arctan2(B[1], B[0]), 30)
ax.plot(0.7 * np.cos(th), 0.7 * np.sin(th), color=INK, lw=1)
ax.text(0.8, 0.2, r"$\theta$")
ax.text(3.5, 0.15, r"$\vec A$", color=BLUE)
ax.text(1.1, 1.25, r"$\vec B$", color=RED)
ax.text(0.5, -0.65, r"$B\cos\theta$")
ax.set_xlim(-0.2, 4.3)
ax.set_ylim(-0.9, 2.1)
bare(ax)
save(fig)
