"""Session 26 figures -- therapeutic circuits, Xie 2011's HeLa classifier.

EVERY FIGURE IS AUTHORED AT THE EXACT HEIGHT OF THE DECK BAND THAT HOLDS IT.
`theme.image_centered(band=b)` fits the PNG inside (10.2, b) preserving aspect,
so a figure taller than its band is scaled DOWN and every label inside it goes
down with it. On 15 November all five of these were over-tall and
`tools/figure_fit.py` found 20 pt type landing between 12.0 and 18.5 pt --
below the floor Adam raised by hand in Dwinelle 219. Height here must equal
band there; changing one without the other silently breaks the floor.

ONE MODEL PER FIGURE AND THE MODEL IS NAMED ON THE FIGURE (session 21's rule,
kept by 22-25). This session has two composition models that act on the same
matrix and disagree -- the PRODUCT over five modules and MIN() over them -- so
every figure says which one drew it.

EVERY NUMBER HERE COMES OUT OF `posb.classifiers`, the same functions PS9
imports, with two declared exceptions that the library cannot supply because
it holds no data (its own module docstring says so): the Fig. 3C / 4A / 4B
digitized counts in `DIGITIZED_COUNTS`, which are quoted from
`sessions/s26-therapeutics/NUMBERS.md` with their section numbers, and the
plotted SDs. Nothing on these figures is measured by us.

THE CONVENTION IS MARKER LEVELS, settled by Adam on 9 November 2026: start
from what we would measure in the cell to drive design and operation. Fig. 2D
plots SENSOR OUTPUTS with the three NOT terms already applied inside the
sensors, so the matrix is converted at the data boundary -- normalize per
column, then `marker_levels_from_sensor_outputs` -- before anything reasons
about it. `NUMBERS.md` 2.2's three-decimal sensor outputs are NORMATIVE: they
are the only version of the matrix a student can see and reproduce.

WHAT FIGHT 1 NOW SAYS, AND IT CHANGED ON 15 NOVEMBER 2026. The prior-years
"Logic Therapies" block teaches, from Gam 2018, that multiplying fold changes
does not predict a multi-input sensor -- which reads as a refutation of this
session's arithmetic. It is not, and the reason is structural. Gam, Babb &
Weiss, Nat Commun 9:2430 (2018), read in full: target-site sets WITHIN one UTR
interact ANTAGONISTICALLY, so knockdown is set by the single highest-activity
set (operationally, the minimum reporter expression of any single-input sensor
in that UTR), while sets ACROSS the 5' and 3' UTRs interact SYNERGISTICALLY
and multiply. min() and the product are therefore not rival models to choose
between: they are the composition rules at two different structural levels.
Gam's experiments are all target sites on ONE reporter mRNA; the paper does
not address composition across separate transcripts or constructs, and it
cites Xie 2011 once, in its introduction, without analyzing it. Xie composes
five SEPARATE sensor modules, so Gam does not refute Xie's product -- it
refutes multiplying sites inside one UTR, which is what happens INSIDE each of
Xie's modules, each carrying four repeats.

THE DIRECTION IS VERIFIED AND IT IS THE ONE THAT MATTERS HERE. Gam: additive
and synergistic predictions consistently overestimated miRNA activity, and
three high-activity target sets (12 sites) barely increased repression beyond
the single strongest set. Over-predicted repression is over-predicted
selectivity, so Xie's margin is an UPPER BOUND and the true false-positive
rate is worse than this matrix says. `fig_model_vs_measured` carries that as the
bracket's direction, not as a shrug. An earlier draft of the session planned
to leave the direction open because it rested on one sentence of a speaker
note; it no longer does.

Run:  python tools/build_figures.py s26
"""
import itertools
import textwrap

import matplotlib.pyplot as plt
import numpy as np

from figures.style import (use, TEAL, CYAN, AMBER, GREEN, RED, MUTED, INK,
                           RULE, TYPE)
from figures import _canvas
from posb import classifiers as C

LBL = TYPE["body"]
CAP = TYPE["caption"]      # literature citations only, never a label
PAGE = "#F8FAF9"
OUT = "figures/build"

MARKERS = ["miR-21", "miR-17-30a", "miR-141", "miR-142(3p)", "miR-146a"]
SHORT = {"miR-21": "21", "miR-17-30a": "17-30a", "miR-141": "141",
         "miR-142(3p)": "142(3p)", "miR-146a": "146a"}
LINES = ["DAOY", "HEK293", "HeLa", "MCF-7", "SH-SY5Y", "SKBR3", "T47D"]
POS = "HeLa"

# NUMBERS.md 2.2 -- Fig. 2D SENSOR OUTPUTS, rel. u., DIGITIZED 8 Nov 2026.
# Three decimals, and 2.2 is normative for everything downstream.
MATRIX = [
    [0.420, 0.429, 0.961, 0.697, 0.417],
    [0.010, 0.078, 1.106, 0.993, 1.230],
    [0.933, 0.717, 0.894, 0.849, 0.854],
    [0.931, 0.405, 0.106, 1.019, 1.033],
    [0.090, 0.242, 1.072, 0.963, 1.063],
    [0.525, 0.755, 0.544, 0.817, 0.938],
    [0.560, 0.690, 0.789, 0.994, 0.970],
]
SENSE = {"miR-21": "high", "miR-17-30a": "high", "miR-141": "absent",
         "miR-142(3p)": "absent", "miR-146a": "absent"}

# NUMBERS.md 3.5 / 4.3 / 5.1 / 6.1 -- DIGITIZED, and the library holds no
# data, so these are quoted rather than computed. Each is (value, where).
DIGITIZED_COUNTS = {
    "ke_hek_mixture": (0.3604, "NUMBERS 5.1, (1906-1276)/(1906-158)"),
    "ke_hek_alone": (0.145, "NUMBERS 4.3, Fig. 3C(right) digitized"),
    "out_hek_fig4a": (0.1251, "NUMBERS 6.1, (605-353)/(2368-353)"),
}


def _levels():
    """The four-line recipe, which is also the one students type.

    `normalize_responses` takes a dict and `marker_levels_from_sensor_outputs`
    takes a matrix, so they do not compose. DESIGN.md 9 calls this the one
    library gap students will hit. It is NOT closed by adding a helper before
    3 December: `posb/` is frozen while PS9 is out, and PS9 hands students
    this recipe directly.
    """
    raw = {ln: dict(zip(MARKERS, row)) for ln, row in zip(LINES, MATRIX)}
    norm = C.normalize_responses(raw, MARKERS)
    nmat = [[norm[ln][m] for m in MARKERS] for ln in LINES]
    return C.marker_levels_from_sensor_outputs(nmat, LINES, MARKERS, SENSE)


LEVELS = _levels()
PRODUCT = C.classifier_output(LEVELS, MARKERS, SENSE)
TERMS = {ln: [C.sensor_response(LEVELS[ln][m], SENSE[m]) for m in MARKERS]
         for ln in LINES}
MINMODEL = {ln: min(TERMS[ln]) for ln in LINES}

