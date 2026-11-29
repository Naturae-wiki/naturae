"""Kinetic energy as gap between E and U(x). Used by content/mechanics/work-and-energy/conservation-of-mechanical-energy.md.

Run: python figures/mechanics/work-and-energy/energy-exchange.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

x = np.linspace(-1.6, 1.6, 300)
U = x**2
E = 1.6
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(x, U, color=INK, label="$U(x)$")
ax.axhline(E, color=BLUE, label="$E$")
x0 = 0.6
ax.annotate("", xy=(x0, E), xytext=(x0, x0**2), arrowprops=dict(arrowstyle="<->", color=RED))
ax.text(x0 + 0.05, (E + x0**2) / 2, "$K$", color=RED)
ax.annotate("", xy=(x0, x0**2), xytext=(x0, 0), arrowprops=dict(arrowstyle="<->", color=GREEN))
ax.text(x0 + 0.05, x0**2 / 2, "$U$", color=GREEN)
ax.set(xlabel="$x$", ylabel="energy", xticks=[], yticks=[], ylim=(0, 2.4))
ax.legend(loc="upper center")
save(fig)
