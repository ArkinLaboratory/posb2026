"""Schematics for the final examination.

    PYTHONPATH=. python figures/final_exam.py

Four drawings, built into figures/build/. Every one is a drawing of a
construct or a population, never a plot of a result -- a figure that shows
the answer is a figure that marks the question down.

    fig_two_designs   problem 2   promoter control against enzyme control
    fig_loop          problem 4   the same circuit drawn as a loop
    fig_two_routes    problem 6   the covalent cycle and the decoy array
    fig_populations   problem 7   three populations on one marker axis

What each one deliberately leaves out, because a part asks for it:

    fig_loop         no rate symbols. 4.1 asks the student to write b, k, a
                     and c themselves, so the figure names none of them, and
                     the clearance arrows are labeled only "cleared" because
                     4.5 asks what that clearance is made of.
    fig_two_routes   no count on the decoy array. 6.4(a) asks them to size
                     it; the squares drawn are a schematic, not a number.
    fig_populations  no thresholds drawn. 7.1 asks why no single threshold
                     works and 7.2 asks where they go.
"""
import numpy as np
from figures.style import use, TEAL, CYAN, AMBER, MUTED, INK, RED, GREEN, RULE, TYPE

plt = use()
OUT = "figures/build"
BODY, CAP = TYPE["body"], TYPE["caption"]
# style.py reserves micro (12) for "nothing that is read", and its floor of 20
# is a floor for PROJECTED type, not for paper. On an exam every annotation is
# read -- these are the words a student navigates the construct by -- so the
# smallest type here sits between micro and caption.
#
# What that actually prints at: the text column is 7.0in (Letter less 0.75in
# margins), so a figsize-12.0 figure is scaled by 7.0/12.0 and MICRO lands at
# 8.2pt; the figsize-10.6 one at 9.4pt. Against 11.5pt body text. Legible in
# the hand, but do not believe a comment that says 11pt -- an earlier draft of
# this one did. Printing nearer the body size means MICRO near 19, which moves
# every label in all four figures and needs them re-checked by eye for
# collisions, so it is not a one-line change.
MICRO = 14   # between micro and caption: readable, and still fits the drawings


def _save(fig, name):
    fig.tight_layout()
    fig.savefig(f"{OUT}/{name}.png", dpi=200)
    plt.close(fig)


def _promoter(ax, x, y, w=1.5, h=0.52, label="promoter"):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor="none",
                               edgecolor=INK, lw=2.2))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            color=INK, fontsize=MICRO)


def _disc(ax, x, y, r, label, col, fs=BODY):
    ax.add_patch(plt.Circle((x, y), r, facecolor=col, edgecolor="none", zorder=3))
    ax.text(x, y, label, ha="center", va="center", color="white",
            fontsize=fs, fontweight="bold", zorder=4)


def _arrow(ax, p, q, col=INK, lw=2.4, rad=0.0):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.55",
                                color=col, lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))