# XIE'S OWN MEASUREMENT OF THE COMPLETE CIRCUIT -- Fig. 3A, bottom row,
# "Relative units", digitized 15 November 2026 from page 4 of the paper
# rendered at 300 dpi. Bar fills detected by color and measured against the
# common baseline; heights are reported as FRACTIONS OF HeLa, which is a ratio
# of pixel heights and so needs no axis calibration.
#
# This is the quantity the deck reconstructs from Fig. 2D and the product
# rule, measured instead. Xie, p. 1309: "the complete circuit performs as
# desired experimentally, resulting in an output that is substantially higher
# in HeLa cells both in absolute and relative units as compared with the other
# cell lines in the set (Fig. 3A, bottom row, and fig. S5E)." The SOM (p. 16)
# gives the normalization: "average output signals in different cell lines
# were normalized to the average output upper bound in that cell line."
#
# MCF-7 and SKBR3 have no fill above the baseline at this resolution; they are
# recorded as 0.000 and described as at or below the panel's resolution rather
# than as measured zeros.
MEASURED = {"HeLa": 1.000, "DAOY": 0.202, "SH-SY5Y": 0.088, "T47D": 0.088,
            "HEK293": 0.009, "SKBR3": 0.000, "MCF-7": 0.000}
MEASURED_FLOOR = 0.01          # what the printed panel can resolve
NEG = [ln for ln in LINES if ln != POS]

def _margin(out):
    hi = out[POS]
    runner = max(NEG, key=lambda k: out[k])
    return hi, runner, out[runner], hi / out[runner]


def _save(fig, name, floor):
    """Every figure in this module pins its canvas. See `_canvas.save`."""
    return _canvas.save(fig, name, floor, tight=False)


def _plate(pad=0.3):
    """Page-colored backing for a label that sits over plotted data."""
    return dict(facecolor=PAGE, edgecolor="none", pad=pad)


# NO SOURCE LINE GOES INSIDE A FIGURE IN THIS MODULE. It used to, at caption
# size, and `tools/figure_fit.py` was right to refuse it: every piece of text
# inside a figure is content the room reads off a wall, so it sits at the body
# floor, and TYPE["caption"] inside a figure is for a literature citation and
# nothing else (s25's own rule, which scores 0 problems over 31 figures).
# A 20 pt source line would eat the panel, so the source moved OUT -- each of
# these five figures is cited by `d.sources()` on the slide that places it.


# =====================================================================
# Move 3 -- the false positive is defined, and the definition is a CHOICE.
# =====================================================================

def fig_marker_pattern(name="s26_marker_pattern"):
    """The classification problem before any biology: five markers, four types.

    Lifted from the prior years' own teaching device (a hypothetical A-E panel
    across four cell types, with a poll asking the minimum number of markers)
    and drawn rather than tabulated, so the room can look for the pattern.

    THE ANSWER IS TWO, and it is A AND B: the target is the only column with
    both high. No single marker separates it -- A is high in two columns, B in
    three, and each of C, D, E is low in at least two. Verified by exhaustion
    in the print line below, which also reports that no single marker works.

    Deliberately an AND of two POSITIVE literals, because Xie's real answer
    needs three NOTs as well. The toy is the easy case; the contrast is the
    point.
    """
    use()
    cols = ["tumor\nsubtype 1", "tumor\nsubtype 2", "healthy 1", "healthy 2"]
    rows = ["A", "B", "C", "D", "E"]
    HI = [[1, 0, 1, 0],
          [1, 1, 0, 1],
          [0, 0, 1, 1],
          [0, 0, 0, 1],
          [0, 1, 0, 0]]
    fig, ax = plt.subplots(figsize=(10.2, 3.60))
    fig.subplots_adjust(left=0.10, right=0.97, top=0.80, bottom=0.08)
    for i, r in enumerate(rows):
        for j in range(len(cols)):
            y = len(rows) - 1 - i
            ax.add_patch(plt.Rectangle((j, y), 1, 1, lw=2.0,
                                       edgecolor="white",
                                       facecolor=TEAL if HI[i][j] else "#e7eceb"))
            ax.text(j + 0.5, y + 0.5, "HIGH" if HI[i][j] else "low",
                    ha="center", va="center", fontsize=LBL,
                    color="white" if HI[i][j] else MUTED)
    ax.add_patch(plt.Rectangle((0, 0), 1, len(rows), lw=4.0,
                               edgecolor=RED, facecolor="none", zorder=5))
    ax.set_xlim(-0.04, len(cols) + 0.04)
    ax.set_ylim(-0.04, len(rows) + 0.04)
    ax.set_xticks([j + 0.5 for j in range(len(cols))])
    ax.set_xticklabels(cols, fontsize=LBL)
    ax.set_yticks([len(rows) - 0.5 - i for i in range(len(rows))])
    ax.set_yticklabels(rows, fontsize=LBL)
    ax.xaxis.tick_top()
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    singles = [rows[i] for i in range(len(rows))
               if all(HI[i][0] != HI[i][j] for j in (1, 2, 3))]
    print(f"  .. {name}: markers separating the target alone: "
          f"{singles or 'none'}; A AND B separates it: "
          f"{all(not (HI[0][j] and HI[1][j]) for j in (1, 2, 3))}")
    return _save(fig, name, LBL)


def _cold_start_panel(name, stage):
    """One frame of the cold-start build. Adam, 22 November: "it is hard to
    go from slide 18 to 19. We do not work out where those curves come from.
    WE need to be explicit about it. Take them through it step by step."

    So the picture is built in four frames alongside the algebra rather than
    arriving whole:

      1  axes and the starting state -- both arms at zero output
      2  the NOT arm: the repressor IS the input, already present
      3  the HIGH arm while LacI is still being made: CAGop runs
      4  LacI arrives, the promoter shuts, and the spike decays

    The model is unchanged from the single-panel version and so are its
    caveats: first-order LacI accumulation, a Hill response at CAGop, and
    output protein that ACCUMULATES -- killing needs protein, so the hazard
    is the area under the spike, not its height. SKETCH, said on the figure;
    where the lethal dose sits against that peak is what nobody measured.
    """
    use()
    t = np.linspace(0, 24, 1200)
    dt = t[1] - t[0]
    lac = 1 - np.exp(-t / 3.0)
    def accumulate(drive, tau=6.0):
        o = np.zeros_like(t)
        for i in range(1, len(t)):
            o[i] = o[i - 1] + dt * (drive[i - 1] - o[i - 1] / tau)
        return o
    high_arm = accumulate(1.0 / (1.0 + (lac / 0.18) ** 3))
    # The NOT arm leaks -- these sensors are not perfect and the hour says
    # so -- but at 0.010 drive the leak accumulated to 0.059 and CROSSED the
    # decayed HIGH arm at 21.7 h, so the arm the slide calls safe ended the
    # window holding more output than the one with the glitch. Two critics
    # read the crossing off the render on 23 November. 0.0033 plateaus at
    # 0.019, clear of the HIGH arm's 0.051 tail for the whole 24 h.
    not_arm = accumulate(np.full_like(t, 0.0033))
    # 5.4 x 4.9 is the left column of a split derivation slide (theme.py
    # derivation_fig), so every label here is short enough to live in 5.4in
    # at the 20 pt floor.
    fig, ax = plt.subplots(figsize=(5.4, 4.9))
    fig.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.14)
    ax.axhline(0.45, lw=2.0, color=RED, ls=(0, (5, 4)))
    ax.text(23.4, 0.48, "lethal dose?", fontsize=LBL, color=RED, ha="right")
    if stage == 1:
        ax.text(1.2, 0.26, "both arms\nstart at zero", fontsize=LBL,
                color=MUTED, va="center", linespacing=1.3)
    if stage >= 2:
        ax.plot(t, not_arm, lw=3.4, color=AMBER)
        ax.text(23.4, 0.23, "NOT arm \u2014 leak", fontsize=LBL,
                color=AMBER, ha="right")
    if stage == 3:
        rise = t <= 1.45
        ax.plot(t[rise], high_arm[rise], lw=3.4, color=TEAL)
        ax.text(2.6, 0.47, "no LacI yet", fontsize=LBL, color=TEAL)
    if stage >= 4:
        ax.plot(t, high_arm, lw=3.4, color=TEAL)
        ax.text(3.4, 0.66, "HIGH arm", fontsize=LBL, color=TEAL)
    ax.set_xlim(0, 24)
    ax.set_ylim(-0.03, 0.80)
    ax.set_xlabel("hours since it arrived", fontsize=LBL)
    ax.set_ylabel("killer protein", fontsize=LBL)
    ax.set_xticks([0, 12, 24])
    ax.set_yticks([])
    ax.tick_params(labelsize=LBL)
    ax.set_title("a cell to SPARE  \u2014  sketch", fontsize=LBL, color=INK,
                 loc="left", pad=6)
    if stage >= 4:
        over = t[high_arm > 0.45]
        print(f"  .. {name}: peak {high_arm.max():.2f} at "
              f"{t[high_arm.argmax()]:.1f} h, over the line "
              f"{over[-1]-over[0]:.1f} h; NOT arm tops {not_arm.max():.3f}")
    else:
        print(f"  .. {name}: build frame {stage} of 4")
    return _save(fig, name, LBL)


