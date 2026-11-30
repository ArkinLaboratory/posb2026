"""Session 27 figures — what the two networks inside DeepSEED actually do.

WHY THIS MODULE EXISTS. Session 27 is the only session in the course whose
method is a neural network, and the first two builds explained that method in
prose: "a conditional GAN", "a DenseNet-LSTM", "four blocks deep". Adam, 29
November 2026, twice: *"lots of jargon without explanation for a naive room"*
and then *"we show no conceptual figure of how they work or how they are
trained. Doesn't this seem problematic?"*

The paper draws its own TRAINING loop (Zhang Fig. 1b) and its own SEARCH
(Fig. 1c), and both are now on slides. What no paper in the reading draws is
what the layers inside the predictor do, so those two figures are here.

Nothing in this module is data. These are schematics of a method, drawn to the
course palette, and each one says on its face that it is a schematic. The
convolution panel's score track is computed from the match counts shown, so
the bars and the sequence cannot drift apart.

Run:  python tools/build_figures.py s27
"""
import numpy as np

from figures.style import (use, TEAL, CYAN, AMBER, MUTED, INK, RULE, TYPE)

plt = use()
OUT = "figures/build"

# A toy promoter: the -35 and -10 hexamers from session 6, in a 40-base window
# with the spacer between them. Consensus is TTGACA ... TATAAT.
SEQ = list("GCTTGACATTCAGGCTAACGTCAAGTATAATGCCAGTCA")
M35, M10 = 2, 26          # 0-based starts of the two hexamers in SEQ
CONSENSUS = "TTGACA"


def _save(fig, name):
    fig.tight_layout()
    fig.savefig(f"{OUT}/{name}.png")
    plt.close(fig)


def _filter_track(seq, weights):
    """The filter's score at every offset -- the same sum as fig_filter_math,
    evaluated all the way along. Drawn, not typed, so the track and the
    worked example on the slide before it cannot disagree."""
    n = len(weights["A"])
    return np.array([sum(weights[seq[i + j]][j] for j in range(n))
                     if i + n <= len(seq) else np.nan
                     for i in range(len(seq))], dtype=float)


# A filter's weights: one number for every base at every position in the
# window. These are invented -- the point is the SHAPE (6 x 4 = 24 numbers)
# and the arithmetic, not the values -- but the score printed on the figure
# is computed from them, so the picture cannot drift from its own sum.
W35 = {
    "A": [-0.7, -0.6, -0.5,  1.9, -0.8,  1.7, -0.5],
    "C": [-0.5, -0.4, -0.9, -0.6,  1.8, -0.6, -0.4],
    "G": [-0.6, -0.8,  2.1, -0.7, -0.5, -0.9, -0.6],
    "T": [ 1.8,  2.0, -0.7, -0.8, -0.6, -0.4,  1.1],
}

# The window is SEVEN bases wide, from the authors' own code
# (Predictor/SeqRegressionModel.py, DenseLSTM: Conv1d(4, 64, kernel_size=7,
# padding=3)). The consensus hexamer is six, so the seventh column sits on a
# FLANKING base and still carries weight -- which is this paper's whole thesis
# in one cell, and the reason the width is worth getting right rather than
# rounding to the motif.
K = len(W35["A"])
WIN = "".join(SEQ[M35:M35 + K])
BASES = ["A", "C", "G", "T"]