def _blunt(ax, p, q, col=RED, lw=2.4, rad=0.0):
    """A repression arrow: a bar, not a head."""
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-[,widthB=0.45,lengthB=0.12",
                                color=col, lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------- problem 2
def fig_two_designs():
    fig, ax = plt.subplots(figsize=(12.0, 4.4))
    ax.set_xlim(0, 12.0); ax.set_ylim(0, 4.4); ax.axis("off"); ax.set_aspect("equal")

    for x0, title in [(0.2, "Design A"), (6.4, "Design B")]:
        ax.text(x0 + 2.6, 4.05, title, ha="center", color=INK,
                fontsize=CAP, fontweight="bold")
        _promoter(ax, x0 + 0.25, 2.45)
        _disc(ax, x0 + 2.75, 2.71, 0.46, "E", TEAL)
        _disc(ax, x0 + 4.75, 2.71, 0.38, "C", AMBER, fs=CAP)
        _arrow(ax, (x0 + 1.85, 2.71), (x0 + 2.22, 2.71))
        _arrow(ax, (x0 + 3.28, 2.71), (x0 + 4.30, 2.71))
        ax.text(x0 + 3.79, 3.00, "makes", ha="center", color=MUTED, fontsize=MICRO)

    # A: I -> repressor -> promoter
    _disc(ax, 2.75, 1.05, 0.44, "R", MUTED, fs=CAP)
    _arrow(ax, (4.75, 2.28), (3.25, 1.22), rad=0.22)
    ax.text(4.35, 1.58, "binds", ha="center", color=MUTED, fontsize=MICRO)
    _blunt(ax, (2.35, 1.22), (1.15, 2.33), rad=0.20)
    ax.text(1.25, 1.55, "shuts the\npromoter off", ha="center", color=RED,
            fontsize=MICRO)

    # B: I -> E directly
    _blunt(ax, (11.15, 2.30), (9.60, 2.30), rad=-0.42)
    ax.text(10.35, 1.38, "binds E and stops it\nworking", ha="center",
            color=RED, fontsize=MICRO)

    ax.plot([6.15, 6.15], [0.35, 3.85], color=RULE, lw=2.0)
    _save(fig, "final_two_designs")


# ---------------------------------------------------------------- problem 4
def fig_loop():
    fig, ax = plt.subplots(figsize=(10.6, 4.3))
    ax.set_xlim(0, 10.6); ax.set_ylim(0.6, 4.9); ax.axis("off"); ax.set_aspect("equal")

    _promoter(ax, 0.8, 2.30)
    _disc(ax, 4.0, 2.56, 0.50, "E", TEAL)
    _disc(ax, 7.4, 2.56, 0.44, "C", AMBER, fs=CAP)
    _arrow(ax, (2.45, 2.56), (3.40, 2.56))

    _arrow(ax, (4.60, 2.56), (6.86, 2.56))


    for x, sym in [(4.0, ""), (7.4, "")]:
        _arrow(ax, (x, 1.98), (x, 1.34), col=MUTED, lw=2.0)

    ax.text(5.70, 1.00, "cleared", ha="center", color=MUTED, fontsize=MICRO)

    # the feedback, routed over the top: up from I, back along, down onto the
    # promoter. Drawn as segments because an arc of this span passes through E.
    ax.plot([7.40, 7.40], [3.05, 4.05], color=RED, lw=2.4,
            solid_capstyle="round", zorder=2)
    ax.plot([7.40, 1.55], [4.05, 4.05], color=RED, lw=2.4,
            solid_capstyle="round", zorder=2)
    _blunt(ax, (1.55, 4.05), (1.55, 3.00))
    ax.text(4.48, 4.32, "shuts the promoter off; half shut at 200 free molecules of C",
            ha="center", color=RED, fontsize=MICRO)
    _save(fig, "final_loop")


# ---------------------------------------------------------------- problem 7
def fig_two_routes():
    fig, ax = plt.subplots(figsize=(12.0, 5.0))
    ax.set_xlim(0, 12.0); ax.set_ylim(0, 5.7); ax.axis("off"); ax.set_aspect("equal")

    # ---- route one: a covalent cycle in front of the repressor
    ax.text(3.0, 5.60, "Route one — a cycle in front\nof the repressor",
            ha="center", va="top", color=INK, fontsize=CAP, fontweight="bold",
            linespacing=1.25)
    _disc(ax, 1.35, 2.30, 0.56, "R", MUTED, fs=CAP)
    _disc(ax, 4.65, 2.30, 0.56, "R*", TEAL, fs=CAP)
    ax.text(1.35, 1.44, "inactive", ha="center", color=MUTED, fontsize=MICRO)
    ax.text(5.05, 1.38, "active — binds\nthe operator", ha="center", va="top",
            color=MUTED, fontsize=MICRO)
    _arrow(ax, (1.98, 2.86), (4.05, 2.86), rad=-0.30)
    _arrow(ax, (4.05, 1.78), (1.98, 1.78), rad=-0.30)
    ax.text(3.0, 3.70, "enzyme 1, rate set by C", ha="center", color=INK,
            fontsize=MICRO)
    ax.text(2.55, 0.66, "enzyme 2, fixed rate", ha="center", color=INK,
            fontsize=MICRO)
    ax.text(3.0, 0.26, "both saturated; separately expressed", ha="center",
            color=MUTED, fontsize=MICRO)

    ax.plot([6.15, 6.15], [0.40, 4.70], color=RULE, lw=2.0)

    # ---- route two: decoy operator sites on the DNA
    ax.text(9.1, 5.60, "Route two — extra operator\nsites on the DNA",
            ha="center", va="top", color=INK, fontsize=CAP, fontweight="bold",
            linespacing=1.25)
    # the array sits at its own site: a visible break keeps it from reading as
    # an array controlling the promoter it is drawn beside
    ax.plot([6.72, 9.58], [2.62, 2.62], color=INK, lw=3.0,
            solid_capstyle="round", zorder=1)
    ax.plot([10.05, 10.90], [2.62, 2.62], color=INK, lw=3.0,
            solid_capstyle="round", zorder=1)
    for dx, dy in ((9.74, -0.10), (9.90, -0.10)):
        ax.plot([dx + dy, dx - dy], [2.44, 2.80], color=MUTED, lw=1.4,
                solid_capstyle="round", zorder=1)
    ax.text(6.30, 2.34, "DNA", ha="left", color=MUTED, fontsize=MICRO)
    for k in range(5):
        x = 7.05 + 0.55 * k
        ax.add_patch(plt.Rectangle((x - 0.19, 2.40), 0.38, 0.44,
                                   facecolor=CYAN, edgecolor="none", zorder=2))
    ax.text(8.15, 3.34, "decoy operator sites,\ncontrolling nothing",
            ha="center", color=MUTED, fontsize=MICRO)
    ax.add_patch(plt.Rectangle((10.28, 2.40), 0.38, 0.44,
                               facecolor=CYAN, edgecolor="none", zorder=2))
    ax.text(10.47, 3.34, "the real\noperator", ha="center", color=INK,
            fontsize=MICRO, linespacing=1.2)
    _promoter(ax, 10.90, 2.40, w=1.32, h=0.46, label="promoter")
    for k in range(4):
        x = 7.05 + 0.55 * k
        _disc(ax, x, 1.30, 0.21, "", TEAL)
        _arrow(ax, (x, 1.62), (x, 2.28), col=MUTED, lw=1.6)
    ax.text(7.88, 0.76, "active repressor",
            ha="center", color=INK, fontsize=MICRO)
    _save(fig, "final_two_routes")


# ---------------------------------------------------------------- problem 6
def fig_populations():
    fig, ax = plt.subplots(figsize=(11.0, 3.4))
    bands = [("healthy tissue", 50, 200, MUTED),
             ("tumor", 600, 1800, RED),
             ("liver", 6000, 20000, TEAL)]
    for i, (name, lo, hi, col) in enumerate(bands):
        y = 2 - i * 0.62
        ax.plot([lo, hi], [y, y], color=col, lw=16, solid_capstyle="butt")
        ax.text(lo * 0.82, y, name, ha="right", va="center", color=INK,
                fontsize=CAP)
        ax.text(np.sqrt(lo * hi), y + 0.30, f"{lo:,}\u2013{hi:,}".replace(",", "\u2009"), ha="center",
                color=MUTED, fontsize=MICRO)
    ax.set_xscale("log")
    ax.set_xlim(18, 60000); ax.set_ylim(0.3, 2.65)
    ax.set_yticks([])
    ax.set_xlabel("molecules of the marker per cell", fontsize=CAP, color=INK)
    ax.tick_params(axis="x", labelsize=MICRO, colors=INK)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(RULE)
    _save(fig, "final_populations")


def fig_two_markers():
    """problem 8: the same three populations on each marker, one axis per marker.

    Two axes, not a plane. 8.2 asks what the pair does that neither does
    alone; drawing the plane would answer it. Each row shows the overlap that
    makes its own marker insufficient.
    """
    fig, axes = plt.subplots(2, 1, figsize=(11.0, 5.4))
    rows = [
        ("first marker", [("healthy tissue", 50, 200, MUTED),
                          ("tumor", 600, 1800, RED),
                          ("liver", 1500, 20000, TEAL)]),
        ("second marker", [("healthy tissue", 300, 900, MUTED),
                           ("tumor", 400, 1200, RED),
                           ("liver", 10, 60, TEAL)]),
    ]
    for ax, (label, bands) in zip(axes, rows):
        for i, (name, lo, hi, col) in enumerate(bands):
            y = 2 - i * 0.70
            ax.plot([lo, hi], [y, y], color=col, lw=16, solid_capstyle="butt")
            ax.text(lo * 0.82, y, name, ha="right", va="center", color=INK,
                    fontsize=CAP)
            ax.text(np.sqrt(lo * hi), y + 0.30, f"{lo:,}\u2013{hi:,}".replace(",", "\u2009"),
                    ha="center", color=MUTED, fontsize=MICRO)
        ax.set_xscale("log")
        ax.set_xlim(4, 60000); ax.set_ylim(0.15, 2.72)
        ax.set_yticks([])
        ax.set_xlabel(f"molecules of the {label} per cell", fontsize=CAP,
                      color=INK)
        ax.tick_params(axis="x", labelsize=MICRO, colors=INK)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color(RULE)
    fig.subplots_adjust(hspace=0.75)
    _save(fig, "final_two_markers")


ALL = [fig_two_designs, fig_loop, fig_two_routes, fig_populations,
       fig_two_markers]

if __name__ == "__main__":
    for f in ALL:
        f(); print("built", f.__name__)