def fig_cold_start_1(name="s26_cold_start_1"):
    """Frame 1: the starting state."""
    return _cold_start_panel(name, 1)


def fig_cold_start_2(name="s26_cold_start_2"):
    """Frame 2: the NOT arm, whose repressor is the input itself."""
    return _cold_start_panel(name, 2)


def fig_cold_start_3(name="s26_cold_start_3"):
    """Frame 3: the HIGH arm while LacI is still being built."""
    return _cold_start_panel(name, 3)


def fig_cold_start_4(name="s26_cold_start_4"):
    """Frame 4: LacI arrives and the spike decays."""
    return _cold_start_panel(name, 4)



def fig_threshold_staircase(name="s26_threshold_staircase"):
    """How many lines the circuit calls positive, as the cut moves.

    The count can only change where a negative line's own output sits, so the
    curve is a STAIRCASE with one step per negative line and nowhere else --
    six steps, six negatives. That is the figure's teaching point: the false
    positive count is not a continuous dial, and "tighten the threshold a
    little" buys nothing at all until the cut crosses a line.

    Xie's printed 20% cut lands inside the WIDEST tread, which runs from
    0.116 to 0.381 of HeLa's output -- a 3.3x span over which the answer is
    2 of 6 and does not move. A student who reads the cut as finely tuned is
    reading precision the data cannot carry.

    SENSITIVITY IS THE SECOND TRACE AND IT TAKES TWO VALUES. With exactly one
    positive line, TP is 1 or 0, so sensitivity = TP/(TP+FN) is 1 or 0 with
    nothing in between, and it falls only when the cut passes HeLa itself.
    Specificity = TN/N- is the staircase read upside down. PILOT-SPEC 4 item
    5 requires both ratios as counts of LINES on a surface; the deck prints
    the two formulas in body type beside this picture.

    MODEL: the product over five markers, marker-level convention, cuts
    relative to HeLa's output.
    """
    use()
    hi = PRODUCT[POS]
    # The library refuses a relative cut outside (0, 1]: above 1 the positive
    # line does not clear its own cut, which it says is a statement to make
    # rather than a classifier to score. So the sweep IS the legal range.
    cuts = np.linspace(1e-4, 1.0, 2000)
    fp = np.array([C.confusion(LEVELS, MARKERS, SENSE, POS, t,
                               relative=True).fp for t in cuts])
    sens = np.array([C.confusion(LEVELS, MARKERS, SENSE, POS, t,
                                 relative=True).sensitivity for t in cuts])
    breaks = sorted(PRODUCT[ln] / hi for ln in NEG)

    fig, ax = plt.subplots(figsize=(10.2, 3.30))
    fig.subplots_adjust(left=0.09, right=0.91, top=0.97, bottom=0.20)
    ax.step(cuts, fp, where="post", color=TEAL, lw=3.0,
            label="false positives (of 6)")
    ax2 = ax.twinx()
    # THE LABEL NAMES THE RELATIVE CONVENTION, NOT THE SINGLE POSITIVE LINE,
    # and the two are different claims. One positive line is why sensitivity
    # takes only TWO values; the cut being a fraction of y+ ITSELF is why the
    # reachable one is always 1. PS9's reader brief pays half a mark for
    # exactly that distinction (Q10a item 2) and refuses the answer that
    # treats it as a fact about the markers -- so a deck surface that
    # conflates them teaches the answer the brief will not accept.
    ax2.plot(cuts, sens, color=AMBER, lw=2.6, ls="--",
             label="sensitivity")
    ax2.set_ylim(-0.10, 1.28)
    ax2.set_yticks([0, 1])
    ax2.set_ylabel("sensitivity", color=AMBER, fontsize=LBL)
    ax2.tick_params(axis="y", labelcolor=AMBER, labelsize=LBL)

    for b in breaks:
        ax.axvline(b, color=RULE, lw=1.0, zorder=0)
    # The FP = 2 tread: above DAOY (breaks[3]) and up to and including
    # SKBR3 (breaks[4]). An earlier draft took breaks[4:6] and reported the
    # FP = 1 tread at 1.78x, which contradicts DESIGN's 3.3x span. The
    # printed diagnostic below is what caught it; keep it printing.
    lo, widest = breaks[3], breaks[4]
    ax.axvspan(lo, widest, color=CYAN, alpha=0.16, zorder=0)
    ax.axvline(0.20, color=RED, lw=2.0, ls=":")
    ax.annotate("Xie's cut, 20%", xy=(0.205, 4.15), xytext=(0.40, 4.05),
                fontsize=LBL, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.6))
    ax.annotate(f"2 of 6 over a {widest / lo:.1f}x span",
                xy=((lo + widest) / 2, 2.08), xytext=(0.42, 2.72),
                fontsize=LBL, color=INK,
                arrowprops=dict(arrowstyle="->", color=INK, lw=1.6))
    ax.annotate(f"FP = 0 above {breaks[5]:.3f}",
                xy=(breaks[5], 0.10), xytext=(0.74, 4.55),
                fontsize=LBL, color=TEAL, bbox=_plate(),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.6))
    ax.set_xlabel("cut, as a fraction of HeLa's output  $y_c / y_+$   "
                  "(RELATIVE convention)", fontsize=LBL)
    ax.set_ylabel("false positives (of 6)", color=TEAL, fontsize=LBL)
    ax.set_xlim(0, 1.02)
    ax.set_ylim(-0.25, 7.6)
    ax.set_yticks(range(7))
    ax.tick_params(labelsize=LBL)
    # NO LEGEND. It carried two entries, "false positives (of 6)" and
    # "sensitivity", and both duplicate an axis that is already colored to
    # match its curve. Anchored at the top it sat on the sensitivity line
    # itself, which runs flat at y = 6, so the dashes struck the word
    # through; moved down it hit "Xie's cut, 20%", and moved right it hit
    # both annotations -- the box is about 4 in wide and this panel has no
    # 4 in of clear space. figure_fit never flagged the first of those,
    # because a legend label crossed by the line it is the key FOR is not a
    # collision it looks for. The axis labels carry the key instead.
    print(f"  .. {name}: steps at " +
          ", ".join(f"{b:.6f}" for b in breaks) +
          f"; widest tread {lo:.6f}-{widest:.6f} = {widest / lo:.3f}x")
    return _save(fig, name, LBL)