def fig_filter_math():
    """What one filter computes at one position: 28 numbers, one sum.

    The first version of this slide showed a MATCH COUNT, which is the
    special case of a filter whose weights are 1 on the consensus base and 0
    elsewhere. Adam, 29 November: *"slide 9 doesn't really say why there are
    64 or why this is done at all? What is the actual calculation?"* So the
    arithmetic is drawn, and the sum on the figure is computed from the
    weights on the figure.
    """
    win = WIN
    score = sum(W35[b][j] for j, b in enumerate(win))

    fig, ax = plt.subplots(figsize=(12.4, 5.3))
    ax.set_xlim(0, 12.4); ax.set_ylim(0, 8.5); ax.axis("off")
    X0, DX = 2.60, 1.30

    for j, b in enumerate(win):
        ax.text(X0 + j * DX, 6.80, b, ha="center", va="center",
                fontsize=TYPE["emphasis"], family="monospace",
                color=INK, fontweight="bold")
    ax.text(X0 - 0.95, 6.80, "window", ha="right", va="center", color=MUTED,
            fontsize=TYPE["body"])
    ax.annotate("", xy=(X0 + (K - 1) * DX, 7.24),
                xytext=(X0 + (K - 1) * DX, 7.52),
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.6))
    ax.text(X0 + (K - 1) * DX, 7.62, "a FLANKING base",
            ha="center", va="bottom", color=AMBER, fontsize=TYPE["body"])

    for r, base in enumerate(BASES):
        y = 5.80 - r * 0.82
        ax.text(X0 - 0.95, y, base, ha="right", va="center", color=MUTED,
                fontsize=TYPE["body"], family="monospace")
        for j in range(K):
            x = X0 + j * DX
            hit = (win[j] == base)
            flank = (j == K - 1)
            if hit:
                ax.add_patch(plt.Rectangle((x - 0.62, y - 0.34), 1.24, 0.68,
                                           fc=AMBER if flank else CYAN,
                                           alpha=0.30,
                                           ec=AMBER if flank else TEAL,
                                           lw=1.8, zorder=1))
            ax.text(x, y, f"{W35[base][j]:+.1f}", ha="center", va="center",
                    zorder=3, fontsize=TYPE["body"], family="monospace",
                    color=INK if hit else MUTED)
    ax.text(X0 - 1.85, 4.15, "weights", ha="right", va="center", color=MUTED,
            fontsize=TYPE["body"])

    for j, b in enumerate(win):
        ax.annotate("", xy=(X0 + j * DX, 1.95), xytext=(X0 + j * DX, 2.35),
                    arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.6))
    terms = "  ".join(f"{W35[b][j]:+.1f}" for j, b in enumerate(win))
    ax.text(X0 + (K - 1) / 2 * DX, 1.55, terms, ha="center", va="center", color=INK,
            fontsize=TYPE["body"], family="monospace")
    ax.text(X0 + (K - 1) / 2 * DX, 0.80, f"=  {score:+.1f}", ha="center", va="center",
            color=TEAL, fontsize=TYPE["emphasis"], fontweight="bold")
    ax.text(X0 + (K + 1.4) * DX, 1.20, "one number,\nfor this one position",
            ha="left", va="center", color=MUTED, fontsize=TYPE["body"])
    ax.text(X0 + (K - 1) / 2 * DX, 0.12,
            f"Schematic weights. {K} positions x 4 bases = {4 * K} fitted "
            f"numbers, in one filter.",
            ha="center", va="center", color=MUTED, fontsize=TYPE["body"])
    _save(fig, "s27_filter_math")


def fig_scanner():
    """A convolution filter is a learned motif scanner.

    Drawn against session 6 on purpose: the -35 and -10 are weight patterns
    that biologists found by hand, and a filter is the same object fitted
    from data. That is the one sentence that makes the architecture mean
    something to this room.
    """
    fig, (axs, axt) = plt.subplots(
        2, 1, figsize=(12.5, 4.5), height_ratios=[1.0, 1.35], sharex=True,
        gridspec_kw={"hspace": 0.33})

    # --- the sequence, with the two real motifs marked
    axs.set_xlim(-0.5, len(SEQ) - 0.5)
    axs.set_ylim(0, 1)
    axs.axis("off")
    for i, b in enumerate(SEQ):
        inside = (M35 <= i < M35 + 6) or (M10 <= i < M10 + 6)
        axs.text(i, 0.44, b, ha="center", va="center",
                 fontsize=TYPE["body"], family="monospace",
                 color=INK if inside else MUTED,
                 fontweight="bold" if inside else "normal")
    axs.text(M35 + 2.5, 0.90, "−35", ha="center", color=TEAL,
             fontsize=TYPE["body"], fontweight="bold")
    axs.text(M10 + 2.5, 0.90, "−10", ha="center", color=TEAL,
             fontsize=TYPE["body"], fontweight="bold")

    # the window, drawn at three positions: two passing by, one sitting on -35
    for x0, alpha in [(9, 0.25), (17, 0.25), (M35, 1.0)]:
        axs.add_patch(plt.Rectangle((x0 - 0.5, 0.18), K, 0.52, fill=False,
                                    lw=2.4 if alpha == 1 else 1.4,
                                    ec=AMBER, alpha=alpha, zorder=3))
    axs.annotate("", xy=(17.4, 0.08), xytext=(7.6, 0.08),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.8))
    axs.text(13.6, -0.14, "one window, slid along — the tall bar is the "
                          "−35", ha="center", va="top",
             color=AMBER, fontsize=TYPE["body"])

    # --- what the window scores at every position
    track = _filter_track(SEQ, W35)
    axt.bar(range(len(SEQ)), track, color=CYAN, width=0.74)
    axt.bar([M35], [track[M35]], color=TEAL, width=0.74)
    axt.axhline(0, color=RULE, lw=1.4)
    axt.set_xlim(-0.5, len(SEQ) - 0.5)
    lo = float(np.nanmin(track)); hi = float(np.nanmax(track))
    axt.set_ylim(lo - 1.5, hi + 2.0)
    axt.set_yticks([-4, 0, 4, 8, 12])
    axt.set_ylabel("filter\nscore", fontsize=TYPE["body"], color=INK)
    axt.set_xticks([])
    axt.tick_params(labelsize=TYPE["caption"])
    for side in ("top", "right"):
        axt.spines[side].set_visible(False)
    axt.spines["left"].set_color(RULE)
    axt.spines["bottom"].set_color(RULE)

    fig.suptitle("One filter, slid along, scoring every position",
                 fontsize=TYPE["emphasis"], color=INK, y=0.995)
    fig.text(0.5, 0.012,
             f"Same {4 * K} weights, evaluated at every position. 64 filters "
             f"run at once.",
             ha="center", color=MUTED, fontsize=TYPE["body"])
    _save(fig, "s27_scanner")


