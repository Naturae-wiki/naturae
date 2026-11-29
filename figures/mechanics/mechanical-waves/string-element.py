"""Tension on a small curved piece of string. Used by content/mechanics/mechanical-waves/waves-on-a-string.md.

Run: python figures/mechanics/mechanical-waves/string-element.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(0, 3, 200)
y = 0.4 * np.sin(1.2 * x)
fig, ax = plt.subplots(figsize=(5.5, 3))
ax.plot(x, y, color=INK)
x1, x2 = 1.6, 2.3
for xx, s in [(x1, -1), (x2, 1)]:
    yy = 0.4 * np.sin(1.2 * xx)
    sl = 0.48 * np.cos(1.2 * xx)
    d = s * np.array([1, sl]) / np.hypot(1, sl)
    arrow(ax, (xx, yy), 0.8 * d, RED)
    ax.plot(xx, yy, "o", color=INK, ms=4)
ax.text(1.0, 0.65, r"$T$", color=RED)
ax.text(3.0, 0.0, r"$T$", color=RED)
ax.text(1.75, 0.08, r"$\Delta x$")
ax.set_xlim(0.5, 3.4)
ax.set_ylim(-0.5, 1.0)
bare(ax)
save(fig)
