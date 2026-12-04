"""Illness episodes of ten people over one year: which are new (incident) cases and who is ill on 1 July.
Used by content/epidemiology-and-public-health/disease-frequency/incidence-and-prevalence.md.

Run: python figures/epidemiology-and-public-health/disease-frequency/incidence-prevalence-timeline.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

# Time in months from 1 January (0) to 31 December (12). Episodes may start before
# the year or run past its end; the plot clips them and marks the clipped ends.
YEAR = (0.0, 12.0)
DAY = 6.0  # 1 July, the day of the point-prevalence survey
people = {
    "A": [(-3.0, 1.8)],
    "B": [],
    "C": [(1.5, 4.0)],
    "D": [(-2.0, 14.0)],
    "E": [(5.0, 8.0)],
    "F": [],
    "G": [(8.5, 13.0)],
    "H": [(3.0, 6.6)],
    "I": [],
    "J": [(10.0, 11.0)],
}

fig, ax = plt.subplots(figsize=(6.8, 4.4))
lo, hi = -0.9, 12.9
n = len(people)
new_total = ill_total = 0
for i, (name, episodes) in enumerate(people.items()):
    y = n - 1 - i
    ax.text(-1.2, y, name, ha="right", va="center", fontsize=10.5)
    ax.plot([lo, hi], [y, y], color=INK, lw=0.4, alpha=0.35, zorder=0)
    new = ill = False
    for start, end in episodes:
        incident = YEAR[0] <= start <= YEAR[1]
        a, b = max(start, lo), min(end, hi)
        if incident:
            ax.plot([a, b], [y, y], color=RED, lw=6, solid_capstyle="butt", zorder=2)
            ax.plot(start, y, "o", ms=8, mfc="white", mec=INK, mew=1.6, zorder=3)
        else:  # already ill on 1 January: prevalent, not incident
            ax.plot([a, b], [y, y], color=BLUE, lw=6, solid_capstyle="butt", zorder=2)
            ax.plot([a, b], [y, y], color="white", lw=1.4, ls=(0, (2, 2)), zorder=2.5)
        if start < lo:
            ax.annotate("", xy=(lo - 0.15, y), xytext=(lo + 0.4, y),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
        if end > hi:
            ax.annotate("", xy=(hi + 0.15, y), xytext=(hi - 0.4, y),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
        new |= incident
        ill |= start <= DAY <= end
    new_total += new
    ill_total += ill
    ax.text(14.7, y, "yes" if new else "–", ha="center", va="center", fontsize=10)
    ax.text(17.1, y, "yes" if ill else "–", ha="center", va="center", fontsize=10)

# Year boundaries and the survey day
for t in YEAR:
    ax.plot([t, t], [-0.6, n - 0.25], color=INK, lw=1.0, zorder=1)
ax.plot([DAY, DAY], [-0.6, n - 0.25], color=INK, lw=1.2, ls="--", zorder=1)
ax.text(DAY, n - 0.15, "survey day\n1 July", ha="center", va="bottom", fontsize=9.5)
ax.text(YEAR[0], n - 0.15, "1 Jan", ha="center", va="bottom", fontsize=9.5)
ax.text(YEAR[1], n - 0.15, "31 Dec", ha="center", va="bottom", fontsize=9.5)

# Column headings and totals
ax.text(-1.2, n - 0.15, "person", ha="right", va="bottom", fontsize=9.5)
ax.text(14.7, n - 0.15, "new case\nin year", ha="center", va="bottom", fontsize=9.5)
ax.text(17.1, n - 0.15, "ill on\n1 July", ha="center", va="bottom", fontsize=9.5)
ax.plot([13.8, 18.0], [-0.6, -0.6], color=INK, lw=0.8)
ax.text(14.7, -1.1, f"{new_total}", ha="center", va="center", fontsize=10.5, weight="bold")
ax.text(17.1, -1.1, f"{ill_total}", ha="center", va="center", fontsize=10.5, weight="bold")
ax.text(13.6, -1.1, "total", ha="right", va="center", fontsize=10)

# Legend drawn by hand, below the plot
ly = -2.3
ax.plot([0.0, 1.2], [ly, ly], color=RED, lw=6, solid_capstyle="butt")
ax.plot(0.0, ly, "o", ms=8, mfc="white", mec=INK, mew=1.6)
ax.text(1.5, ly, "episode starting in the year (onset ○)", va="center", fontsize=9.5)
ax.plot([0.0, 1.2], [ly - 0.8, ly - 0.8], color=BLUE, lw=6, solid_capstyle="butt")
ax.plot([0.0, 1.2], [ly - 0.8, ly - 0.8], color="white", lw=1.4, ls=(0, (2, 2)))
ax.text(1.5, ly - 0.8, "episode already under way on 1 January (striped)", va="center", fontsize=9.5)

ax.set_xlim(-2.0, 18.1)
ax.set_ylim(-3.6, n + 1.0)
ax.axis("off")

save(fig)