def fig_why_order():
    """Why a bank of filters is not enough, and what fixes it.

    Adam, 29 November: *"slide 10 then doesn't really say why the memory
    layers are needed"*. So the left panel is the FAILURE -- two promoters
    that no bank of independent windows can tell apart -- and the right
    panel is the mechanism that separates them.
    """
    fig, (axl, axr) = plt.subplots(1, 2, figsize=(12.4, 4.6),
                                   gridspec_kw={"wspace": 0.12})

    # ---------------- left: two promoters a filter bank cannot separate
    axl.set_xlim(0, 10); axl.set_ylim(0, 6.4); axl.axis("off")
    axl.set_title("What filters cannot see",
                  fontsize=TYPE["emphasis"], color=INK, pad=10)
    for row, (gap, y) in enumerate([(1.6, 4.75), (4.6, 2.70)]):
        axl.plot([0.6, 9.4], [y, y], color=RULE, lw=3, zorder=1)
        for x, lab in [(1.4, "\u221235"), (1.4 + gap + 1.3, "\u221210")]:
            axl.add_patch(plt.Rectangle((x - 0.62, y - 0.34), 1.60, 0.68,
                                        fc="white", ec=TEAL, lw=2.2,
                                        zorder=3))
            axl.text(x + 0.18, y, lab, ha="center", va="center", zorder=4,
                     color=TEAL, fontsize=TYPE["body"], fontweight="bold")
        axl.annotate("", xy=(1.4 + gap + 0.68, y + 0.62),
                     xytext=(1.4 + 0.98, y + 0.62),
                     arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.0))
        axl.text((2.4 + gap + 1.3) / 2 + 0.3, y + 1.08,
                 "17 bases" if row == 0 else "40 bases",
                 ha="center", color=AMBER, fontsize=TYPE["body"])
    axl.text(4.45, 1.60, "Same filters, same scores.\n"
                         "One is a promoter; one is not.",
             ha="center", va="top", color=INK, fontsize=TYPE["body"])

    # ---------------- right: what h is, and what one step does
    axr.set_xlim(0, 10); axr.set_ylim(0, 6.4); axr.axis("off")
    axr.set_title("One step of the walk", fontsize=TYPE["emphasis"],
                  color=INK, pad=10)

    # the cell
    axr.add_patch(plt.Rectangle((3.75, 3.15), 2.50, 1.30, fc="white",
                                ec=TEAL, lw=2.4, zorder=3))
    axr.text(5.00, 3.80, "update", ha="center", va="center", zorder=4,
             color=INK, fontsize=TYPE["body"])

    # h in from the left, h out to the right
    axr.annotate("", xy=(3.69, 3.80), xytext=(1.20, 3.80),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.4))
    axr.annotate("", xy=(8.80, 3.80), xytext=(6.31, 3.80),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.4))
    axr.text(2.60, 4.22, "h so far", ha="center", va="bottom", color=TEAL,
             fontsize=TYPE["body"])
    axr.text(7.35, 4.22, "new h", ha="center", va="bottom", color=TEAL,
             fontsize=TYPE["body"])

    # the filter scores at this base, in from below
    axr.annotate("", xy=(5.00, 3.09), xytext=(5.00, 1.95),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.4))
    axr.text(5.15, 2.35, "the 64 filter scores at this base", ha="left",
             va="center", color=AMBER, fontsize=TYPE["body"])

    axr.text(5.0, 5.75, "h is a list of 64 numbers:\nwhat the layer has "
                        "seen so far",
             ha="center", va="center", color=INK, fontsize=TYPE["body"])
    axr.text(5.35, 1.25, "Do this once per base, all the way along.\n"
                         "h can hold \u201ca \u221235, 17 bases back\u201d.",
             ha="center", va="top", color=INK, fontsize=TYPE["body"])
    _save(fig, "s27_why_order")


