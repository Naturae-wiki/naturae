"""Shared helpers for figure scripts: loads the style and saves the SVG next to the script.

Usage at the top of a figure script:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
    from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save
"""
import inspect
from pathlib import Path

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

FIGURES = Path(__file__).resolve().parent
plt.style.use(FIGURES / "naturae.mplstyle")
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"

__all__ = ["plt", "np", "INK", "RED", "BLUE", "GREEN", "OCHRE", "arrow", "bare", "save"]


def arrow(ax, start, vec, color=INK, lw=2, **kw):
    """Draw the vector vec from the point start."""
    ax.annotate("", xy=(start[0] + vec[0], start[1] + vec[1]), xytext=tuple(start),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0, shrinkB=0, **kw))


def bare(ax):
    """Equal aspect, no axes: for diagrams rather than plots."""
    ax.set_aspect("equal")
    ax.axis("off")


def save(fig):
    """Save as <calling script>.svg, without a date so the file only changes with the figure."""
    caller = Path(inspect.stack()[1].filename).resolve()
    fig.savefig(caller.with_suffix(".svg"), metadata={"Date": None})