# =====================================================================
# Move 4 -- no single marker does the work.
# =====================================================================

def fig_marker_margins(name="s26_marker_margins"):
    """HeLa is the top line on ONE of the five markers, and wins on all five.

    Each column is one marker's term as the classifier sees it -- the level
    for a HIGH marker, 1 - level for a NOT marker -- so a term near 1 is a
    line the marker does not reject. HeLa tops only miR-21, and there by
    0.002 over MCF-7, which is 0.029 of HeLa's own plotted SD on that sensor:
    it is not a separation at all. On the other four markers some other line
    sits above HeLa.

    The product column on the right is the whole argument. No marker
    identifies HeLa; the product does, by 1.48x. What rejects MCF-7 is not
    the marker a student reaches for first -- miR-21 cannot tell them apart
    -- it is miR-141, where MCF-7 pays a factor of ten.

    MODEL: the product over five markers, marker-level convention.
    """
    use()
    fig, ax = plt.subplots(figsize=(10.2, 4.30))
    fig.subplots_adjust(left=0.175, right=0.97, top=0.90, bottom=0.17)
    xs = np.arange(len(MARKERS) + 1, dtype=float)
    xs[-1] += 0.40                       # the product sits apart, it is not a marker

    # ADAM, 22 NOVEMBER: "Slide 37 seems to imply that 21 is sufficient for
    # identifying HeLa and is unclearly labeled." It did, and the cause was
    # here: the red bar marked the best competitor ONLY where that competitor
    # BEAT HeLa. On miR-21 HeLa is (barely) top, so no bar was drawn and HeLa
    # sat alone at the ceiling -- which reads as "this marker separates".
    # The best competitor is now drawn in EVERY column, so miR-21 shows what
    # it is: a tie, with HeLa ahead by less than its own error bar.
    for j, m in enumerate(MARKERS):
        col = [TERMS[ln][j] for ln in LINES]
        rivals = [(TERMS[ln][j], ln) for ln in LINES if ln != POS]
        best, who = max(rivals)
        for ln, v in zip(LINES, col):
            if ln == POS:
                continue
            ax.plot(j, v, "o", ms=9, mfc="white", mec=MUTED, mew=1.8, zorder=2)
        ax.plot(j, TERMS[POS][j], "o", ms=14, color=TEAL, zorder=4)
        ax.plot(j, best, "_", ms=26, color=RED, mew=3.0, zorder=3)
        if best > TERMS[POS][j]:
            # stagger: adjacent winners' names sit at the same height and
            # their boxes touch, so alternate columns are lifted
            ax.text(j, best + (0.055 if j % 2 else 0.20), who, ha="center",
                    fontsize=LBL, color=RED, va="bottom")
        else:
            ax.text(j, best - 0.075, who, ha="center", fontsize=LBL,
                    color=RED, va="top")

    px = xs[-1]
    for ln in NEG:
        ax.plot(px, PRODUCT[ln], "o", ms=9, mfc="white", mec=MUTED, mew=1.8)
    ax.plot(px, PRODUCT[POS], "o", ms=14, color=TEAL)
    hi, runner, rv, mar = _margin(PRODUCT)
    ax.annotate("", xy=(px + 0.22, hi), xytext=(px + 0.22, rv),
                arrowprops=dict(arrowstyle="<->", color=TEAL, lw=2.0))
    # 3 dp, not 2: the deck says 1.475x on slides 31, 37, 39, 49 and 50,
    # and a figure reading 1.48x against that is a count disagreement
    # (deck-bar F7). Flagged by the visual pass, 23 November.
    ax.text(px + 0.34, (hi + rv) / 2, f"{mar:.3f}x", fontsize=LBL,
            color=TEAL, va="center")

    gap = TERMS[POS][0] - max(TERMS[ln][0] for ln in NEG)
    ax.set_xticks(list(range(len(MARKERS))) + [px])
    ax.set_xticklabels([SHORT[m] for m in MARKERS] + ["PRODUCT\nof all five"],
                       fontsize=LBL)
    ax.set_ylabel("each marker's term\n(0 to 1)", fontsize=LBL)
    ax.set_xlim(-0.62, xs[-1] + 0.95)
    ax.set_ylim(-0.04, 1.62)
    ax.tick_params(axis="y", labelsize=LBL)
    ax.text(0.0, 1.02, "one point per cell line.   teal = HeLa.   "
            "red bar = best rival.",
            transform=ax.transAxes, fontsize=LBL, color=MUTED, va="bottom")
    print(f"  .. {name}: HeLa tops {sum(1 for j in range(5) if TERMS[POS][j] >= max(TERMS[ln][j] for ln in LINES) - 1e-12)} of 5 markers; "
          f"miR-21 gap {gap:.4f}; product margin {mar:.6f}x")
    return _save(fig, name, LBL)


# =====================================================================
# Move 4 -- FIGHT 1. The two composition rules, and which level each governs.
# =====================================================================