def fig_dense_reuse():
    """What the dense blocks buy -- which is NOT range.

    The first version of this figure taught a widening receptive field: a
    6-wide window on DNA, then a 6-wide window on that, "so one layer-2
    number sees about 16 bases". Two gauntlet critics recomputed it as 11,
    and the real answer is that the question is wrong. The authors' code
    (Predictor/SeqRegressionModel.py, DenseLSTM.forward) runs
    conv -> pool -> LSTM -> dense blocks, and the LSTM is three layers deep
    and BIDIRECTIONAL, so every position handed to the blocks already depends
    on the whole sequence. Range is the memory's job, and the slide before
    this one now does it properly.

    So this figure draws only what the blocks actually do: feature reuse,
    which is the overfitting argument the authors themselves make.
    """
    fig, (axl, axr) = plt.subplots(1, 2, figsize=(12.6, 4.8),
                                   gridspec_kw={"wspace": 0.16,
                                                "width_ratios": [1.0, 1.12]})

    # ---------------- left: where the blocks sit in the stack
    axl.set_xlim(0, 10); axl.set_ylim(0, 7.0); axl.axis("off")
    axl.set_title("Where the blocks sit", fontsize=TYPE["emphasis"],
                  color=INK, pad=10)
    stack = [("the DNA, one-hot", RULE, False),
             ("64 filters, 7 wide", CYAN, False),
             ("pool: 165 \u2192 83", CYAN, False),
             ("memory, both ways", AMBER, True),
             ("4 dense blocks", TEAL, False),
             ("one number", TEAL, False)]
    for k, (lab, col, mark) in enumerate(stack):
        y = 1.34 + k * 0.96
        axl.add_patch(plt.Rectangle((1.30, y - 0.30), 7.4, 0.60,
                                    fc="white", ec=col, lw=2.6 if mark else 2.0,
                                    zorder=3))
        axl.text(5.00, y, lab, ha="center", va="center", zorder=4,
                 color=INK, fontsize=TYPE["body"])
        if k < len(stack) - 1:
            axl.annotate("", xy=(5.00, y + 0.66), xytext=(5.00, y + 0.32),
                         arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.6))
    axl.text(5.0, 0.32, "Reach is the memory\u2019s job,\nnot the blocks\u2019.",
             ha="center", va="center", color=AMBER, fontsize=TYPE["body"])

    # ---------------- right: the dense wiring inside one block
    axr.set_xlim(0, 10); axr.set_ylim(0, 7.0); axr.axis("off")
    axr.set_title("Fed by all below", fontsize=TYPE["emphasis"],
                  color=INK, pad=10)
    ys = [2.62, 3.64, 4.66, 5.68]
    for k, y in enumerate(ys):
        axr.add_patch(plt.Rectangle((2.9, y - 0.28), 4.6, 0.56,
                                    fc="white", ec=TEAL, lw=2.0, zorder=3))
        axr.text(5.2, y, f"layer {k + 1}", ha="center", va="center",
                 zorder=4, fontsize=TYPE["body"], color=INK)
    for i in range(len(ys)):
        for j in range(i + 1, len(ys)):
            rad = 0.38 + 0.16 * (j - i - 1)
            axr.annotate("", xy=(2.9, ys[j]), xytext=(2.9, ys[i]),
                         arrowprops=dict(arrowstyle="->", color=CYAN, lw=1.6,
                                         connectionstyle=f"arc3,rad=-{rad}"))
    axr.add_patch(plt.Rectangle((1.45, 2.14), 6.6, 4.10, fill=False,
                                ec=AMBER, lw=2.2, ls=(0, (5, 4))))
    axr.text(8.25, 4.14, "one\nblock", ha="left", va="center", color=AMBER,
             fontsize=TYPE["body"])
    axr.text(5.0, 1.04, "layer 3 can use a raw motif hit\n"
                        "and a compound feature",
             ha="center", va="center", color=INK, fontsize=TYPE["body"])

    _save(fig, "s27_dense_reuse")


# The memory, taught the way the filter was: one channel, real arithmetic.
# Adam, 29 November: *"we could make the operations and math for an LSTM and
# this one in particular clearer still."* Every number printed below is
# computed here, so the figure cannot drift from its own sum.
I_GATE, G_CAND, F_GATE = 0.95, 0.96, 0.90
C_AFTER = I_GATE * G_CAND


