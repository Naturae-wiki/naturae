"""A body in the anatomical position, front and right side views, with the main directional terms.
Used by content/anatomy/body-organization/anatomical-position-and-directional-terms.md.

Run: python figures/anatomy/body-organization/anatomical-position-and-directional-terms.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle  # noqa: E402

FILL = "#ebe5da"
FS = 10


def limb(p0, p1, w0, w1):
    """Tapered quadrilateral from p0 (width w0) to p1 (width w1)."""
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = (p1 - p0) / np.linalg.norm(p1 - p0)
    n = np.array([-d[1], d[0]])
    return Polygon([p0 + n * w0 / 2, p1 + n * w1 / 2, p1 - n * w1 / 2, p0 - n * w0 / 2], closed=True)


def silhouette(ax, make_parts, lw=2.4):
    """Draw overlapping shapes as one outlined body: thick outlines first, then fills on top."""
    for p in make_parts():
        p.set(facecolor=INK, edgecolor=INK, lw=lw, joinstyle="round")
        ax.add_patch(p)
    for p in make_parts():
        p.set(facecolor=FILL, edgecolor="none", lw=0)
        ax.add_patch(p)


def double_arrow(ax, a, b, color, lw=1.6):
    ax.annotate("", xy=b, xytext=a,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw, shrinkA=0, shrinkB=0,
                                mutation_scale=12))


# ---------- front view, subject facing the reader ----------
SH = (1.17, 6.2)     # shoulder joint (subject's left, reader's right)
WR = (1.6, 3.75)     # wrist


def front_parts():
    parts = [Ellipse((0, 7.35), 0.95, 1.2), Rectangle((-0.2, 6.45), 0.4, 0.45),
             Polygon([(-1.12, 6.58), (1.12, 6.58), (1.3, 6.25), (0.85, 4.7), (1.0, 3.9), (0.95, 3.45),
                      (-0.95, 3.45), (-1.0, 3.9), (-0.85, 4.7), (-1.3, 6.25)], closed=True)]
    for s in (-1, 1):
        parts += [Circle((s * SH[0], SH[1]), 0.25),
                  limb((s * SH[0], SH[1]), (s * WR[0], WR[1]), 0.42, 0.3),
                  Ellipse((s * 1.66, 3.35), 0.34, 0.62, angle=s * 8),          # palm, facing forward
                  Ellipse((s * 1.89, 3.55), 0.13, 0.36, angle=s * 30),         # thumb, pointing laterally
                  limb((s * 0.5, 3.6), (s * 0.45, 0.35), 0.95, 0.34),
                  Ellipse((s * 0.47, 0.22), 0.5, 0.32)]
    return parts


# ---------- right side view, subject facing the reader's right ----------
X = 8.4


def side_parts():
    return [Ellipse((X + 0.05, 7.35), 1.05, 1.2),
            Polygon([(X + 0.5, 7.45), (X + 0.72, 7.15), (X + 0.5, 7.1)], closed=True),   # nose
            Rectangle((X - 0.22, 6.45), 0.42, 0.45),
            Polygon([(X - 0.55, 6.58), (X + 0.4, 6.58), (X + 0.62, 5.9), (X + 0.5, 4.9), (X + 0.42, 4.3),
                     (X + 0.52, 3.7), (X + 0.35, 3.45), (X - 0.55, 3.45), (X - 0.72, 3.9), (X - 0.5, 4.8),
                     (X - 0.62, 5.8)], closed=True),
            limb((X - 0.05, 3.6), (X + 0.0, 0.35), 0.95, 0.36),
            Polygon([(X - 0.25, 0.02), (X + 0.78, 0.02), (X + 0.74, 0.2), (X + 0.22, 0.48), (X - 0.25, 0.48)],
                    closed=True)]


def side_arm():
    return [Circle((X - 0.05, 6.2), 0.22), limb((X - 0.05, 6.2), (X + 0.08, 3.75), 0.4, 0.28),
            Ellipse((X + 0.1, 3.38), 0.28, 0.6)]


fig, ax = plt.subplots(figsize=(6.4, 4.9))
silhouette(ax, front_parts)
silhouette(ax, side_parts)
silhouette(ax, side_arm, lw=1.6)

# median plane
ax.plot([0, 0], [-0.1, 8.25], color=INK, lw=1, ls=(0, (4, 3)))
ax.text(0, 8.35, "median plane", ha="center", va="bottom", fontsize=9)

# superior / inferior
double_arrow(ax, (-2.85, 0.9), (-2.85, 7.6), BLUE)
ax.text(-2.85, 7.85, "superior\n(cranial)", ha="center", va="bottom", fontsize=FS, linespacing=1.1)
ax.text(-2.85, 0.65, "inferior\n(caudal)", ha="center", va="top", fontsize=FS, linespacing=1.1)

# medial / lateral, below the feet
double_arrow(ax, (0.1, -0.45), (3.3, -0.45), RED)
ax.text(0.1, -0.65, "medial", ha="center", va="top", fontsize=FS)
ax.text(3.3, -0.65, "lateral", ha="center", va="top", fontsize=FS)

# proximal / distal, alongside the subject's left upper limb
sh, wr = np.array(SH), np.array(WR)
d = (wr - sh) / np.linalg.norm(wr - sh)
n = np.array([-d[1], d[0]])   # outward normal (towards +x)
a, b = sh + n * 0.62 + d * 0.1, wr + n * 0.62 - d * 0.0
double_arrow(ax, tuple(a), tuple(b), GREEN)
ax.text(a[0] + 0.2, a[1], "proximal", ha="left", va="center", fontsize=FS)
ax.text(b[0] + 0.2, b[1], "distal", ha="left", va="center", fontsize=FS)

# anterior / posterior on the side view, at chest height
for end in (X - 2.0, X + 2.0):
    start = X - 0.85 if end < X else X + 0.85
    ax.annotate("", xy=(end, 5.3), xytext=(start, 5.3),
                arrowprops=dict(arrowstyle="-|>", color=OCHRE, lw=1.6, shrinkA=0, shrinkB=0, mutation_scale=12))
ax.text(X - 2.15, 5.3, "posterior\n(dorsal)", ha="right", va="center", fontsize=FS, linespacing=1.1)
ax.text(X + 2.15, 5.3, "anterior\n(ventral)", ha="left", va="center", fontsize=FS, linespacing=1.1)

# view labels and sides of the subject
ax.text(-1.95, 2.6, "subject's\nright", ha="center", va="top", fontsize=9, linespacing=1.1)
ax.text(1.95, 2.6, "subject's\nleft", ha="center", va="top", fontsize=9, linespacing=1.1)
ax.text(0, -1.55, "front view", ha="center", va="top", fontsize=FS + 1, style="italic")
ax.text(X, -1.55, "right side view", ha="center", va="top", fontsize=FS + 1, style="italic")

bare(ax)
ax.set(xlim=(-3.8, X + 4.1), ylim=(-2.1, 9.0))
save(fig)