def fig_model_vs_measured(name="s26_model_vs_measured"):
    """Our product model against Xie's measurement of the same circuit.

    REPLACES fig_min_vs_product, 15 November 2026. That figure put the
    product against a strongest-set rule imported from Gam, and both the rule
    and its direction were wrong for this system -- Xie measured the same
    composite himself (fig. S5B) and reports the combined effect of the three
    HeLa-low sensors as STRONGER than the product prediction, not weaker.

    What this figure says, and it is the session's pivot. The deck spends ten
    slides building the classifier output from Fig. 2D's single-sensor
    responses under an independence assumption. Xie built the circuit and
    measured that same output in the same seven lines. The two disagree:

      - the model's margin is 1.475x; the measurement's is 4.96x;
      - the model's nearest negative line is T47D; the measurement's is DAOY,
        which the model ranks FOURTH;
      - the model puts T47D and SKBR3 above Xie's 20% cut, and measured, those
        two are the furthest BELOW it -- SKBR3 sits at the panel's floor.

    So the model is not merely pessimistic by a factor. It names the wrong
    lines. That is the strongest available argument for the session's own
    standard: an independence model over single-sensor data cannot tell you
    which line is dangerous, and only the built circuit can.

    LINEAR AXIS, AS A FRACTION OF HeLa. Both quantities are outputs relative
    to the positive line, so the ratio is the comparison and no calibration is
    needed. A log axis would bury the cut, which is the one place the room has
    to look.

    MODEL: ours (product over five terms, Fig. 2D) against Xie Fig. 3A bottom
    row (measurement).
    """
    use()
    model = {ln: PRODUCT[ln] / PRODUCT[POS] for ln in LINES}
    order = sorted(LINES, key=lambda l: -MEASURED[l])
    fig, ax = plt.subplots(figsize=(10.2, 3.15))
    fig.subplots_adjust(left=0.17, right=0.97, top=0.97, bottom=0.21)
    y = np.arange(len(order))[::-1]
    for yi, ln in zip(y, order):
        ax.plot([model[ln], MEASURED[ln]], [yi, yi], color=RULE, lw=2.4,
                zorder=1, solid_capstyle="round")
    ax.axvline(0.20, color=RED, ls=":", lw=2.4, zorder=0)
    ax.plot([model[ln] for ln in order], y, "o", ms=13, color=TEAL,
            label="our model", zorder=3)
    ax.plot([MEASURED[ln] for ln in order], y, "s", ms=11, color=AMBER,
            label="Xie, measured", zorder=3)
    ax.text(0.205, -1.5, "Xie's 20% cut", fontsize=LBL, color=RED,
            ha="left", va="center")
    ax.set_yticks(y)
    ax.set_yticklabels(order, fontsize=LBL)
    ax.get_yticklabels()[0].set_color(TEAL)
    ax.set_xlim(-0.04, 1.08)
    ax.set_xticks([0, 0.2, 0.5, 1.0])
    ax.set_ylim(-2.1, len(order) - 0.2)
    ax.set_xlabel("output, as a fraction of HeLa", fontsize=LBL)
    ax.tick_params(axis="x", labelsize=LBL)
    ax.legend(loc="lower right", frameon=False, fontsize=LBL, ncol=1,
              handletextpad=0.6, borderaxespad=0.6)
    mh, mr, mrv, mm = _margin(PRODUCT)
    neg = [l for l in LINES if l != POS]
    wmeas = max(neg, key=lambda k: MEASURED[k])
    print(f"  .. {name}: model margin {mm:.4f}x over {mr}; "
          f"measured {1.0 / MEASURED[wmeas]:.4f}x over {wmeas}; "
          f"model FP at 0.20 = "
          f"{sum(1 for l in neg if model[l] > 0.20)}, "
          f"measured FP = {sum(1 for l in neg if MEASURED[l] > 0.20)}")
    return _save(fig, name, LBL)


GRIDS = [
    ("the library default\n(0.1, 0.2, 0.3, 0.5)", (0.1, 0.2, 0.3, 0.5)),
    ("Xie's cut alone\n(0.2,)", (0.2,)),
    ("one coarser step\n(0.1, 0.2, 0.3, 0.5, 0.7)", (0.1, 0.2, 0.3, 0.5, 0.7)),
]


# THE EXHAUSTIVE SEARCH, not three chosen subsets. Until 15 November 2026 the
# left panel plotted three hand-picked subsets -- 2, 4 and 5 markers -- whose
# margins fall monotonically, while the docstring called the result the
# library's own exhaustive search. Over all 31 subsets the best-per-count
# curve RISES to a peak at three markers (1.9617x) and falls after it, so the
# three plotted points were a monotone slice of a curve that is not monotone.
# The spread at each count says plainly that WHICH markers dominates HOW MANY.
def _search_by_count():
    """Best and worst margin over every subset of each size."""
    out = {}
    for k in range(1, len(MARKERS) + 1):
        vals = []
        for sub in itertools.combinations(MARKERS, k):
            o = C.classifier_output(LEVELS, list(sub), SENSE)
            vals.append((o[POS] / max(o[ln] for ln in NEG), list(sub)))
        vals.sort(key=lambda t: -t[0])
        out[k] = (vals[0], vals[-1])
    return out


BY_COUNT = _search_by_count()


def fig_grid_and_subset(name="s26_grid_and_subset"):
    """The same panel answers 'can you meet the budget?' three different ways.

    LEFT: the exhaustive search over all 31 subsets -- the best margin at each
    marker count, with the band running down to the worst subset of that size.
    The curve PEAKS at three markers (1.9617x) and falls to 1.4751x at five,
    so adding markers past the optimum costs margin. The band is the sharper
    half: at three markers the margin runs 0.4798 to 1.9617 depending only on
    WHICH three, a spread far wider than anything the count explains. Together
    they refute the standing claim that specificity is bought with another
    biomarker, and they do it against Xie's own monotone Fig. 2C on the slide
    before.

    RIGHT: the same `design_to_budget` call under three threshold grids. The
    default grid returns FOUND = False with one false positive; Xie's cut
    alone returns False with two; adding a single coarser step at 0.7 returns
    FOUND = True with none. Nothing about the biology changed between those
    three rows. A designed answer is a statement about the search, and a
    design report that does not print its grid is not reproducible.

    AND THE LAST COLUMN IS WHY THIS IS A THERAPEUTICS SESSION. The row that
    meets a budget of one wrong cell still sits under a 95% upper bound of
    0.393 on the false-positive rate, because six clean negative lines cannot
    establish anything finer -- 3.9e8 wrong cells in a dose of 1e9. Meeting
    the budget and bounding the risk are different claims.

    MODEL: the product over five markers; posb.classifiers.design_to_budget
    and fp_rate_upper_bound.
    """
    use()
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.2, 3.30),
                                   gridspec_kw={"width_ratios": [0.85, 1.9]})
    fig.subplots_adjust(left=0.10, right=0.98, top=0.95, bottom=0.215,
                        wspace=0.35)

    xs = sorted(BY_COUNT)
    best = [BY_COUNT[k][0][0] for k in xs]
    worst = [BY_COUNT[k][1][0] for k in xs]
    # The band is the whole point: at three markers the margin runs 0.48 to
    # 1.96 depending only on WHICH three.
    axL.fill_between(xs, worst, best, color=TEAL, alpha=0.13, lw=0)
    axL.plot(xs, best, "o-", color=TEAL, lw=2.6, ms=13)
    # Label the peak and the five-marker design; labelling all five points
    # put 1.89 and 1.96 on top of each other.
    # k=5 goes BELOW: above it the label lay on the band's upper edge.
    for k, dy in ((3, 18), (5, -34)):
        axL.annotate(f"{BY_COUNT[k][0][0]:.2f}x", xy=(k, BY_COUNT[k][0][0]),
                     xytext=(0, dy), textcoords="offset points", ha="center",
                     fontsize=LBL, color=TEAL, bbox=_plate(0.2))
    axL.set_xlim(min(xs) - 0.9, max(xs) + 0.6)
    axL.set_xticks(xs)
    axL.set_xticklabels([f"{x}" for x in xs], fontsize=LBL)
    axL.set_xlabel("markers used   (band: every subset of that size)",
                   fontsize=LBL)
    # THE BAND HAD NO KEY. It carries the slide's whole claim -- the
    # spread over subsets of each size -- and the visual pass on 23
    # November could not tell it from an error band.

    axL.set_ylabel("margin", fontsize=LBL)
    axL.set_ylim(0.40, 2.38)
    axL.tick_params(axis="y", labelsize=LBL)

    axR.axis("off")
    axR.set_xlim(0, 1); axR.set_ylim(0, 1)

    rows = []
    for lab, grid in GRIDS:
        d = C.design_to_budget(LEVELS, SENSE, POS, population=1e9,
                               budget=1.0, markers=MARKERS, thresholds=grid)
        r = d.as_dict()
        # THE KEY IS fp_lines. An earlier draft read r["fp"], got None for
        # every row, and silently printed phi95 = 0.393 three times -- the
        # bound for ZERO false positives -- on two rows that have one and
        # two. The library already carries both bounds; use them rather than
        # recomputing, so the figure and the library cannot disagree.
        rows.append((lab, r["found"], r["threshold"], r["fp_lines"],
                     r["fp_rate_bound"], r["wrong_cells_bound"]))

    # ONE LINE PER ROW, three short columns, nothing wrapped. At the 20 pt
    # floor this panel holds about four words per line, so a wrapped cell
    # collides with the row under it: five columns collided, three collided,
    # two-with-wrapping collided. The grid tuple moved into the row label and
    # the closing sentence moved to the SLIDE's foot, which is where a
    # sentence belongs anyway.
    short = ["default grid", "Xie's cut only", "+ step at 0.7"]
    xcol = [0.0, 0.62]
    ytop = 0.90
    dy = 0.26
    for x, h in zip(xcol, ["grid searched", "returns"]):
        axR.text(x, ytop, h, transform=axR.transAxes, fontsize=LBL,
                 color=MUTED, va="bottom",
                 ha="right" if x == 1.0 else "left")
    axR.plot([0, 1], [ytop - 0.035] * 2, transform=axR.transAxes,
             color=RULE, lw=1.4, clip_on=False)
    for i, (lab, found, cut, fp, phi, cells) in enumerate(rows):
        yy = ytop - 0.12 - i * dy
        col = TEAL if found else RED
        axR.text(xcol[0], yy, short[i], transform=axR.transAxes,
                 fontsize=LBL, color=INK, va="top")
        axR.text(xcol[1], yy, f"{fp} FP", transform=axR.transAxes,
                 fontsize=LBL, color=col, va="top")


    for lab, found, cut, fp, phi, cells in rows:
        print(f"  .. {name}: {lab.splitlines()[0]:28} found={found} "
              f"cut={cut} fp={fp} phi95={phi:.4f} cells@phi95={cells:.4g}")
    return _save(fig, name, LBL)