def fig_lstm_cell():
    """One step of the memory, with the gate arithmetic done.

    The previous version drew a box labelled "update" and named the layer.
    This draws what is inside the box -- two lines of algebra -- and then
    runs one channel through a promoter, so the 17-versus-40 claim on the
    slide before it is earned rather than asserted.

    Every line here is kept under ~40 characters on purpose: at 20pt in a
    six-inch panel that is the width budget, and the first draft of this
    figure ran three strings past it and collided across the gutter.
    """
    fig, (axl, axr) = plt.subplots(1, 2, figsize=(12.6, 5.0),
                                   gridspec_kw={"wspace": 0.10,
                                                "width_ratios": [1.0, 1.08]})

    # ---------------- left: the cell
    axl.set_xlim(0, 10); axl.set_ylim(0, 7.6); axl.axis("off")
    axl.set_title("Inside the box", fontsize=TYPE["emphasis"], color=INK,
                  pad=10)

    YC = 6.10
    axl.annotate("", xy=(9.40, YC), xytext=(0.60, YC),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=3.4))
    axl.text(0.60, YC + 0.42, "c, the running total", ha="left", va="bottom",
             color=TEAL, fontsize=TYPE["body"], fontweight="bold")

    def gate(x, sym, lab, col, up=True):
        axl.add_patch(plt.Circle((x, YC), 0.32, fc="white", ec=col, lw=2.4,
                                 zorder=4))
        axl.text(x, YC, sym, ha="center", va="center", zorder=5, color=INK,
                 fontsize=TYPE["body"], fontweight="bold")
        # `up` means the gate feeds INTO c (head at the pipe); the read-out
        # gate carries c away to h, so its head belongs at the bottom.
        head, tail = ((YC - 0.38, YC - 1.30) if up else (YC - 1.30, YC - 0.38))
        axl.annotate("", xy=(x, head), xytext=(x, tail),
                     arrowprops=dict(arrowstyle="->", color=col, lw=2.0))
        axl.text(x, YC - 1.52, lab, ha="center", va="top", color=col,
                 fontsize=TYPE["body"])

    gate(2.40, "\u00d7", "f\nforget", AMBER)
    gate(5.00, "+", "i \u00b7 g\nwrite", CYAN)
    gate(7.90, "\u00d7", "o\nread out", TEAL, up=False)

    axl.text(5.0, 2.60,
             "c  \u2190  f \u00b7 c  +  i \u00b7 g\n"
             "h  =  o \u00b7 tanh(c)",
             ha="center", va="center", color=INK, family="monospace",
             fontsize=TYPE["emphasis"])
    axl.text(5.0, 0.72,
             "f, i and o are GATES: 0 to 1.\n"
             "Each is a weighted sum of h and x,\n"
             "squashed into that range.",
             ha="center", va="center", color=MUTED, fontsize=TYPE["body"])

    # ---------------- right: one channel, through a promoter
    axr.set_xlim(0, 10); axr.set_ylim(0, 7.6); axr.axis("off")
    axr.set_title("One channel, one promoter", fontsize=TYPE["emphasis"],
                  color=INK, pad=10)

    x35 = sum(W35[b][j] for j, b in enumerate(WIN))
    c17 = C_AFTER * F_GATE ** 17
    c40 = C_AFTER * F_GATE ** 40
    lines = [
        ("at the \u221235", "lab", False),
        (f"x = {x35:+.1f},  i = {I_GATE:.2f},  g = {G_CAND:+.2f}",
         "mono", False),
        (f"c:  0.00  \u2192  {C_AFTER:.2f}", "mono", False),
        (f"then f = {F_GATE:.2f} at each quiet base", "lab", False),
        ("17 bases on \u2014 a promoter", "lab", True),
        (f"c = {C_AFTER:.2f} \u00d7 0.90^17  =  {c17:.3f}", "mono", True),
        ("40 bases on \u2014 not one", "lab", True),
        (f"c = {C_AFTER:.2f} \u00d7 0.90^40  =  {c40:.3f}", "mono", True),
    ]
    y = 7.05
    for txt, kind, hot in lines:
        axr.text(0.15 if kind == "lab" else 0.55, y, txt, ha="left",
                 va="center", color=TEAL if hot else
                 (INK if kind == "lab" else MUTED),
                 fontsize=TYPE["body"],
                 family="monospace" if kind == "mono" else None,
                 fontweight="bold" if hot else "normal")
        y -= 0.80

    axr.text(0.15, 0.38,
             f"{c17 / c40:.0f}\u00d7 more of the \u221235 survives to 17\n"
             f"bases than to 40. That ratio is the spacer.",
             ha="left", va="center", color=INK, fontsize=TYPE["body"])
    _save(fig, "s27_lstm_cell")


def fig_forget_halflife():
    """The forget gate is a half-life, in bases -- and nobody sets it.

    This is the payoff of the cell figure: f is fitted, per channel, so the
    distance scale the model measures spacing against is LEARNED. Two values
    of f give two half-lives, and 17 and 40 fall on opposite sides of one of
    them.
    """
    fig, (axl, axr) = plt.subplots(1, 2, figsize=(12.6, 4.6),
                                   gridspec_kw={"wspace": 0.22,
                                                "width_ratios": [1.12, 1.0]})

    d = np.arange(0, 51)
    for f, col, lx, ly, ha in ((0.90, TEAL, 22, 0.18, "left"),
                               (0.98, CYAN, 39, 0.72, "right")):
        hl = np.log(0.5) / np.log(f)
        axl.plot(d, f ** d, color=col, lw=2.8)
        axl.text(lx, ly, f"f = {f:.2f}\nhalf-life {hl:.0f}",
                 ha=ha, va="bottom", color=col,
                 fontsize=TYPE["body"], fontweight="bold")
    for x in (17, 40):
        axl.axvline(x, color=AMBER, lw=1.6, ls=(0, (4, 3)))
        axl.text(x, 1.04, f"{x}", ha="center", va="bottom", color=AMBER,
                 fontsize=TYPE["body"], fontweight="bold")
    axl.set_xlim(0, 50); axl.set_ylim(0, 1.0)
    axl.set_xlabel("bases since the \u221235", fontsize=TYPE["body"],
                   color=INK)
    axl.set_ylabel("how much is left in c", fontsize=TYPE["body"], color=INK)
    axl.tick_params(labelsize=TYPE["caption"])
    for side in ("top", "right"):
        axl.spines[side].set_visible(False)
    axl.spines["left"].set_color(RULE); axl.spines["bottom"].set_color(RULE)


    # ---------------- right: what the real layer is
    axr.set_xlim(0, 10); axr.set_ylim(0, 7.0); axr.axis("off")
    axr.set_title("The layer, as built", fontsize=TYPE["emphasis"], color=INK,
                  pad=10)
    for k in range(3):
        y = 5.35 - k * 1.22
        axr.add_patch(plt.Rectangle((1.30, y - 0.34), 7.4, 0.68, fc="white",
                                    ec=TEAL, lw=2.0, zorder=3))
        axr.annotate("", xy=(8.30, y + 0.16), xytext=(1.70, y + 0.16),
                     arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.8),
                     zorder=4)
        axr.annotate("", xy=(1.70, y - 0.18), xytext=(8.30, y - 0.18),
                     arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.8),
                     zorder=4)
        axr.text(9.00, y, f"layer {k + 1}", ha="left", va="center",
                 color=MUTED, fontsize=TYPE["body"])
    axr.text(5.0, 6.45, "Forward AND backward, three layers deep",
             ha="center", va="center", color=INK, fontsize=TYPE["body"])
    axr.text(5.0, 0.90,
             "h is 64 numbers each way.\n"
             "83 steps, not 165 \u2014 pooling.\n"
             "Backward lets a \u221235 AFTER\n"
             "the scored base count.",
             ha="center", va="center", color=INK, fontsize=TYPE["body"])
    _save(fig, "s27_forget_halflife")


