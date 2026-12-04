"""Sizes of microorganisms and reference objects on a logarithmic axis, from a protein molecule to a free-living protozoan.

Representative sizes (Wikipedia, CC BY-SA 4.0: "Orders of magnitude (length)", "Virus",
"Escherichia coli", "Red blood cell", "Giardia duodenalis", "Ascaris lumbricoides", "Optical microscope").
A bar spans a stated range; a single marker is one typical size.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, GREEN, save  # noqa: E402

plt.rcParams["mathtext.fontset"] = "dejavusans"  # italic genus names in the same face as the labels

NM, UM = 1e-9, 1e-6

# (label, group, low, high, note). low == high means a single typical size.
ITEMS = [
    ("Protein molecule (haemoglobin)", "acellular", 6.8 * NM, 6.8 * NM, "7 nm"),
    ("Most viruses", "acellular", 20 * NM, 300 * NM, "20–300 nm"),
    ("SARS-CoV-2", "acellular", 120 * NM, 120 * NM, "120 nm"),
    (r"$\it{Mycoplasma}$ (bacterium)", "prokaryote", 200 * NM, 200 * NM, "0.2 µm"),
    ("Mimivirus (giant virus)", "acellular", 400 * NM, 400 * NM, "0.4 µm"),
    (r"$\it{E.\,coli}$ (width to length)", "prokaryote", 0.25 * UM, 2 * UM, "0.25–2 µm"),
    ("Yeast cell (fungus)", "eukaryote", 3 * UM, 4 * UM, "3–4 µm"),
    ("Human red blood cell", "eukaryote", 6.2 * UM, 8.2 * UM, "6–8 µm"),
    (r"$\it{Giardia}$ trophozoite (protozoan)", "eukaryote", 15 * UM, 15 * UM, "15 µm"),
    (r"$\it{Ascaris}$ egg (helminth)", "eukaryote", 45 * UM, 75 * UM, "45–75 µm"),
    (r"$\it{Paramecium}$ (protozoan)", "eukaryote", 200 * UM, 200 * UM, "0.2 mm"),
]

STYLE = {
    "acellular": dict(color=RED, marker="o", mfc="white", label="not a cell (molecule, virus)"),
    "prokaryote": dict(color=BLUE, marker="s", mfc=BLUE, label="prokaryotic cell"),
    "eukaryote": dict(color=GREEN, marker="^", mfc=GREEN, label="eukaryotic cell or egg"),
}

fig, ax = plt.subplots(figsize=(7.4, 4.6))
n = len(ITEMS)
for i, (label, group, lo, hi, note) in enumerate(ITEMS):
    y = n - 1 - i
    s = STYLE[group]
    if hi > lo:
        ax.plot([lo, hi], [y, y], color=s["color"], lw=5, solid_capstyle="butt", alpha=0.85)
        ax.plot([lo, hi], [y, y], ls="none", marker=s["marker"], color=s["color"],
                mfc=s["mfc"], mew=1.5, ms=7)
    else:
        ax.plot([lo], [y], ls="none", marker=s["marker"], color=s["color"], mfc=s["mfc"], mew=1.5, ms=8)
    if label == "SARS-CoV-2":  # keep the note clear of the dashed line
        ax.text(lo / 1.6, y, note, va="center", ha="right", fontsize=9.5, color=INK)
    else:
        ax.text(hi * 1.6, y, note, va="center", ha="left", fontsize=9.5, color=INK)

ax.set_xscale("log")
ax.set_xlim(2 * NM, 2e-3)
ax.set_ylim(-0.8, n - 0.2)
ax.set_yticks(range(n))
ax.set_yticklabels([it[0] for it in reversed(ITEMS)], fontsize=10)
ax.tick_params(axis="y", length=0)
ax.spines["left"].set_visible(False)
ticks = [1e-9 * 10**k for k in range(1, 7)]
ax.set_xticks(ticks)
ax.set_xticklabels(["10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm"])
ax.set_xlabel("size (logarithmic scale)")

# Practical resolution limit of a conventional light microscope, about 200 nm.
ax.axvline(200 * NM, color=INK, lw=1, ls="--")
ax.text(200 * NM * 0.88, -0.55, "light-microscope limit\n≈ 200 nm",
        ha="right", va="bottom", fontsize=9, color=INK)

handles = [plt.Line2D([], [], ls="none", marker=s["marker"], color=s["color"], mfc=s["mfc"], mew=1.5,
                      ms=7, label=s["label"]) for s in STYLE.values()]
ax.legend(handles=handles, loc="upper right", fontsize=9, handletextpad=0.3, borderaxespad=0.2)
save(fig)