# =====================================================================
# Move 6 -- the budget was written in the wrong units.
# =====================================================================

def fig_output_vs_outcome(name="s26_output_vs_outcome"):
    """Meeting the output budget is not meeting the killing budget.

    The circuit's REPORTER says the off-target line is held to 0.125 of the
    panel's output range. The circuit's KILLER says that same line still
    takes 0.360 of the achievable killing. The engineering budget was written
    against the first number and paid against the second, a factor of 2.88.

    THE CAVEAT IS ON THE FIGURE AND MUST STAY THERE. These two fractions have
    DIFFERENT NORMALIZERS -- one is an output range defined by its own two
    controls, the other a killing range defined by two different ones -- so
    2.88x is a comparison of two normalized quantities, not a ratio of one
    quantity to itself. It is INFERRED BY US and is labeled so. The session's
    claim is about which readout a budget is written in, not about a measured
    discrepancy in the paper.

    MODEL: none. Both bars are digitized counts scored through the paper's
    own printed formulas (NUMBERS 3.5).
    """
    use()
    out_v, out_src = DIGITIZED_COUNTS["out_hek_fig4a"]
    ke_v, ke_src = DIGITIZED_COUNTS["ke_hek_mixture"]
    fig, ax = plt.subplots(figsize=(10.2, 3.90))
    fig.subplots_adjust(left=0.405, right=0.97, top=0.90, bottom=0.26)
    bars = ax.barh([1, 0], [out_v, ke_v], height=0.46,
                   color=[CYAN, RED], zorder=2)
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["what the REPORTER says\n(Fig. 4A output)",
                        "what the KILLER does\n(Fig. 4B killing)"],
                       fontsize=LBL)
    for b, v in zip(bars, [out_v, ke_v]):
        ax.text(v + 0.012, b.get_y() + b.get_height() / 2, f"{v:.3f}",
                va="center", fontsize=LBL, color=INK)
    # The comparison lives in the empty band BETWEEN the two bars. Drawn
    # below the axes it collided with the x label, which is what the pinned
    # canvas turns into visible clipping rather than a silent resize.
    ax.annotate("", xy=(ke_v, 0.5), xytext=(out_v, 0.5),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=2.4))
    ax.text((out_v + ke_v) / 2, 0.57, f"{ke_v / out_v:.2f}x",
            ha="center", va="bottom", fontsize=TYPE["emphasis"], color=INK)
    ax.set_xlim(0, 0.46)
    ax.set_ylim(-0.75, 1.45)
    ax.set_yticks([1, 0])
    ax.set_xlabel("fraction of the off-target line's own range\n"
                  "(HEK293, two different normalizers)", fontsize=LBL)
    ax.tick_params(axis="x", labelsize=LBL)
    ax.text(0.0, 1.03, "INFERRED BY US", transform=ax.transAxes,
            fontsize=LBL, color=RED, va="bottom")
    print(f"  .. {name}: output {out_v:.4f} vs killing {ke_v:.4f} = "
          f"{ke_v / out_v:.4f}x")
    return _save(fig, name, LBL)


def fig_error_costs(name="s26_error_costs"):
    """The two error types and why their costs are not symmetric.

    Adam, 22 November, on this slide: "without a conceptual diagram or
    description we are introducing a key concept. It is fine but just a
    little sparse." The concept being introduced is that specificity is a
    statement about a PANEL, not a property of a device, and the slide was
    asking the room to hold that in words alone.

    Nothing is measured here. The grid is the definition, drawn, with the
    asymmetry in the costs carried by color: the action is killing, so the
    two mistakes are not interchangeable the way they are in a reporter
    assay. The annotation under the bottom row is the load-bearing part --
    six of the seven lines live there, which is the entire denominator every
    specificity number in this session is computed against.
    """
    use()
    fig, ax = plt.subplots(figsize=(10.2, 3.45))
    fig.subplots_adjust(left=0.305, right=0.985, top=0.80, bottom=0.145)
    cells = [
        (0, 1, TEAL,  "treated"),
        (1, 1, AMBER, "missed \u2014\na tumor cell\nleft alive"),
        (0, 0, RED,   "KILLED \u2014\na cell we were\nnot treating"),
        (1, 0, MUTED, "spared"),
    ]
    for cx, cy, color, label in cells:
        ax.add_patch(plt.Rectangle((cx + 0.03, cy + 0.03), 0.94, 0.94,
                                   facecolor=color, alpha=0.16, lw=2.2,
                                   edgecolor=color))
        ax.text(cx + 0.5, cy + 0.5, label, fontsize=LBL, color=color,
                ha="center", va="center", linespacing=1.25)
    ax.text(0.5, 2.06, "the circuit acts", fontsize=LBL, color=INK,
            ha="center", va="bottom")
    ax.text(1.5, 2.06, "the circuit does nothing", fontsize=LBL, color=INK,
            ha="center", va="bottom")
    ax.text(-0.04, 1.5, "the cell IS HeLa", fontsize=LBL, color=INK,
            ha="right", va="center")
    ax.text(-0.04, 0.5, "the cell is NOT HeLa", fontsize=LBL, color=INK,
            ha="right", va="center")
    ax.text(1.0, -0.10, "six of the seven lines live in this row",
            fontsize=LBL, color=RED, ha="center", va="top")
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.axis("off")
    print(f"  .. {name}: definition only, nothing measured")
    return _save(fig, name, LBL)