def fig_two_classes():
    """The population the error threshold is about, drawn before the algebra.

    Both cohort readers stopped at the same place: the derivation compared a
    rate to the bare number 1 with no population anywhere on the slide, so
    there was nothing that could "hold" or stop holding. This is that
    missing object -- two classes, three arrows, and the race stated in
    words -- and it goes in front of the release so the room can reach the
    inequality instead of being told it.
    """
    fig, ax = plt.subplots(figsize=(12.0, 4.5))
    ax.set_xlim(0, 12.0); ax.set_ylim(0, 6.6); ax.axis("off")

    boxes = [(2.45, "FUNCTIONAL", "does the job", TEAL),
             (8.95, "BROKEN", "does not", MUTED)]
    for x, name, sub, col in boxes:
        ax.add_patch(plt.Rectangle((x - 1.70, 3.18), 3.40, 1.64, fc="white",
                                   ec=col, lw=2.8, zorder=3))
        ax.text(x, 4.36, name, ha="center", va="center", zorder=4,
                color=col, fontsize=TYPE["body"], fontweight="bold")
        ax.text(x, 3.64, sub, ha="center", va="center", zorder=4,
                color=MUTED, fontsize=TYPE["body"])

    # each class replicates: a loop above each box
    for x, rate, col in ((2.45, "a Q", TEAL), (8.95, "1", MUTED)):
        ax.annotate("", xy=(x + 0.55, 4.80), xytext=(x - 0.55, 4.80),
                    arrowprops=dict(arrowstyle="->", color=col, lw=2.4,
                                    connectionstyle="arc3,rad=-1.1"))
        ax.text(x, 5.98, f"replicates at {rate}", ha="center", va="center",
                color=col, fontsize=TYPE["body"], fontweight="bold")

    # mutation carries functional into broken, and never back
    ax.annotate("", xy=(7.20, 4.02), xytext=(4.20, 4.02),
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.8))
    ax.text(5.70, 4.34, "mutation", ha="center", va="bottom", color=AMBER,
            fontsize=TYPE["body"], fontweight="bold")
    ax.text(5.70, 3.52, "and not back", ha="center", va="top", color=AMBER,
            fontsize=TYPE["body"])

    ax.text(6.00, 2.30, "Only clean copies refill the functional class.",
            ha="center", va="center", color=INK, fontsize=TYPE["body"])
    ax.text(6.00, 1.42, "So it survives only if it refills itself at least\n"
                        "as fast as the class it is racing.",
            ha="center", va="center", color=INK, fontsize=TYPE["body"])
    ax.text(6.00, 0.35, "a = how much faster functional replicates than "
                        "broken.", ha="center", va="center", color=MUTED,
            fontsize=TYPE["body"])
    _save(fig, "s27_two_classes")


# ---------------------------------------------------------------- segment 2 --
T7_SEQ = "TAATACGACTCACTATA"
T3_SEQ = "AATTAACCCTCACTAAA"


