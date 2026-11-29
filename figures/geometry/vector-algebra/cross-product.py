"""The cross product perpendicular to its factors, with the parallelogram area. Used by content/geometry/vector-algebra/cross-product.md.

Run: python figures/geometry/vector-algebra/cross-product.py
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


fig = plt.figure(figsize=(5, 4))
ax = fig.add_subplot(projection="3d")
A, B = np.array([2.0, 0.3, 0.0]), np.array([0.6, 1.8, 0.0])
C = np.cross(A, B) / 2.0
poly = np.array([[0, 0, 0], A, A + B, B])
ax.add_collection3d(__import__("mpl_toolkits.mplot3d.art3d", fromlist=["Poly3DCollection"])
                    .Poly3DCollection([poly], color="#B07A2A", alpha=0.25))
for v, col, lab in [(A, BLUE, r"$\vec A$"), (B, RED, r"$\vec B$"), (C, INK, r"$\vec A\times\vec B$")]:
    ax.quiver(0, 0, 0, *v, color=col, arrow_length_ratio=0.12, linewidth=2)
    ax.text(*(v * 1.08), lab, color=col)
ax.text(1.2, 1.0, 0, r"area $AB\sin\theta$")
ax.set_xlim(0, 2.5)
ax.set_ylim(0, 2.5)
ax.set_zlim(0, 2.0)
ax.view_init(elev=22, azim=-60)
ax.set_axis_off()
save(fig)