def fig_mirna_silencing(name="s26_mirna_silencing"):
    """What a microRNA does, mechanistically. Adam, 22 Nov: "can we find a
    reasonable graphic from the literature or online that shows the real
    biological mechanism."

    DRAWN RATHER THAN BORROWED, and the argument was made and accepted on 22
    November. Every canonical published figure is a BIOGENESIS figure -- Pol
    II, Drosha, exportin-5, Dicer, RISC loading -- and nuclear processing
    never returns in this hour. Borrowing one spends the room's attention on
    material that pays nothing back, which is the test Adam himself set on
    the old slide 4: a complete explanation with a concrete forward linkage,
    or raise it where it is encountered.

    So this draws the SILENCING step only, with the geometry the session
    actually uses: four tandem target sites in a 3' UTR, which is Xie's
    HeLa-low sensor (their Fig. 1C, "four repeats (5) of fully complementary
    target sites into the output's 3'-untranslated region"). The slide that
    needs it is three slides before `_sensor_low`, and this way the room has
    already seen the object when that figure arrives.

    THE LOAD-BEARING PART IS THE LAST ZONE: both outcomes point down. There
    is no arrow out of this picture that raises anything, and every piece of
    logic synthesis in the session follows from that.
    """
    use()
    fig, ax = plt.subplots(figsize=(10.2, 2.95))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    # -- zone A: the guide, loaded ------------------------------------------
    ax.add_patch(plt.Circle((1.05, 1.62), 0.46, facecolor=TEAL, alpha=0.18,
                            lw=2.2, edgecolor=TEAL))
    gx = np.linspace(0.72, 1.38, 100)
    ax.plot(gx, 1.62 + 0.07 * np.sin((gx - 0.72) * 22), lw=2.6, color=TEAL)
    ax.text(1.05, 2.26, "RISC", fontsize=LBL, color=TEAL, ha="center")
    ax.text(1.34, 0.90, "a 22-base guide", fontsize=LBL, color=MUTED,
            ha="center", va="top")
    # -- zone B: the message it finds ---------------------------------------
    ax.add_patch(plt.Rectangle((2.35, 1.42), 2.55, 0.42, lw=0,
                               facecolor="#dde5e3"))
    ax.text(3.62, 1.63, "coding", fontsize=LBL, color=MUTED,
            ha="center", va="center")
    ax.add_patch(plt.Rectangle((4.90, 1.42), 2.60, 0.42, lw=2.0,
                               edgecolor=MUTED, facecolor="none"))
    for k in range(4):
        ax.add_patch(plt.Rectangle((5.06 + k * 0.62, 1.47), 0.46, 0.32, lw=0,
                                   facecolor=AMBER))
    ax.text(6.20, 2.14, "four sites in the 3' UTR", fontsize=LBL,
            color=AMBER, ha="center")
    ax.annotate("", xy=(5.29, 1.90), xytext=(1.35, 1.95),
                arrowprops=dict(arrowstyle="->", lw=2.2, color=TEAL,
                                connectionstyle="arc3,rad=-0.22"))
    ax.text(3.00, 0.90, "finds matching sequence", fontsize=LBL,
            color=MUTED, va="top")
    # -- zone C: and only ever subtracts ------------------------------------
    for k, lab in enumerate(["message destroyed",
                             "translation blocked"]):
        y = 2.00 - k * 0.52
        ax.annotate("", xy=(8.70, y), xytext=(7.80, y),
                    arrowprops=dict(arrowstyle="->", lw=2.2, color=RED))
        ax.text(8.85, y, lab, fontsize=LBL, color=RED, va="center")
    ax.text(8.85, 0.90, "either way:\nLESS protein", fontsize=LBL, color=RED,
            va="top", linespacing=1.25)
    ax.set_xlim(0.05, 12.85)
    ax.set_ylim(0.3, 2.65)
    ax.axis("off")
    print(f"  .. {name}: silencing step only, four 3' UTR sites "
          f"(Xie Fig. 1C geometry); both outcomes subtract")
    return _save(fig, name, LBL)


def fig_real_matrix(name="s26_real_matrix"):
    """The real thing, right after the toy panel. Adam, 22 Nov: "After Slide
    5 -- can we show the 'real' matrix?"

    DELIBERATELY NOT COLOR-CODED, and that is the whole design. The toy panel
    is teal-and-grey HIGH/low, so the pattern jumps out and two markers can
    be found by eye in ninety seconds. This one is bare numbers. Nothing
    jumps out, which is exactly the jump from the exercise to the job.

    IT IS ALSO A TRAP AND THE SLIDE SAYS SO. These are SENSOR OUTPUTS, the
    quantity Fig. 2D plots, with the three NOT terms already applied inside
    the sensors -- so a small number does NOT mean the marker is absent. A
    student who reads this table as marker levels gets the three NOT columns
    backwards. The conversion is `_convert` and `_normalize`, twenty slides
    on, and this slide exists partly to give them a reason to care when they
    arrive.

    Values are MATRIX above: NUMBERS.md 2.2, normative, digitized from Fig.
    2D. Nothing here is computed by us.
    """
    use()
    fig, ax = plt.subplots(figsize=(10.2, 3.60))
    fig.subplots_adjust(left=0.175, right=0.99, top=0.86, bottom=0.04)
    # ORIENTATION MATCHES `fig_marker_pattern` ON PURPOSE: markers down the
    # side, cell types across the top. The toy panel put cell types in
    # columns, so transposing here would break the only comparison the slide
    # exists to make -- and the slide's own words say "seven columns, not
    # four".
    nM, nL = len(MARKERS), len(LINES)
    for i, m in enumerate(MARKERS):
        y = nM - 1 - i
        ax.text(-0.10, y + 0.5, SHORT[m], fontsize=LBL, color=INK,
                ha="right", va="center")
        for j, ln in enumerate(LINES):
            ax.text(j + 0.5, y + 0.5, f"{MATRIX[j][i]:.3f}", fontsize=LBL,
                    color=INK, ha="center", va="center")
    for j, ln in enumerate(LINES):
        if ln == POS:
            ax.add_patch(plt.Rectangle((j, -0.02), 1, nM + 0.04, lw=0,
                                       facecolor=TEAL, alpha=0.10))
        ax.text(j + 0.5, nM + 0.14, ln, fontsize=LBL, color=MUTED,
                ha="center", va="bottom", rotation=35)
    ax.set_xlim(-0.02, nL + 0.02)
    ax.set_ylim(-0.02, nM + 1.45)
    ax.axis("off")
    print(f"  .. {name}: {nM} sensors x {nL} lines, SENSOR OUTPUTS "
          f"(NUMBERS 2.2), uncolored on purpose; {POS} column shaded")
    return _save(fig, name, LBL)