def fig_t7_t3_align():
    """The six differences, aligned, numbered, with -11 marked.

    The slide asserted "six differences" over two proportional-font strings
    on separate lines. Nobody diffs that by eye, and slide 32 then calls one
    position "important" without the room ever having been shown where it
    is. So: one monospace column per position, the mismatches marked, and
    the session-6 object redrawn small beside it, since session 6 is
    twenty-one sessions back.
    """
    assert len(T7_SEQ) == len(T3_SEQ) == 17
    diff = [i for i in range(17) if T7_SEQ[i] != T3_SEQ[i]]

    fig, (axl, axr) = plt.subplots(1, 2, figsize=(12.4, 4.3),
                                   gridspec_kw={"wspace": 0.10,
                                                "width_ratios": [1.52, 1.0]})

    # ---------------- left: the alignment
    axl.set_xlim(-4.6, 17.4); axl.set_ylim(0, 6.0); axl.axis("off")
    X = lambda i: i + 0.5

    for i in diff:                                   # columns that differ
        axl.add_patch(plt.Rectangle((X(i) - 0.46, 2.72), 0.92, 2.12,
                                    fc=AMBER, alpha=0.18, ec="none",
                                    zorder=1))
    for row, (seq, lab, col) in enumerate(
            ((T7_SEQ, "T7 reads", TEAL), (T3_SEQ, "T3's", CYAN))):
        y = 4.28 - row * 1.00
        axl.text(-0.35, y, lab, ha="right", va="center", color=col,
                 fontsize=TYPE["body"], fontweight="bold")
        for i, b in enumerate(seq):
            hot = i in diff
            axl.text(X(i), y, b, ha="center", va="center", zorder=3,
                     family="monospace", fontsize=TYPE["body"],
                     color=INK if hot else MUTED,
                     fontweight="bold" if hot else "normal")

    for i in range(17):                              # a tick per column
        axl.plot([X(i), X(i)], [2.56, 2.70], color=MUTED, lw=1.4)
    for i in (0, 6, 16):                             # only these are labelled
        axl.text(X(i), 2.26, f"\u2212{17 - i}", ha="center", va="center",
                 color=MUTED, fontsize=TYPE["body"], family="monospace")

    m11 = 17 - 11                                    # the -11 column
    axl.annotate("", xy=(X(m11), 1.92), xytext=(X(m11), 1.20),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.2))
    axl.text(X(m11), 0.96, "\u221211: the base the hybrid\nkeeps as T7's",
             ha="center", va="top", color=TEAL, fontsize=TYPE["body"])
    axl.text(6.5, 5.50, f"{len(diff)} differences, shaded",
             ha="center", va="center", color=AMBER,
             fontsize=TYPE["body"], fontweight="bold")

    # ---------------- right: session 6's object, redrawn
    axr.set_xlim(0, 10); axr.set_ylim(0, 6.0); axr.axis("off")
    axr.set_title("Session 6, the same object", fontsize=TYPE["emphasis"],
                  color=INK, pad=8)
    axr.add_patch(plt.Rectangle((0.60, 2.30), 8.80, 0.50, fc="white",
                                ec=MUTED, lw=2.0, zorder=2))
    for x0, lab in ((1.60, "\u221235"), (6.20, "\u221210")):
        axr.add_patch(plt.Rectangle((x0, 2.30), 1.90, 0.50, fc=CYAN,
                                    alpha=0.35, ec=TEAL, lw=2.0, zorder=3))
        axr.text(x0 + 0.95, 2.55, lab, ha="center", va="center", zorder=4,
                 color=INK, fontsize=TYPE["body"], fontweight="bold")
    axr.add_patch(plt.Rectangle((3.45, 3.46), 2.20, 1.22, fc="white",
                                ec=TEAL, lw=2.4, zorder=3))
    axr.text(4.55, 4.07, "\u03c3", ha="center", va="center", zorder=4,
             color=TEAL, fontsize=TYPE["title"], fontweight="bold")
    for x0 in (2.55, 7.15):
        axr.annotate("", xy=(x0, 2.86), xytext=(4.55, 3.42),
                     arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.0))
    axr.text(5.0, 1.10, "A protein reading a short sequence.\n"
                        "T7 polymerase is the same kind of thing,\n"
                        "reading its own 17 bases.",
             ha="center", va="center", color=INK, fontsize=TYPE["body"])
    _save(fig, "s27_t7_t3_align")


def fig_stringency():
    """The knob with a wrong setting at each end, drawn.

    The hour's thesis is that designing the selection is the hard part, and
    the slide carrying it was four rows of prose. Both failure modes are
    asserted there and nothing is drawn, so there is no axis for the room to
    point at. This is that axis.

    The curve is a schematic -- Esvelt reports no population-versus-
    stringency sweep -- and the figure says so on its face. The three stage
    DURATIONS are the paper's (Fig. 3a: 60, 48 and 84 h).
    """
    fig, ax = plt.subplots(figsize=(12.2, 4.6))
    x = np.linspace(0, 10, 400)
    pop = 1.0 / (1.0 + np.exp(2.3 * (x - 6.6)))      # falls off a cliff

    ax.fill_between([0, 3.1], 0, 1.24, color=MUTED, alpha=0.12, zorder=0)
    ax.fill_between([3.1, 6.1], 0, 1.24, color=CYAN, alpha=0.16, zorder=0)
    ax.fill_between([6.1, 10], 0, 1.24, color=AMBER, alpha=0.14, zorder=0)
    ax.plot(x, pop, color=TEAL, lw=3.2, zorder=3)

    ax.text(1.55, 1.12, "TOO EASY", ha="center", color=MUTED,
            fontsize=TYPE["body"], fontweight="bold")
    ax.text(1.55, 0.86, "everything propagates;\nthe population stalls",
            ha="center", va="top", color=MUTED, fontsize=TYPE["body"])
    ax.text(4.60, 1.12, "THE WINDOW", ha="center", color=TEAL,
            fontsize=TYPE["body"], fontweight="bold")
    ax.text(4.60, 0.80, "better variants\nout-replicate the rest",
            ha="center", va="top", color=TEAL, fontsize=TYPE["body"])
    ax.text(8.05, 1.12, "TOO HARD", ha="center", color=AMBER,
            fontsize=TYPE["body"], fontweight="bold")
    ax.text(8.05, 0.86, "nothing propagates;\nwashout",
            ha="center", va="top", color=AMBER, fontsize=TYPE["body"])

    # where the staircase actually sat
    ax.annotate("", xy=(8.80, 0.04), xytext=(8.80, 0.26),
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.4))
    ax.text(8.80, 0.30, "first try: T3 straight in",
            ha="center", va="bottom", color=AMBER, fontsize=TYPE["body"])
    for sx in (3.85, 4.85, 5.80):
        ax.plot([sx], [1.0 / (1.0 + np.exp(2.3 * (sx - 6.6)))], "o",
                ms=13, color=TEAL, zorder=5)
    ax.annotate("", xy=(5.95, 0.34), xytext=(3.70, 0.34),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.6))
    ax.text(4.85, 0.40, "the staircase", ha="center", va="bottom",
            color=TEAL, fontsize=TYPE["body"], fontweight="bold")
    ax.text(4.85, 0.08, "60 h  \u2192  48 h  \u2192  84 h",
            ha="center", va="bottom", color=INK, fontsize=TYPE["body"])

    ax.set_xlim(0, 10); ax.set_ylim(0, 1.30)
    ax.set_xlabel("STRINGENCY  \u2014  how little pIII a given activity "
                  "buys  \u2192", fontsize=TYPE["body"], color=INK,
                  labelpad=10)
    ax.set_ylabel("phage left in\nthe lagoon", fontsize=TYPE["body"],
                  color=INK)
    ax.set_xticks([]); ax.set_yticks([])
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(RULE); ax.spines["bottom"].set_color(RULE)
    fig.tight_layout(rect=(0, 0.17, 1, 1))
    fig.text(0.5, 0.015, "Schematic curve; the three stage durations are "
                         "the paper's.\nRaising accessory-plasmid copy "
                         "number, or strengthening\nthe RBS before gene "
                         "III, moves you LEFT.",
             ha="center", va="bottom", color=MUTED, fontsize=TYPE["body"])
    fig.savefig(f"{OUT}/s27_stringency.png")
    plt.close(fig)


# ---------------------------------------------------------------- segment 3 --
def fig_allele_lattice():
    """How to read a 32-allele lattice, before the paper's version of one.

    Thirty-two nodes, five coded positions, a colour scale and two
    highlighted paths arriving in one shot is a picture, not a comparison.
    This teaches the OBJECT -- five switches, 2^5 combinations, one layer per
    extra mutation -- so the paper's figure can then be read rather than
    decoded.
    """
    fig, ax = plt.subplots(figsize=(12.2, 4.5))
    ax.set_xlim(0, 12.2); ax.set_ylim(-1.0, 6.4); ax.axis("off")

    from math import comb
    LAYER_Y = [0.80, 1.95, 3.10, 4.25, 5.40]
    # layers 0..5 by how many mutations are on; draw counts, not all 32 names
    cols = [TEAL, CYAN, CYAN, CYAN, CYAN, AMBER]
    xs = 1.10
    for k in range(6):
        y = 0.70 + k * 1.02
        n = comb(5, k)
        w = 0.30
        total = n * w + (n - 1) * 0.12
        x0 = 4.85 - total / 2
        for j in range(n):
            ax.add_patch(plt.Rectangle((x0 + j * (w + 0.12), y - 0.17), w,
                                       0.34, fc=cols[k], alpha=0.75,
                                       ec="white", lw=1.0, zorder=3))
        ax.text(9.05, y, f"{k} mutation{'s' if k != 1 else ''}:  {n}",
                ha="left", va="center", color=MUTED, fontsize=TYPE["body"])
    ax.text(4.45, 0.70, "wild type", ha="right", va="center", color=TEAL,
            fontsize=TYPE["body"], fontweight="bold")
    ax.text(4.45, 5.80, "all five", ha="right", va="center", color=AMBER,
            fontsize=TYPE["body"], fontweight="bold")
    ax.annotate("", xy=(1.05, 5.70), xytext=(1.05, 0.60),
                arrowprops=dict(arrowstyle="->", color=INK, lw=2.2))
    ax.text(0.78, 3.15, "one more mutation per layer", ha="center",
            va="center", color=INK, fontsize=TYPE["body"], rotation=90)
    ax.text(9.05, -0.52, "1 + 5 + 10 + 10 + 5 + 1  =  32 strains,\n"
                         "every one built and measured.",
            ha="left", va="center", color=INK, fontsize=TYPE["body"])
    _save(fig, "s27_allele_lattice")


FIGURES = [fig_filter_math, fig_scanner, fig_why_order, fig_lstm_cell,
           fig_forget_halflife, fig_dense_reuse, fig_two_classes,
           fig_t7_t3_align, fig_stringency, fig_allele_lattice]