def fig_level_matrix(name="s26_level_matrix"):
    """The converted matrix -- MARKER LEVELS, the table the room actually
    searches. Adam's ruling, 23 November 2026: the table has to be properly
    introduced and explained.

    THIS IS THE FIGURE THE EXERCISE NEEDS. `_exercise` asks the room to choose
    any subset of the five markers and any cut, and before this figure existed
    the converted matrix appeared on NO slide -- one row of it (HeLa's) and two
    loose cells were quoted, so six of seven rows were absent and nobody could
    start. Two independent critics reached that on 23 November.

    ORIENTATION IS DELIBERATELY IDENTICAL TO `fig_real_matrix`: markers down
    the side, cell lines across the top, HeLa's column shaded. Do NOT transpose
    it to put lines in rows. The slide's whole claim is "this is that same
    table, converted", and the comparison only reads if the geometry is held
    fixed. A student multiplies DOWN a column, which is no harder than along a
    row.

    IT IS COLOR-CODED, AND `fig_real_matrix` DELIBERATELY IS NOT. That contrast
    is the point and is not an inconsistency to repair: the sensor table is bare
    numbers because nothing should jump out of it, and this one is shaded
    because by now the conversion has been done and the table has become a
    working surface. Shading is keyed to the LEVEL only -- it reveals who
    carries what, and gives away nothing about whether adding a marker always
    helps, which is what the exercise asks.

    Row labels carry the sense and what the classifier WANTS of HeLa, because
    that is the one thing the conversion encoded and the one thing a reader
    cannot recover from the numbers: for the two HIGH markers HeLa's cell
    should be large, for the three NOT markers it should be small AND the
    rivals' large. miR-146a is the clean case -- DAOY tops that column at
    0.661, which is why that marker vetoes DAOY.

    Every value is `LEVELS`, i.e. `marker_levels_from_sensor_outputs` over the
    column-normalized `MATRIX` -- the same library call PS9 imports. Nothing
    here is measured or fitted by us; the conversion is arithmetic on
    NUMBERS.md 2.2.
    """
    use()
    # HEIGHT = THE DECK BAND THAT HOLDS IT (module docstring). Placed at
    # band=4.30 by `_level_matrix`, which needs the bottom of the slide for
    # the two rows that explain the table. Changing one without the other
    # silently breaks the type floor.
    fig, ax = plt.subplots(figsize=(10.2, 4.30))
    fig.subplots_adjust(left=0.300, right=0.99, top=0.84, bottom=0.14)
    nM, nL = len(MARKERS), len(LINES)
    # SENSE GROUPS THE ROWS, AND THE GROUP LABEL LIVES IN A ROTATED GUTTER.
    # The first draft put "want HIGH"/"want LOW" beside each marker name and
    # figure_fit returned 222 collisions: the gutter was half an inch wide and
    # the tags ran straight into the first column. Rotated group labels cost no
    # horizontal room, and grouping teaches the asymmetry the per-row tag only
    # asserted. MARKERS is already ordered HIGH, HIGH, NOT, NOT, NOT, so rows
    # fall out in that order with no reordering.
    nHI = sum(1 for m in MARKERS if SENSE[m] == "high")
    for i, m in enumerate(MARKERS):
        y = nM - 1 - i
        ax.text(-0.12, y + 0.5, SHORT[m], fontsize=LBL, color=INK,
                ha="right", va="center")
        for j, ln in enumerate(LINES):
            v = LEVELS[ln][m]
            ax.add_patch(plt.Rectangle((j + 0.04, y + 0.06), 0.92, 0.88, lw=0,
                                       facecolor=TEAL, alpha=0.04 + 0.26 * v))
            ax.text(j + 0.5, y + 0.5, f"{v:.3f}", fontsize=LBL, color=INK,
                    ha="center", va="center")
    ax.plot([-1.34, nL], [nM - nHI, nM - nHI], lw=1.1, color=MUTED,
            clip_on=False)
    ax.text(-1.50, nM - nHI / 2.0, "HIGH", fontsize=LBL, color=TEAL,
            ha="center", va="center", rotation=90)
    ax.text(-1.50, (nM - nHI) / 2.0, "NOT", fontsize=LBL, color=AMBER,
            ha="center", va="center", rotation=90)
    for j, ln in enumerate(LINES):
        if ln == POS:
            ax.add_patch(plt.Rectangle((j, -0.02), 1, nM + 0.04, lw=2.2,
                                       edgecolor=TEAL, facecolor="none"))
        ax.text(j + 0.5, nM + 0.14, ln, fontsize=LBL,
                color=INK if ln == POS else MUTED, ha="center", va="bottom",
                rotation=45)
    # NO LEGEND LINE INSIDE THE FIGURE. `_level_matrix` carries the sentence
    # above the panel, where it introduces the table instead of trailing it,
    # and a second copy under the rows cost the vertical room the cell gaps
    # need to clear the 10 px floor.
    ax.set_xlim(-0.02, nL + 0.02)
    ax.set_ylim(-0.30, nM + 1.45)
    ax.axis("off")
    print(f"  .. {name}: {nM} markers x {nL} lines, MARKER LEVELS; "
          f"{POS} {PRODUCT[POS]:.4f} vs best rival "
          f"{max(PRODUCT[l] for l in LINES if l != POS):.4f}")
    return _save(fig, name, LBL)


def fig_truth_table(name="s26_truth_table"):
    """All thirty-two rows of the contract, with the one ON row lit.

    Adam, 22 Nov: "Slide 11 -- this is another place we could place the real
    desired truth table visually."

    No per-row text: at 32 rows the type floor cannot be met and does not
    need to be, because the rows are a TEXTURE. The eye is supposed to take
    in "thirty-two of these, one of them fires" in one look. Only the column
    headers and the single lit row carry words.

    Row order is plain binary over the five markers, most significant first,
    so the ON row -- miR-21 and miR-17-30a present, the three NOT markers
    absent -- is 1 1 0 0 0.

    IT PAYS OFF AT `_thirty_two`, where the authors test all thirty-two of
    these conditions and three come back wrong. Same table, twice.
    """
    use()
    rows = [tuple((k >> (4 - b)) & 1 for b in range(5)) for k in range(32)]
    on = (1, 1, 0, 0, 0)
    fig, ax = plt.subplots(figsize=(5.90, 3.99))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.80, bottom=0.03)
    for i, r in enumerate(rows):
        y = len(rows) - 1 - i
        lit = r == on
        for j, v in enumerate(r):
            ax.add_patch(plt.Rectangle((j + 0.06, y + 0.10), 0.88, 0.80,
                                       lw=0,
                                       facecolor=(TEAL if v else "#dde5e3")))
        if lit:
            ax.add_patch(plt.Rectangle((-0.06, y - 0.06), 5.12, 1.12,
                                       lw=3.0, edgecolor=RED,
                                       facecolor="none", zorder=5))
            ax.annotate("", xy=(5.18, y + 0.5), xytext=(5.81, y + 0.5),
                        arrowprops=dict(arrowstyle="->", lw=2.4, color=RED))
            ax.text(5.96, y + 0.5, "the only row\nthat fires", fontsize=LBL,
                    color=RED, va="center", linespacing=1.25)
    for j, m in enumerate(MARKERS):
        ax.text(j + 0.5, 32.5, SHORT[m], fontsize=LBL, color=MUTED,
                ha="center", va="bottom", rotation=90)
    ax.set_xlim(-0.22, 10.6)
    ax.set_ylim(0, 42.5)
    ax.axis("off")
    print(f"  .. {name}: {len(rows)} rows, ON row = {on} "
          f"(miR-21 and miR-17-30a present, three NOT markers absent)")
    return _save(fig, name, LBL)


FIGURES = [fig_mirna_silencing, fig_marker_pattern, fig_real_matrix, fig_level_matrix,
           fig_truth_table,
           fig_error_costs,
           fig_cold_start_1, fig_cold_start_2, fig_cold_start_3,
           fig_cold_start_4,
           fig_threshold_staircase, fig_marker_margins,
           fig_model_vs_measured,
           fig_grid_and_subset, fig_output_vs_outcome]


if __name__ == "__main__":
    for f in FIGURES:
        f(); print("drew", f.__name__)
