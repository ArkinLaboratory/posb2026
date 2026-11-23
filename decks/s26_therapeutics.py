"""Session 26 — Therapeutic circuits. Xie 2011's HeLa classifier.

THE SESSION IS A DESIGN PROBLEM THE ROOM IS INSIDE, not a result handed to
them. Adam, 15 November 2026, rejecting an opening that stated the hour's
conclusion as an abstract. `DESIGN.md` §0 carries the five steps this deck
follows:

  1. What distinguishes the cell we want to act on from the ones we do not.
     One specific cancer against the others -- NOT sick against healthy, because
     six of these seven lines are cancer and five of the six negatives are.
  2. A sensor for each feature, and a way to combine them into one decision.
     The goal as a student would write it: no errors.
  3. Better and worse ways to combine them, and better and worse feature sets,
     including smaller ones.
  4. The markers and sensors compose predictably, but only within limits, and
     the limits are structural.
  5. Then it is deployed into a population, where the error rate is a count of
     cells and the budget is paid in a currency it was not written in.

Step 2's "no errors" is the premise the hour destroys, in two stages that are
kept apart: the error is not zero, and -- harder -- six negative lines cannot
MEASURE it below about 0.39 whatever the circuit does.

NOTHING IS OPTIMIZED HERE and "optimal" is not used before it is defined. Xie
chose markers from prior biology. Step 3 gives a criterion (the margin over the
best negative line; the false-positive count at a cut), then an exhaustive
search over all 31 subsets, and then -- Adam's ruling, 23 November 2026 -- the
RETIREMENT of that search's own answer as the segment's payoff.

The search does say the published five are not optimal on their own panel:
miR-21 + miR-17-30a + miR-141 give 1.962x against 1.475x for all five. The deck
no longer teaches that as a design result, because the criterion is a MINIMUM
over rivals and so is decided by one line at a time, while a NOT marker's value
is spread over every other line it rejects. Computed on the printed matrix: the
two markers the search drops move the HeLa/T47D ratio by 0.854 and 0.880 -- both
scored as costs -- while miR-146a is separating DAOY by a factor of two on the
same panel. The lesson is the one Fig. 2C already gives from the other side in
NUMBERS.md 3.2: the quantity you optimize is the quantity that behaves, and
everything else is free to move. This also honors NUMBERS.md 8.3, which refuses
any claim that a marker is redundant or should be dropped.

WHERE THE NUMBERS COME FROM. `sessions/s26-therapeutics/NUMBERS.md` §2.2 is
normative: the three-decimal Fig. 2D sensor outputs are the only version of the
matrix a student can see and reproduce. Everything computed on a slide here is
computed by `posb.classifiers`, the same functions PS9 imports. The figures are
built by `figures/s26_therapeutics.py`.

THE CONVENTION IS MARKER LEVELS, settled by Adam 9 November: start from what we
would measure in the cell to drive design and operation. Fig. 2D plots SENSOR
outputs with the three NOT terms already applied inside the sensors, so the
matrix is converted at the data boundary before anything reasons about it.

WHAT THIS DECK OWES PS9, and it is why `PILOT-SPEC.md` §4 is the build
checklist rather than §8's table alone. 2.75 of Q10's 5 hand-graded marks rest
on items that had no slide in the first plan: sensitivity and specificity as
counts of LINES, the resolution floor 1/6, the one-line phi_95 derivation, and
the margin printed as a ratio. PS9 is already released.

GAM 2018 IS ONE PAPER'S WORTH OF ANNOTATION, NOT A SECOND PAPER. The deck scope
review found session length tracks the number of ASSIGNED papers, because each
costs a setup plus its figures worked through on slides. This session teaches
ONE -- Xie. Gam enters as a caption, one annotated line on the min()-against-
product slide, and one line in the closing ledger. The moment it gets a setup
slide and figures of its own this becomes a two-paper session and inherits
session 24's growth.

Build:  python tools/build_decks.py s26_therapeutics
"""
from decks.theme import (Deck, M, W, TEAL, CYAN, AMBER, MINT, INK, MUTED,
                         WHITE, SILVER, RED, GREEN)

FIG = "figures/build/"
FILENAME = "s26-therapeutics"

XIE = "Xie et al., Science 333:1307–1311 (2011)"


def build():
    d = Deck("Session 26 — Therapeutic circuits", session=26)
    d.show_badges = False
    d.aside_standard = True
    _opening(d)
    _problem(d)
    # step 1 -- the signal, where the markers come from, and the job
    _mirna(d)
    _compendium(d)
    _screen(d)
    _toy_panel(d)
    _real_matrix(d)
    _define(d)
    _panel(d)
    _false_positive(d)
    # step 2 -- the spec, the gates, and the parts that realize them
    _goal(d)
    _expression(d)
    _contract(d)
    _gates(d)
    _sensor_low(d)
    _sensor_high(d)
    _ffl(d)
    _integrate(d)
    _cold_start(d)
    _hazard_size(d)
    _thirty_two(d)
    _board(d)
    _product(d)
    _fig2d(d)
    _to_levels(d)
    _level_matrix(d)
    _hela_row(d)
    _no_single_marker(d)
    # step 2 continued -- the cut
    _cut_definition(d)
    # step 3 -- better and worse rules and feature sets
    _question(d)
    _fig2c(d)
    _search(d)
    _search_verdict(d)
    # step 4 -- composition is predictable, within limits
    _fig3a(d)
    _measured(d)
    # step 5 -- it kills the cells it was built to kill
    _killing_alone(d)
    _mixture_design(d)
    _killing(d)
    # The cross-readout check (Fig. 4A) is CUT here, second on DESIGN.md §8's
    # cut order, to pay for the translation block below. Its lesson -- that a
    # normalization choice inside one panel moves the answer by a factor of
    # two -- is now a line in the output-against-outcome note.
    _output_vs_outcome(d)
    # step 6 -- OUT OF THE DISH. Dish -> vector -> architecture -> mouse ->
    # clinic. ORDER RULED BY ADAM, 23 NOVEMBER 2026: "show a novel and
    # creative design that moves into translation and then to discuss
    # limitations." Translation now comes BEFORE the limitations block, not
    # after it. The previous order ran design -> our critique -> their results
    # -> our critique -> translation, which put two verdicts ahead of the
    # smallest segment in the deck and made the hour read as a case against
    # the paper. Do not move the limitations block back ahead of this one.
    _delivery(d)
    _architecture_fix(d)
    _mouse_design(d)
    _mouse_survival(d)
    _clinic(d)
    # step 7 -- and here is what we still cannot say. LAST, and deliberately.
    # `_rates` travels with this block rather than sitting back in the panel
    # segment: it defines sensitivity and specificity AS COUNTS OF LINES,
    # which is the whole setup for `_floor`'s 1/N resolution floor. Separated
    # by twenty slides the definition was doing no work where it stood and
    # arrived unavailable where it was needed.
    _rates(d)
    _floor(d)
    _ledger(d)
    _close(d)
    _principles(d)
    _reading(d)
    return d


# ---------------------------------------------------------------- opening ---
def _opening(d):
    s = d.dark()
    d.text(s, "Session 26  ·  Part II", M, 2.25, 8.6, 0.4, size=16,
           bold=True, color=CYAN)
    d.text(s, "Building a circuit that kills one kind of cell",
           M, 2.72, 8.3, 1.6, size=38, font="head", bold=True, color=WHITE)
    d.text(s, "Five microRNA sensors, one AND, and a cell-fate output \u2014 "
              "a circuit that reads which cell it is in, and acts.",
           M, 4.42, 8.6, 1.70, size=18, color=MINT, spacing=1.2)
    d.notes(s,
           "Today is a therapy, and the object is a classifier: a circuit that "
           "decides which cell it is in and acts only there.\n "
           "The title is where we end up, not where we start. We start with "
           "the design problem and build the thing; the budget breaks in the "
           "last third.\n "
           "Xie 2011 is the paper, and one other comes in near the end: Gam "
           "2018, which measured how microRNA target sites combine when they "
           "share an untranslated region. It is optional reading.")


def _problem(d):
    s = d.light()
    d.header(s, "open", "the problem we are solving today")
    d.title(s, "Five things to settle, in order")
    d.rows(s, [
        ("1", "What distinguishes the cell we want to act on from the ones we "
              "do not?"),
        ("2", "We need a sensor for each of those features, and a rule that "
              "combines them into one decision. We want no errors."),
        ("3", "There are better and worse rules, and better and worse sets of "
              "features. Which ones, and how would we know?"),
        ("4", "Our markers and sensors are ASSUMED to compose "
               "multiplicatively. Do they, and what happens to the "
               "answer when they do not?"),
        ("5", "Then it leaves the dish \u2014 into an animal, and toward a "
              "patient. What can a panel of seven lines still not tell us?"),
    ], top=2.05, label_w=0.7)
    d.notes(s,
           "This is the hour. I read the five out and say that one and two are "
           "the design as any of us would write it, three and four are what "
           "the data say about it, and five is what happens when it "
           "leaves the dish.\n "
           "Step 2 says we want no errors. We will not get it, and the "
           "interesting part is not that we fail — it is that with this panel "
           "we cannot even measure how badly.")


def _mirna(d):
    """What a microRNA does, with the mechanism drawn rather than asserted.

    Adam, 22 Nov, asked for a real mechanistic graphic. The argument for
    DRAWING it instead of borrowing one is in `fig_mirna_silencing`: every
    canonical published figure is a biogenesis figure, and nuclear
    processing never returns in this hour.

    The figure carries Xie's four-site 3' UTR geometry, so when
    `_sensor_low` shows their Fig. 1C the room has already met the object.
    """
    s = d.light()
    d.header(s, "open", "the signal")
    d.title(s, "What a microRNA does, and what it cannot do")
    d.image_centered(s, FIG + "s26_mirna_silencing.png", top=1.70, band=2.95)
    d.rows(s, [
        ("what it is", "A short RNA the cell makes itself, about 22 bases. "
                       "Hundreds of them, and which are abundant depends on "
                       "the cell type."),
        ("what it cannot do", "Subtract only. No sensor here uses one to "
                              "turn a gene ON, and every circuit today is "
                              "built around that."),
    ], top=4.95, label_w=2.9, bottom=6.45)
    d.foot(s, "So it is two things at once: a readable signal that says "
              "which cell you are in, and a repressor you can aim.")
    d.notes(s,
           "Before any circuit, the part. Two facts and the second one "
           "drives the whole hour.\n "
           "A microRNA is a short RNA, about twenty-two bases, that the cell "
           "makes itself. It gets loaded into a protein complex, and the "
           "complex uses it to find matching sequence in a messenger RNA. "
           "The four amber boxes are where this session puts them, in the "
           "untranslated tail of the message, and four in a row. You will see that exact picture again in their Fig. "
           "1C.\n "
           "What happens next: the message gets "
           "destroyed, or it stops being translated. Either way there is "
           "less protein. Both arrows point down.\n "
           "So there is no arrow out of this picture that raises anything. A "
           "microRNA can only subtract. Everything we do for the next hour "
           "is a consequence of that, and when we get to synthesis it is the "
           "reason half the circuit is expensive.\n "
           "And the first fact is what makes it a SIGNAL: which ones are "
           "abundant depends on what kind of cell you are in. So the same "
           "molecule is both the thing you read and the thing you aim.")

def _compendium(d):
    """Where the markers came from. Adam, 22 Nov: the compendium has to
    precede the markers, and the abundance/activity gap belongs with it."""
    s = d.light()
    d.header(s, "open", "where the markers come from")
    d.title(s, "Somebody has already measured which ones differ")
    d.rows(s, [
        ("the compendium", "Expression atlases report microRNA levels "
                           "across many cell types. Xie picked from the top "
                           "12 candidates found by analyzing MicroRNA Atlas "
                           "data."),
        ("what that buys", "A pattern for each cell type — which markers "
                           "are high and which are low. That table is the "
                           "raw material for a classifier."),
        ("what it does not", "Whether a sensor for that marker will work. "
                             "Of 620 sensors built against human "
                             "microRNAs, 396 showed low or no activity \u2014 "
                             "and activity correlated only weakly with "
                             "abundance."),
    ], top=2.15, label_w=2.8)
    d.foot(s, "Abundance is what the atlas measures. Activity is what your "
              "circuit reads. Gam, Babb & Weiss, Nat. Commun. 9:2430 (2018).")
    d.notes(s,
           "Say the count once and keep it straight all hour, because it "
           "trips people. SIX microRNAs. FIVE markers and five sensor "
           "modules — miR-17 and miR-30a are read together by one "
           "composite module, so they count as one. Everything we search "
           "later is over the five.\n "
           "Nobody discovered these six markers by staring at HeLa. They "
           "came out of a compendium.\n "
           "The atlas gives a level for many microRNAs across many cell "
           "types, so you can look down a column and read off a pattern. "
           "Xie shortlisted twelve candidates that way and built from "
           "those.\n "
           "The third row is the catch and it comes back twice today. The "
           "atlas measures how MUCH of a microRNA is there. Your circuit "
           "responds to how much it DOES, and Gam's library of 620 sensors "
           "found those two correlate badly. Most microRNAs, measured as "
           "sensors, do almost nothing.\n "
           "So the compendium narrows the field and then you have to "
           "measure the sensors. That is the step Fig. 2D is.")


def _toy_panel(d):
    """The classification problem made concrete before any biology.

    The A-E panel is the prior years' own device (2023 L16 / 2024 L15 /
    2025 L13), lifted and drawn. Verified by exhaustion in the figure: no
    single marker separates the target, and A AND B does.
    """
    s = d.light()
    d.header(s, "open", "the job, in miniature")
    d.title(s, "Find the pattern, not the marker")
    d.image_centered(s, FIG + "s26_marker_pattern.png", top=1.72, band=3.90)
    d.foot(s, "Two minutes. What is the smallest set of markers that picks "
              "out the target column and no other — and is one enough?")
    d.notes(s,
           "Five markers, four cell types, and the target is boxed. I ask "
           "for the smallest set that identifies it.\n "
           "One is never enough here, and that is the point: A is high in "
           "two columns, B in three, and each of C, D and E is low in at "
           "least two. No single row separates the box from everything "
           "else.\n "
           "Two is enough. A AND B is high only in the target column.\n "
           "Somebody usually offers A AND NOT C, and they are also right — "
           "C is high in healthy-1, so NOT C rejects it. Take that answer and "
           "keep it, because it is the shape of the real rule: the published "
           "circuit has two markers that must be present and three that must "
           "be ABSENT, and the next few slides are about where those three "
           "come from.\n "
           "I take "
           "that answer and name it as a Boolean expression, because that is "
           "what the rest of the hour builds.\n "
           "Then the honest part. This panel is made up and it is kind: "
           "every entry is HIGH or low with nothing in between, and there "
           "are four cell types. The real one has seven columns, numbers "
           "instead of words, and needs five markers and three NOTs.")


def _screen(d):
    """Their actual HeLa-high screen. Adam, 22 Nov: "is there anywhere a
    visual depiction of the full compendium ... we could use to demonstrate?"

    There is, and it is better than a heatmap: SOM fig. S3, twelve histograms
    of cloning frequency across the atlas's libraries with HeLa's own level
    marked by a red arrow. A heatmap shows the data; this shows the DECISION.

    Read it honestly. This is the HeLa-HIGH screen only -- the caption says
    "top 12 HeLa microRNAs, ranked in descending order according to their
    cloning frequency". The HeLa-low markers were found separately against
    the misclassified lines (their Fig. 2B).

    THE BEAT THAT MAKES THE SLIDE: miR-93 is arguably the cleanest separator
    on the page -- a tight distribution with HeLa at the extreme right -- and
    it is NOT in the final circuit. The paper does not say why on this
    figure, so the slide poses it and does not answer it. The previous slide
    has already given the room the only honest lead: abundance is not
    activity, and the sensor has to be built and measured.
    """
    s = d.light()
    d.header(s, "open", "the table they searched")
    d.title(s, "Twelve candidates from somebody else's atlas")
    d.paper_figure(s, "xie2011_figS3", 2.67, 1.64, 8.00, 4.56,
                   f"{XIE}, SOM fig. S3", "")
    d.foot(s, "One microRNA per panel, across the atlas. Red arrow is "
              "HeLa. Three of these became the circuit \u2014 and miR-93, "
              "which separates as well as any, did not.")
    d.notes(s,
           "First thing to say, and it matters because the slide before this "
           "one just made the point: nothing was built here. No transfection, "
           "no measurement. These are cloning frequencies — the share of "
           "sequencing reads a microRNA took in somebody else's published "
           "small-RNA libraries — and Xie re-plotted them. It is a "
           "table they searched, not a screen they ran, and it is in the "
           "supplement rather than the paper.\n "
           "Each little panel is ONE microRNA. The horizontal axis is how "
           "abundant it is, and the histogram is over all the libraries in "
           "the atlas \u2014 so the panel shows the whole population of cell "
           "types. The red arrow is HeLa.\n "
           "Now read them. A marker is useful when the arrow is far from the "
           "bulk. miR-21: the mass is piled near zero and HeLa is out at "
           "twelve. miR-17 and miR-30a, same shape. Those three became the "
           "HeLa-high half of the circuit.\n "
           "And the ones that did not. let-7a1, miR-27a, miR-15a, miR-24-1 "
           "\u2014 the arrow sits inside the bulk. HeLa is unremarkable for "
           "those, so they separate nothing. That is the screen doing its "
           "job. Twelve candidates yielded about three.\n "
           "Then the one I want them to notice. miR-93, bottom row. Tight "
           "distribution, everything near zero, HeLa at the far right edge "
           "\u2014 on this figure it looks like the best marker on the page. "
           "It is not in the circuit. I ask why and I do not answer it: the "
           "figure cannot tell us, and the only lead we have is the slide "
           "before. This is abundance. The circuit reads activity. Somebody "
           "has to build the sensor and measure it, and that is Fig. 2D, "
           "which we get to shortly.\n "
           "One caution so nobody over-reads it: this is the HeLa-HIGH "
           "search. The three NOT markers were found a different way, "
           "against the healthy cell types in the ATLAS that were still "
           "being misclassified — not against our seven-line panel.")


def _real_matrix(d):
    """The same job, on the real seven columns. Adam, 22 Nov: "After Slide 5
    -- can we show the 'real' matrix?"

    The figure is deliberately UNCOLORED where the toy panel is colored, so
    the contrast carries the lesson: nothing pops out, and the two-minute
    exercise does not work here.

    AND IT IS A TRAP, said on the slide. These are sensor OUTPUTS with the
    three NOT terms already applied inside the sensors, so a small number
    does not mean the marker is absent. Rather than teach the conversion
    here -- it needs `_convert` and `_normalize`, and those live with the
    quantitative block twenty slides on -- the slide names the trap and
    hands the room a reason to care when the conversion arrives.
    """
    s = d.light()
    d.header(s, "open", "the same job, for real")
    d.title(s, "And this is what it actually looks like")
    d.image_centered(s, FIG + "s26_real_matrix.png", top=1.62, band=3.60)
    d.rows(s, [
        ("what changed", "Seven columns, not four. Numbers, not HIGH "
                         "and low."),
        ("and a trap", "SENSOR outputs. On the bottom three rows the "
                       "inversion is already inside the sensor: LOW means "
                       "the marker is PRESENT."),
    ], top=5.26, label_w=2.6, bottom=6.42)
    d.foot(s, "We come back and convert this properly. For now: same job, "
              "harder table.")
    d.notes(s,
           "Same exercise, real data. I put it up right after the toy so "
           "they feel the difference while the toy is still warm.\n "
           "Seven columns instead of four. Numbers instead of HIGH and low. "
           "And I have deliberately not colored it, because on the last "
           "slide the color did the work for you. I ask them to find the "
           "pattern now. Nobody can, and that is the honest state of the "
           "problem.\n "
           "Then the warning, and it matters later. These are sensor "
           "outputs, which is what Fig. 2D plots. For the three NOT markers "
           "the inversion has already happened inside the sensor, so a small "
           "number here does not mean the marker is missing \u2014 it can "
           "mean the opposite. Anyone who reads this table as marker levels "
           "gets three of the five columns backwards.\n "
           "I am not fixing that now. We come back to it with Fig. 2D and we "
           "convert it carefully, and when we do, this slide is why it "
           "matters.")


def _define(d):
    s = d.light()
    d.header(s, "open", "the object")
    d.title(s, "What a cell classifier is")
    d.paper_figure(s, "xie2011_fig1a", 9.10, 1.70, 2.45, 3.95,
                   f"{XIE}, Fig. 1A",
                   "One circuit, two cell types.",
                   show_caption=True)
    d.rows(s, [
        ("features", "Quantities measured inside the cell. Here: six "
                     "microRNAs, read by five sensor modules."),
        ("a rule", "Combines the features into ONE number. Here: a product of "
                   "five terms."),
        ("a cut", "One threshold on that number. Above it the cell is called "
                  "positive."),
        ("an action", "What happens when the cut is cleared. Here: a protein "
                      "that kills the cell."),
    ], top=2.05, label_w=1.8, right=7.95, bottom=5.95)
    d.foot(s, "All four are design choices, and each has a cost we can "
              "compute.")
    d.notes(s,
           "None of this room has built one of these, so I say what the object "
           "is before any data.\n "
           "Four parts: features, a rule, a cut, an action. The whole hour is "
           "choosing each one and then paying for the choice.\n "
           "The action matters for the last third. A classifier that lights up "
           "a reporter and a classifier that kills are the same arithmetic up "
           "to the cut, and completely different afterwards.")


def _retrieval(d):
    s = d.light()
    d.header(s, "open", "three things we already built")
    d.title(s, "Where we have done this before")
    d.rows(s, [
        ("session 23", "A requirement of 10⁻⁸ against a dose of 10⁸ cells "
                       "is a budget of ONE escaper. They achieved a quarter "
                       "of one — and held it for under two days."),
        ("session 13", "A continuous output with a threshold on it is a "
                       "digital decision. The threshold is where the noise "
                       "gets to matter."),
        ("session 17", "A sensor has a leak, a ceiling and a slope. It never "
                       "reports zero and never reports infinity."),
    ], top=2.05, label_w=2.3)
    d.foot(s, "Today is session 23's arithmetic with the sign flipped: "
              "there, the survivors you cannot kill; here, the bystanders "
              "you must not.")
    d.notes(s,
           "I re-show session 23's numbers rather than ask them to remember "
           "them. The NIH figure is a killing efficiency of 10⁻⁸ and the "
           "dose is 10⁸ colony-forming units, so the requirement in cells is "
           "exactly one escaper. That is where today's budget of one comes "
           "from.\n "
           "They beat it — below 10⁻⁸·⁶, a quarter of a survivor per dose. "
           "Then it grows: the standing escape fraction crosses back over "
           "10⁻⁸ in between 0.02 and 18 generations, which is at most about "
           "two days. Containment was a duration.\n "
           "Today has the same shape and the opposite sign. There it was a "
           "device that must not act and sometimes does. Here it is a device "
           "that must act, and must not act on the wrong cell.\n "
           "Sessions 13 and 17 are the two pieces of the sensor and the cut. "
           "The leak and the ceiling come back when we convert the data.")


# ------------------------------------------------- step 1 · what separates ---
def _panel(d):
    """The seven lines, WITH the compendium as antecedent.

    Adam, 22 November: "\"Six of THESE seven\" -- We haven't really introduced
    THESE at all so there is no antecedent. WE have to be tutorial and plain
    with the students. If we had introduced that there was a prexisting
    expression compendium for many cell lines including cancer cell lines and
    these include miRNAs we could then say- for this project they chose six
    lines to classify among. WE could introduce the issue with this (they are
    a small subset of ALL subtypes, the expression is from ONE condition,
    etc.)"

    `_compendium` now runs before this slide and supplies the antecedent, so
    the title names the CHOICE rather than pointing at an undefined set. The
    limitations row is on the slide and not in the notes, per deck-bar C5.
    """
    s = d.light()
    d.header(s, "segment 1", "the panel they chose")
    d.title(s, "They tested in seven lines, six of them cancer")
    d.rows(s, [
        ("HeLa", "cervical carcinoma \u2014 the ONE line the circuit may "
                 "act on."),
        ("MCF-7, SKBR3, T47D", "breast cancer."),
        ("DAOY, SH-SY5Y", "medulloblastoma, a brain tumor; "
                          "neuroblastoma, peripheral."),
        ("HEK293", "embryonic kidney \u2014 the only non-tumor line."),
        ("how the six NEGATIVES were picked", "Their stated reason, for MOST "
                                    "of them: easy to handle, AND predicted "
                                    "by the model to make under 1% of HeLa's "
                                    "output — partly chosen for being "
                                    "safe."),
        ("what a LINE is", "One tumor grown in a dish forever \u2014 every "
                           "cell near-identical. A line is not a sample of "
                           "cells."),
        ("what the panel is NOT", "Seven lines in a dish, one condition. "
                                  "Not the tissues a drug meets, and not the "
                                  "subtypes within these cancers."),
    ], top=2.05, label_w=3.3)
    d.foot(s, "Xie's own list. Choosing the panel is a design decision, and "
              "every number today is computed against it.")
    d.notes(s,
           "This is a different set from the atlas, and keep them apart. The "
           "atlas is the expression compendium the model ran over, and it is "
           "where the markers were chosen. This is a transfection panel: "
           "seven lines they actually put the circuit into. Every measured "
           "number today comes from these seven.\n "
           "And read their reason for choosing them, because it is a "
           "sentence with a sting in it. Most of the six are cancer lines "
           "that, in their words, can be handled with ease and are predicted "
           "by the model to produce less than one percent of HeLa output. "
           "Handled with ease is fair enough. The second half means the "
           "negative controls were selected partly BECAUSE the model already "
           "said they were safe. So a clean result on this panel is less "
           "surprising than it looks, and that matters twice later — "
           "once when we search marker subsets on it, and once when we ask "
           "what six clean lines can establish.\n "
           "Six of the seven are cancer. Five of the six they have to reject "
           "are tumors. So the problem is not telling sick from healthy \u2014 "
           "it is telling ONE cancer from five other cancers and one normal "
           "line. That is the realistic version, because a therapy is aimed "
           "at a specific tumor type and the cells it must not touch include "
           "other tumors.\n "
           "Then the limitation, and I say it here rather than at the end. "
           "These are lines in a dish, in one growth condition. A real "
           "patient has hundreds of cell types and every one of these cancers "
           "has subtypes. Seven columns is what they could measure, not what "
           "the therapy would face.\n "
           "That is also the whole setup for the next slide: specificity is a "
           "number about THIS panel.")

def _false_positive(d):
    """The error grid, drawn. Added 22 November 2026.

    Adam, 22 November: "Again without a conceptual diagram or description we
    are introducing a key concept. It is fine but just a little sparse." The
    key concept is that specificity is a statement about a panel, and the
    slide was carrying it in prose alone.

    `fig_error_costs` is a definition, not data. The asymmetry is the point:
    the action is killing, so the two mistakes do not trade off the way they
    do in a reporter assay.
    """
    s = d.light()
    d.header(s, "segment 1", "what each mistake costs")
    d.title(s, "The two mistakes are not interchangeable")
    d.image_centered(s, FIG + "s26_error_costs.png", top=1.70, band=3.45)
    d.rows(s, [
        ("a false positive", "A non-HeLa line that clears the cut."),
        ("a false negative", "A HeLa line that does not."),
        ("the denominator", "Both are measured ACROSS a panel, never on the "
                            "device alone."),
    ], top=5.14, label_w=3.0, bottom=6.50)
    d.foot(s, "Add an eighth line and every number we compute today moves.")
    d.notes(s,
           "This grid is the frame for the whole hour.\n "
           "Two ways to be wrong, and because the action is killing they are "
           "not symmetric. A missed HeLa cell is a cell we did not treat. A "
           "false positive is a cell we destroyed.\n "
           "The bottom row is what costs us the last third of the hour. Every specificity number today is a count out of "
           "SIX lines, because that is the whole bottom row. Specificity is "
           "not something the circuit has; it is something the circuit has "
           "with respect to a set of other cell types.\n "
           "Change the panel and the number changes. That is not a criticism "
           "of the paper \u2014 it is what the measurement can mean.")

def _board(d):
    s = d.light()
    d.header(s, "segment 1", "at the board  \u00b7  what is ours to choose")
    d.title(s, "What can we actually choose here?")
    d.rows(s, [
        ("the question", "Of everything that goes into this classifier, what "
                         "is OURS to pick — and for each one, what would we "
                         "have to do to change it?"),
    ], top=2.20, label_w=2.4)
    d.foot(s, "We keep this list and check it at the end of the hour.")
    d.notes(s,
           "I take answers and write them up. The list I am steering toward: "
           "which markers, how many markers, the cut, what the output does, "
           "and the delivered dose.\n "
           "What is NOT ours: the marker levels in each cell type, the panel "
           "of lines anyone has measured, and how the sensors interact once "
           "they are in the same cell.\n "
           "I keep the list. At the close we come back and mark which ones we "
           "spent today and what each bought.")


# -------------------------------------------- step 2 · sensors and the rule ---
def _goal(d):
    """The goal, written plainly, with no number smuggled in.

    Adam, 22 November: "We basically open with a negative AND an opaque
    number. We below what and where does forty percent come from? How will
    they understand AT ALL what this is about."

    He is right. The 39.3% was the Clopper-Pearson upper bound for zero false
    positives in six lines, and it is DERIVED on `_floor` from the panel size
    an hour later. Quoting it here asserts the session's punchline before the
    room can test it. The number is gone; the shape of the problem stays.
    """
    s = d.light()
    d.header(s, "segment 2", "the design goal, as written")
    d.title(s, "Write the goal down before we build anything")
    d.rows(s, [
        ("the goal", "Act on every HeLa cell. Act on no other cell. No "
                     "errors."),
        ("first question", "Can a circuit built out of microRNA sensors "
                           "reach it? We build the circuit and find out."),
        ("second question", "If it misses, by how much? That one turns out to "
                            "be harder, and the obstacle is the panel rather "
                            "than the circuit."),
    ], top=2.20, label_w=2.9)
    d.foot(s, "Two different QUESTIONS — is the error zero, and how precisely can we say — and we keep them apart all hour.")
    d.notes(s,
           "I write the goal the way anyone would write it, because that is "
           "the goal we would all write.\n "
           "Then two questions, and they stay separate for the rest of the "
           "hour. One: is the error zero? Two: how precisely can we even say?\n "
           "I deliberately do not put a number on the second one yet. We "
           "derive it from the size of the panel later, and if I quote it now "
           "it is just a number they have to take from me.\n "
           "The second question is the real lesson and it is not about this "
           "circuit.")

def _contract(d):
    """Session 16's framing, collected on. Added 22 November 2026.

    s16 ("Combinational and sequential logic") taught a truth table as a
    contract that says what the output must be ONCE EVERYTHING HAS SETTLED,
    and its foot told the room to say that phrase out loud because the hour
    collects on it later. It collects again here, twice: Xie's settled table
    has three wrong rows, and nobody looked at the transient at all.
    """
    s = d.light()
    d.header(s, "segment 2", "what the expression promises")
    d.title(s, "A truth table is a contract, and it says nothing about time")
    d.image(s, FIG + "s26_truth_table.png", 0.48, 2.28, 5.90, 3.99)
    d.rows(s, [
        ("what it fixes", "For every combination of the five markers, what "
                          "the output must be. Thirty-two rows, one ON."),
        ("when it applies", "Once everything has settled \u2014 the whole "
                            "promise, and you made it in session 16."),
        ("what it leaves out", "Everything before that. What happens on the "
                               "way is not in the table."),
    ], top=2.28, label_w=2.3, left=6.62, bottom=6.40)
    d.foot(s, "Session 16 built a two-marker version of this and found it "
              "killed the wrong cell while it was still settling.")
    d.notes(s,
           "They wrote this contract in session 16 and I hold them to it.\n "
           "There it is, all of it. Five binary inputs is thirty-two rows, "
           "and exactly one of them says act. I do not read the rows out; "
           "the point is the shape. Thirty-two ways for the world to be, one "
           "of them ours.\n "
           "Keep that picture, because near the end of the build they test "
           "all thirty-two of these conditions and three of them come back "
           "wrong.\n "
           "And it is a statement about the settled state only. Session 16's "
           "phrase was 'once everything has settled' \u2014 I use their "
           "words because they did the work.\n "
           "Two things can go wrong and they are different. The settled "
           "state can be wrong, which is a broken contract. Or the settled "
           "state can be right and the way there wrong, which is a hazard. "
           "This circuit has both, and neither is in the paper's headline.")

def _gates(d):
    """Boolean -> gates, in a medium that can only subtract.

    Adam, 22 November: "how to turn our logic into the gate solution and how
    to turn gates into miRNA implementations and why one implementation leads
    to a hazard and another does not. That seems like the biggest point of
    the lesson."

    Session 16 defines logic synthesis narrowly -- choosing between circuits
    that compute the same table, then gate assignment -- and `docs/
    coverage-2025.md` records Karnaugh maps and minimization as a DELIBERATE
    cut ("this is EE 101, not synthetic biology"), with s16 telling the room
    so directly. So this slide synthesizes without minimizing.
    """
    s = d.light()
    d.header(s, "segment 2", "from the expression to parts")
    d.title(s, "Only subtraction is free, so three of five literals are")
    d.rows(s, [
        ("a NOT literal", "NOT miR-141 means: if the marker is here, no "
                          "output. A microRNA already does exactly that. "
                          "Free."),
        ("a plain literal", "miR-21 means: if the marker is here, output. "
                            "No microRNA does that. It has to be built from "
                            "two NOTs."),
        ("so the parts split", "Three markers get the cheap implementation "
                               "and two get the expensive one — and the "
                               "split was forced by the medium, not chosen."),
    ], top=2.15, label_w=2.9)
    d.foot(s, "Assignment is the step session 16 said you could not do from "
              "the logic alone. Here the biology does most of it for you.")
    d.notes(s,
           "This is the synthesis step and I want it done explicitly rather "
           "than implied by the sensor slides that follow.\n "
           "Look at the expression one literal at a time and ask what part "
           "implements it. The three negated literals are free, because a "
           "microRNA knocking a message down IS a NOT.\n "
           "The two plain literals are not available. There is no part that "
           "reads 'marker present' and turns something on. So you build it "
           "out of what you have: NOT of NOT.\n "
           "Session 16 called the last box gate assignment and said you "
           "could not do it from the truth table, because it depends on "
           "measured properties of real parts. Here the medium decides it "
           "almost by itself — and the sensor slides that follow are what "
           "the two implementations look like.\n "
           "I am not minimizing anything. We cut Karnaugh maps from this "
           "course on purpose; this is the other half of synthesis, which is "
           "choosing an implementation.")


def _sensor_low(d):
    """The simpler sensor, drawn by the authors rather than described by us."""
    s = d.light()
    d.header(s, "segment 2", "sensing a marker that should be ABSENT")
    d.title(s, "A NOT is target sites in the output's own transcript")
    d.paper_figure(s, "xie2011_fig1c", 1.05, 1.78, 3.34, 4.00,
                   f"{XIE}, Fig. 1C",
                   "HeLa-low sensor: miRNA target sites in the 3'-UTR.",
                   show_caption=True)
    d.rows(s, [
        ("the output", "One transcript, coding the protein that kills the "
                       "cell."),
        ("the sensor", "Four copies of a sequence complementary to the "
                       "marker, placed in that transcript's 3' untranslated "
                       "region."),
        ("so", "Marker present → transcript degraded → no output. A marker "
               "that should be absent in HeLa switches the circuit OFF "
               "wherever it is present."),
    ], top=2.10, label_w=1.9, left=4.65)
    d.notes(s,
           "The simpler of the two sensors and the one to start on.\n "
           "The output transcript carries four repeats of a sequence the "
           "marker binds. Marker present, transcript degraded, no protein.\n "
           "So each HeLa-low marker is a veto. Any one of the three present "
           "shuts the circuit down.")


def _sensor_high(d):
    """The double inversion AND the feed-forward loop, kept apart.

    Adam, 22 November: "Why twice? In this case it is not REALLY inverted
    twice is it? We knock down the activator or the inhibitor and we knock
    down the inhibitor. So it just making it leakless isn't that correct?"

    He has the mechanism exactly right and the slide earned the question by
    merging two things Xie built separately. The paper, p. 1307: the original
    design is "the small interfering RNA (siRNA)-targeted transcriptional Lac
    repressor (LacI) and a LacI-controlled promoter CAGop" -- that is the
    double inversion, and it is genuinely two inversions: marker inhibits
    LacI, LacI inhibits output. Then, separately: "We improved the ON:OFF
    ratio of our original design to approximately 8- to 10-fold by
    introducing a reverse tetracycline-controlled transactivator (rtTA) to
    control LacI and by targeting both the repressor and the activator using
    miRNA in a feed-forward loop".

    So the rtTA arm is a SECOND, PARALLEL route to the same inversion, not a
    third inversion -- which is why Adam's "leakless" reading is close: it is
    gain on an inversion that already computed the right thing. The two rows
    are now separate, and the slide says which one is logic and which is
    gain. "Double-inversion" is the authors' own term, in quotes in the text.
    """
    s = d.light()
    d.header(s, "segment 2", "sensing a marker that should be PRESENT")
    d.title(s, "A HIGH marker is inverted twice")
    d.paper_figure(s, "xie2011_fig1b", 0.60, 1.95, 5.30, 3.70,
                   f"{XIE}, Fig. 1B",
                   "Two routes, each inverting twice.",
                   show_caption=True)
    d.rows(s, [
        ("the problem", "A microRNA only subtracts. A PRESENT marker can "
                        "only lower."),
        ("route one", "Aim it at LacI's transcript. LacI sits on the output "
                      "promoter CAGop, at two LacO operator sites. Marker "
                      "up, LacI down, output up."),
        ("route two", "It ALSO knocks down rtTA, which MAKES LacI. Same "
                      "destination."),
        ("why both", "A feed-forward loop, not new logic. rtTA and the loop "
                     "reach 8–10× ON:OFF together; the loop's own share is a "
                     "doubling on miR-21, less on the other."),
    ], top=1.82, label_w=1.8, left=6.15, bottom=6.92)
    d.notes(s,
           "This is the piece that is not obvious, and I expect the question "
           "'why twice' every year, so I answer it on the slide.\n "
           "Start from the constraint. A microRNA represses. There is no part "
           "that reads 'marker present' and turns something on. So to make a "
           "PRESENT marker switch the output ON, aim it at a repressor that "
           "is itself holding the output down. Marker up, LacI down, output "
           "up. Two inversions, and the authors call it a double-inversion "
           "module in those words.\n "
           "Second row. They did not stop there. LacI is itself made by an activator, rtTA, "
           "and the same microRNA knocks rtTA down too. So the marker pushes "
           "LacI down by two routes at once.\n "
           "If someone says 'that is just making it leakless' they are nearly "
           "right, and I say so. It is not a third inversion and it does not "
           "change what the circuit computes. It is gain.\n "
           "Be careful quoting their number, because I have had it wrong. "
           "Eight- to tenfold is where the ON:OFF ratio ENDS UP, and they "
           "credit two changes together: putting LacI under rtTA, and "
           "targeting both with the microRNA. The loop on its own is a "
           "smaller purchase. Their supplement compares this motif against "
           "the same motif with the rtTA knockdown removed, and the loop "
           "almost doubles the ON:OFF ratio of the miR-21 sensor while only "
           "moderately improving the miR-17-30a one — they put the "
           "difference down to how well each microRNA knocks its own target "
           "down.\n "
           "So the honest figure for the loop is about a factor of two on one "
           "arm. That is the more useful number anyway, because of what it "
           "costs: rtTA is one more thing that has to be transcribed and "
           "translated before LacI can be made at all, so this doubling is "
           "bought by making the start-up path LONGER. Hold that until the "
           "cold-start slide, where the length of that path is the whole "
           "hazard.\n "
           "The two are separate. The double inversion is logic synthesis \u2014 "
           "implementing a literal the medium does not offer. The "
           "feed-forward loop is tuning. Conflating them is how you end up "
           "thinking the logic needed fixing when it did not.\n "
           "One thing to have ready, because somebody reads the inset. The "
           "little boxed schematic on the left of their panel is labeled "
           "double-inversion module, and that label covers the WHOLE sensor, "
           "rtTA included — not one of the two routes. Inside the box "
           "are both edges: the marker inhibits the activator, which makes "
           "the repressor, which holds the output down; and the marker also "
           "inhibits the repressor directly. Both push LacI down, which "
           "is why they can run in parallel without fighting. If the "
           "question comes, that is the answer.\n "
           "Cost: two inversions and an extra transcription factor for every "
           "HeLa-high marker, which is part of why there are only two of "
           "them and three of the cheap kind.")

def _ffl(d):
    """Which feed-forward loop this is, in session 10's own map.

    Adam, 22 Nov: "This is a coherent feedforward loop. We should harken back
    to the Alon paper and the 'type' of feedforward and what conceptually
    this does."

    TYPE CHECKED AGAINST THE TABLE, not from memory -- the first answer I
    reached for was type 3 and it is wrong. Reading Mangan & Alon 2003 Table
    1, already an asset in this repo from session 10: type 2 is X -| Y,
    Y -> Z, X -| Z. Xie's loop is marker -| rtTA, rtTA -> LacI, marker -|
    LacI. That is COHERENT TYPE 2. (Type 3 is X -> Y, Y -| Z, X -| Z, which
    is not this.) Their "inverted out" row says Yes for type 2, which is
    right: the marker's net effect on LacI is repression.

    THE PAYOFF, and it is why this slide earns its place rather than just
    naming a motif. Table 1's response-delay row for coherent type 2 with AND
    logic: the Sx ON step is NOT delayed; the Sx OFF step IS. Sx here is the
    HeLa-high marker. A cell where that marker is ABSENT is precisely a cell
    the circuit must spare -- so Alon's table predicts the delay lands on
    exactly the transition where a bystander dies. `_cold_start`, two slides
    on, is that prediction in protein.

    Honest limit, in the notes: Mangan & Alon analyze a step in a cell at
    steady state, and ours is a cold start from zero. Different regimes, same
    direction, same reason -- the OFF state has to be manufactured.
    """
    s = d.light()
    d.header(s, "segment 2", "naming the motif")
    d.title(s, "This loop is a coherent type 2")
    d.rows(s, [
        ("the three signs", "marker \u22a3 rtTA.   rtTA \u2192 LacI.   "
                            "marker \u22a3 LacI."),
        ("so: coherent", "Both paths to LacI are negative, so they agree "
                         "\u2014 session 10's test."),
        ("which of the four", "X \u22a3 Y, Y \u2192 Z, X \u22a3 Z "
                              "\u2014 type 2."),
        ("what type 2 does", "Read their delay row. Marker-ON is not "
                             "delayed. Marker-OFF is."),
    ], top=1.95, label_w=2.6, right=8.70, bottom=6.10)
    d.paper_figure(s, "mangan2003_coherent_type2", 9.15, 1.95, 2.95, 2.80,
                   "Mangan & Alon 2003, Table 1",
                   "Excerpt: the type-2 column.", show_caption=True)
    d.foot(s, "A cell with the marker ABSENT is a cell we must spare. The "
              "delay lands exactly there.")
    d.notes(s,
           "We did this in session 10 and I want the number, not just the "
           "word.\n "
           "Three edges. The marker represses rtTA. rtTA makes LacI. The "
           "marker also represses LacI directly. Two paths from marker to "
           "LacI and both are negative, so they agree \u2014 coherent, which "
           "is the test they used in session 10.\n "
           "Now which of the four. Go to their table. Type 2 is X inhibits "
           "Y, Y activates Z, X inhibits Z. That is ours exactly. Their "
           "inverted-out row says yes for type 2, which checks: the marker's "
           "net effect on LacI is to push it down.\n "
           "Their delay row. For coherent type 2 with AND "
           "logic, the response to the input going ON is not delayed, and "
           "the response to the input going OFF is. A sign-sensitive delay, "
           "which is what we said coherent loops are for.\n "
           "The cells with this marker OFF are the ones that are not HeLa \u2014 "
           "the ones we must not kill. They bought "
           "a doubling of ON:OFF with this loop and the delay it "
           "introduces falls on exactly the transition that decides whether "
           "a bystander lives. We see it in protein shortly.\n "
           "One honesty note if anyone is sharp about it. Mangan and Alon "
           "are analyzing a step change in a cell that is already running. "
           "Ours is delivery into a cell where nothing exists yet. Different "
           "regime. Same direction, and for the same reason \u2014 the OFF "
           "state is something that has to be built.")


def _integrate(d):
    """Fig. 1D -- and De Morgan, which is where AND becomes physical.

    Adam, 22 Nov: "If I look naively at slide 15 - why isn't this an OR -- if
    any one of them are high the transcript is degraded?"

    He is right about the mechanism and the slide never reconciled it: the
    old foot called it an AND while the old notes said "any one of them can
    shut it down on its own", which is an OR. Both are true, and the step
    between them is De Morgan. DEGRADATION is an OR of vetoes. The OUTPUT is
    its complement, and NOT(A or B or C) = (NOT A) and (NOT B) and (NOT C).

    This also explains the asymmetry `_gates` asserted but did not justify.
    A subtract-only medium gives you a wired-OR of vetoes for nothing --
    every veto just adds sites to the same molecule -- and a wired-OR of
    vetoes IS an AND of negated literals. That is why three NOT literals cost
    one UTR and two plain literals cost two transcription factors apiece.

    It generalizes past the three NOTs. The paper, p. 1307: "all HeLa-high
    markers must be present at the same time to enable output expression
    from CAGop because any individual double-inversion module can efficiently
    repress the output by itself". So the HIGH arms are vetoes too, at the
    promoter instead of the UTR. Five vetoes, OR'd, complemented: one NOR.
    """
    s = d.light()
    d.header(s, "segment 2", "the whole classifier")
    d.title(s, "Five vetoes, complemented, make an AND")
    d.paper_figure(s, "xie2011_fig1d", 0.70, 1.88, 5.50, 3.45,
                   f"{XIE}, Fig. 1D",
                   "The integrated classifier.", show_caption=True)
    d.rows(s, [
        ("what you see", "Three NOT markers share ONE 3' UTR. Any one "
                         "degrades it \u2014 an OR."),
        ("De Morgan", "The output is its complement: NOT(A or B or C) = NOT A "
                      "and NOT B and NOT C. Nobody wired a gate."),
        ("the HIGH arms", "Veto on the promoter, not the UTR. Five vetoes, "
                          "one NOR."),
        ("why two come out plain", "A HIGH arm vetoes when its marker is "
                                   "ABSENT, so complementing it gives a "
                                   "PLAIN literal."),
    ], top=1.82, label_w=1.9, left=6.62, bottom=6.88)
    d.notes(s,
           "Somebody always asks why this is an AND when any single marker "
           "can shut it down on its own, and they are right to. That IS an "
           "OR.\n "
           "The three NOT markers all put their target "
           "sites in the same 3' untranslated region. So the transcript is "
           "destroyed if 141 is here OR 142 is here OR 146a is here. "
           "Degradation is an OR.\n "
           "But the thing we care about is the OUTPUT, and the output is "
           "what survives. It is the complement of that OR. NOT of an OR is "
           "an AND of the NOTs. De Morgan, and it is sitting in a 3' UTR.\n "
           "Now connect it back to the synthesis slide, because this is the "
           "reason for the asymmetry I asserted there. In a medium that only "
           "subtracts, vetoes are nearly free: you want another one, you add "
           "more sites to the same molecule, and no new parts. And a "
           "wired-OR of vetoes is automatically an AND of negated literals. "
           "That is why three NOTs cost one UTR and two plain literals cost "
           "a transcription factor each.\n "
           "Last row, and it is their sentence, not mine. The HIGH arms are "
           "vetoes as well \u2014 they say any individual double-inversion "
           "module can repress the output by itself. The module sits on the "
           "promoter instead of the UTR, but it does the same job. So the "
           "whole classifier is five vetoes OR'd together and then "
           "complemented. One NOR, five inputs.\n "
           "One more step, and it is the one that makes the rule come out "
           "right. Taken literally, five vetoes complemented would give five "
           "NEGATED literals — and our rule has only three. The missing "
           "premise is what a HIGH arm's veto responds to. It fires when its "
           "marker is ABSENT, so its veto is already a NOT. Complement a NOT "
           "and you are back to a plain literal. That is exactly why miR-21 "
           "and miR-17-30a appear plain in the expression while the other "
           "three appear negated.\n "
           "The one-molecule fact returns later: whether sites share a "
           "molecule is what decides whether their effects multiply.")

def _cold_start(d):
    """The curves BUILT, four frames beside four steps.

    Adam, 22 November: "I think it is hard to go from slide 18 to 19. We do
    not work out where those curves come from. WE need to be explicit about
    it. Take them through it step by step."

    He is right and the jump was severe: the De Morgan slide ends in settled
    Boolean logic and the next one opened on two finished time courses that
    nothing had derived. Now the picture grows a line at a time alongside the
    reasoning that puts it there.

    The engineering content is session 16's rule in their own words -- "an
    absent activator holds a gene off, an absent repressor lets it fire" --
    applied to an output that sits under CAGop with LacI as its only brake.
    The asymmetry is in what has to be MANUFACTURED: the microRNA inputs are
    endogenous and already at their level, while every protein the circuit
    needs starts at zero.

    `_hazard_size` follows and computes how big the spike is. This run only
    establishes that it exists and where each curve comes from.
    """
    d.derivation_fig(
        "segment 2", "where the two curves come from",
        "Same logic, two implementations, two histories",
        [("At the moment the circuit lands",
          "microRNA: already there.   circuit: zero",
          "the inputs are endogenous, so they sit at whatever level this "
          "cell holds. Nothing the circuit needs has been made yet"),
         ("The NOT arm needs nothing built",
          "marker present  \u2192  transcript degraded",
          "the repressing agent IS the input, and it acts on the first "
          "transcript. The output never leaves a low leak"),
         ("The HIGH arm starts wide open",
          "no LacI  \u2192  CAGop open  \u2192  output rises",
          "in a cell we must spare the marker is ABSENT, so LacI is never "
          "knocked down \u2014 but it does not exist yet either"),
         ("LacI arrives hours late",
          "LacI up  \u2192  promoter shuts  \u2192  output off",
          "the brake works. It is applied to a cell that has already made "
          "killer protein it should never have seen")],
        [FIG + "s26_cold_start_1.png", FIG + "s26_cold_start_2.png",
         FIG + "s26_cold_start_3.png", FIG + "s26_cold_start_4.png"],
        closing="Absent activator: gene off. Absent repressor: gene "
                "fires. No activator here.",
        note="The logic is identical on both arms. The histories are not, "
             "and that is the whole point.\n "
             "Start from what is in the cell the moment the plasmid lands. "
             "The microRNAs are endogenous \u2014 they are already at "
             "whatever level this cell type holds them at. Everything the "
             "circuit needs is at zero, because none of it has been made.\n "
             "Take a cell we must spare because a HeLa-low marker is "
             "PRESENT. That marker sits on the output transcript directly. "
             "Nothing has to be built, so the output never spikes \u2014 it "
             "sits at a low leak, which these sensors do have and which "
             "we meet again in the mixture.\n "
             "Now a cell we must spare because a HeLa-high marker is ABSENT. "
             "The OFF state here is LacI sitting on the promoter. LacI does "
             "not exist yet. CAGop is a strong promoter with nothing on it, "
             "so the output is made.\n "
             "LacI does arrive, and the promoter shuts. The brake is not "
             "broken \u2014 it is late. What the cell keeps is the protein "
             "made in between.\n "
             "Session 16 gave them the rule and I use their words: an absent "
             "activator holds a gene off; an absent repressor lets it fire. "
             "This output is a NOT gate with no activator anywhere, so it "
             "fires on arrival.\n "
             "Two honest caveats. The curve is a sketch, not data \u2014 "
             "whether that peak reaches a killing level depends on rates "
             "nobody has measured, and we size it next. And this is the one "
             "place today where the fix is a design change rather than a "
             "measurement: put an activator on the output and the problem "
             "goes away. The cost of that change is a transcription factor "
             "the circuit does not have, and its own promoter.")

def _hazard_size(d):
    """The hazard PROVED rather than asserted. Adam, 22 November: "Slide 19
    introduces the hazard but doesn't prove it."

    He is right -- the picture is a declared sketch, and a sketch is not an
    argument. What can be derived without any unmeasured parameter is the
    SIZE of the glitch relative to the dose the circuit was designed to
    deliver, because the promoter strength cancels.

    In a spared cell CAGop runs unrepressed from delivery until LacI reaches
    its threshold; over a window short against the output's lifetime the
    protein accumulated is rate x window. In a HeLa cell the same promoter,
    held on and balanced by turnover, gives rate x lifetime. The ratio is
    window / lifetime, and the rate drops out.

    So the transferable rule, which is what the back half of this deck has
    been short of: THE SIZE OF A COLD-START HAZARD IS THE RATIO OF THE
    BRAKE'S BUILD TIME TO THE OUTPUT'S LIFETIME. Both are hours here, so the
    ratio is not small.

    And the two theses meet: the engineering half says the implementation
    creates the hazard, the epistemic half says neither time was measured,
    so the room derives a formula and then finds it cannot be evaluated from
    anything in the paper.
    """
    d.derivation(
        None, "segment 2", "how big the glitch is",
        "The glitch is a ratio of two times",
        [
            ("what a spared cell makes",
             "output  =  rate  x  window",
             "CAGop is unrepressed from the moment the circuit lands until "
             "LacI reaches its threshold. That is the window."),
            ("what a HeLa cell gets",
             "output  =  rate  x  lifetime",
             "The same promoter, so the same rate \u2014 held on, and "
             "balanced by the protein's turnover."),
            ("divide",
             "glitch  /  intended  =  window  /  lifetime",
             "Promoter strength cancels. Short-window form: it OVER-states, "
             "so it is a conservative bound."),
        ],
        closing="Order one \u2014 and neither time is measured here.",
        
        note="The picture before this one is a sketch, so here is the part "
             "that does not need one.\n "
             "In a cell we must spare, CAGop is wide open from the moment "
             "the circuit arrives until LacI gets there. Whatever that "
             "promoter's rate is, the output made is that rate times the "
             "window.\n "
             "One honesty note on the division, and it cuts our way. Rate "
             "times window is the straight-line answer, good while the "
             "window is short against the output's lifetime. Done exactly, "
             "with the protein turning over, the ratio is one minus e to the "
             "minus window over lifetime. Our form is the straight line "
             "through that curve, so it always reads HIGH — at window "
             "equal to lifetime it says one where the truth is 0.63. That "
             "makes it a conservative bound on the hazard, which is the "
             "direction you want to be wrong in when the output is a killing "
             "protein.\n "
             "A HeLa cell, which we intend to kill, has the same promoter "
             "running. At steady state it holds rate times the protein's "
             "lifetime.\n "
             "Divide and the rate disappears. The fraction of a lethal dose "
             "a bystander receives is the window divided by the lifetime, "
             "and nothing else enters.\n "
             "That is the rule worth carrying out of today: the size of a "
             "cold-start hazard is the brake's build time over the output's "
             "lifetime. It is not about this circuit.\n "
             "Then the uncomfortable part. LacI has to be transcribed, "
             "translated and accumulate, which is hours. hBax lifetime is "
             "also hours. So the ratio is not small \u2014 and neither "
             "number appears anywhere in this paper. We derived a formula we "
             "cannot evaluate, which is the same complaint we have been "
             "making about the panel all hour, in a different currency.")


def _thirty_two(d):
    """The settled half: the contract is broken in three of thirty-two rows.

    Xie p.1309: "we validated the response of the complete circuit (Fig. 2E)
    in HeLa cells by systematically modulating all inputs and measuring the
    output for a total of 2^5 = 32 combinations of ON and OFF inputs (fig.
    S6). Although the results generally agree with expectation in all 32
    cases, we detected undesirably high output levels in the three conditions
    in which one of the HeLa-high markers and all HeLa-low markers were set
    to OFF." The fix: "we introduced in a HeLa-high sensor an additional
    posttranscriptional repression element by engineering intronic miRNA to
    coexpress with LacI".
    """
    s = d.light()
    d.header(s, "segment 2", "the settled state, measured")
    d.title(s, "Three rows made output when the rule said none")
    d.rows(s, [
        ("what they did", "EMULATED all 2\u2075 = 32 input states in HeLa: "
                          "target sites deleted to make a HeLa-high marker "
                          "read OFF, mimics added to make a HeLa-low one "
                          "read ON. n = 3."),
        ("which three", "miR-21 off, miR-17-30a off, or both \u2014 each with "
                        "all three HeLa-low markers off."),
        ("what went wrong", "The rule says the output should be OFF in "
                            "those three. The circuit still made output. "
                            "That is a cell it would act on by mistake \u2014 "
                            "though the output here is DsRed, so nothing "
                            "died."),
        ("their fix", "A second repressing element in the HeLa-high "
                      "sensor. Worst-case ON:OFF went from about 4 to "
                      "about 10."),
        ("what that bought", "At 4, a bad row sits at 0.25 of HeLa \u2014 "
                             "over the 20% cut. At 10 it sits at 0.10, "
                             "under it."),
    ], top=2.05, label_w=2.6)
    d.foot(s, "Every failure is on the sensor that needs a protein built. "
              "These 32 rows are the circuit BEFORE that fix (table S2A); "
              "every killing number later today is the fixed circuit "
              "(table S3A).")
    d.notes(s,
           "They did the thing you should do with a contract: check every "
           "row of it — and read HOW, because it is not what the phrase "
           "suggests.\n "
           "Nobody turned a microRNA off. To make a HeLa-high marker read "
           "OFF they DELETED its target sites from the circuit, which gives "
           "four circuit variants rather than four marker states; to make a "
           "HeLa-low marker read ON they transfected a mimic. All thirty-two "
           "rows are in HeLa, n of three. The paper argues the equivalence "
           "rather than assuming it — target elimination disrupts RNAi "
           "even when the marker is highly expressed, so it stands in for "
           "the marker being absent.\n "
           "That is worth a beat, because it also explains the three "
           "failures. A de-targeted double-inversion module is a module with "
           "no knockdown at all, so those rows are measuring the module's "
           "own ON:OFF ratio. Which is exactly why the fix was more "
           "repression.\n "
           "Thirty-two combinations, measured. Read Xie's own sentence "
           "first, because it is more generous than mine: the results "
           "generally agree with expectation in all thirty-two cases, and "
           "they detected undesirably high output in three. I am calling "
           "those three wrong, and here is the arithmetic that lets me. "
           "Worst-case ON:OFF was about four, so a bad row sits at a "
           "quarter of HeLa output, and the cut is twenty percent. A "
           "quarter is over it.\n "
           "The three are all the same shape \u2014 at least one HeLa-high "
           "marker off, with all three HeLa-low markers off. Two high "
           "markers, so three ways for at least one to be off: either "
           "alone, or both. That is where the three comes from.\n "
           "Read that against the expression. One HIGH marker off should "
           "make the AND false, so the output should be silent. It was not. "
           "The repression on that arm was not deep enough to hold the "
           "output down on its own.\n "
           "And notice the direction, because it is the same direction as "
           "the transient on the slide before. Every failure is a false "
           "positive \u2014 the lethal direction, if the output were hBax. "
           "It was not: this is DsRed, and these rows were fixed before "
           "anything carried a killing gene.\n "
           "Their fix was more repression on the same arm, and I want to "
           "give them credit for the whole sequence, because it is what "
           "good engineering looks like: they tested every row of their "
           "own contract, found three that leaked, worked out which arm "
           "was weak, built a second repressing element into it, and "
           "roughly doubled the worst-case ON:OFF. The problem was never "
           "the logic. The logic was right in all thirty-two rows. The "
           "implementation of one literal was weak, and they strengthened "
           "it.\n "
           "Say the construct difference out loud, because it decides what "
           "these three rows mean for the rest of the hour. The thirty-two "
           "rows are table S2A, before the fix. Everything from the sensor "
           "panel onward \u2014 and every killing number today \u2014 is table "
           "S3A, with it. So these are not three standing holes in the "
           "circuit we go on to measure. They are three holes that got "
           "found and closed.\n "
           "Putting the two sensor slides together: the HeLa-low arm acts on "
           "the output and never fails, settled or transient. Everything "
           "that goes wrong goes wrong on the arm where a protein has to be "
           "made. That is the design lesson, and it is not in the paper.")


def _expression(d):
    """The rule BUILT, in two steps, out of the authors' own screens.

    Adam, 22 November: "On slide 12 we say we are going to build it but we
    don't. We don't take the screen and work that out."

    Correct, and the fix needs both halves of their search. The HeLa-HIGH
    half is already done on the screen slide -- fig. S3, candidates whose
    HeLa arrow sits out in the tail. This slide does the half that explains
    why the rule is asymmetric, and it is drawn in their Fig. 2B.

    The step the deck was skipping: two HIGH markers ALONE still fire in
    healthy tissue. The paper, p. 1307 -- the two-marker circuit gives at
    least a fivefold difference between HeLa and all but a few healthy cell
    types in the atlas, and they then searched for HeLa-low markers highly
    expressed in those misclassified types and unexpressed in HeLa.

    Fig. 2B is that search's result, and reading it is the derivation: HeLa
    is at the floor on all three rows, and every misclassified type is
    covered by at least one marker -- miR-141 for pancreatic islets and
    MCF10A, miR-146a for both podocyte states, miR-142(3p) for
    undifferentiated podocytes. NOTE the columns are HEALTHY atlas cell
    types, not the seven-line panel; the room will assume otherwise.
    """
    s = d.light()
    d.header(s, "segment 2", "from the atlas search to a rule")
    d.title(s, "Why the rule needs three NOT terms")
    d.paper_figure(s, "xie2011_fig2b", 0.72, 1.84, 3.42, 2.90,
                   f"{XIE}, Fig. 2B", "")
    d.rows(s, [
        ("step 1, done", "The atlas gave miR-21 and miR-17-30a. These "
                         "columns are cloning frequencies \u2014 nothing here "
                         "carried a sensor."),
        ("what those alone do", "Their model PREDICTS those two fire in "
                                "healthy types too \u2014 islets, podocytes, "
                                "MCF10A."),
        ("step 2", "So find markers absent in HeLa, present in exactly "
                   "those cells."),
    ], top=1.84, label_w=2.3, left=4.48, bottom=5.12)
    d.text(s, "miR-21  AND  miR-17-30a  AND  NOT miR-141  AND  "
              "NOT miR-142(3p)  AND  NOT miR-146a",
           M, 5.62, 11.4, 0.76, size=24, bold=True, color=TEAL)
    d.foot(s, "Five markers in one arrangement. Later we search all 2⁵ − 1 = 31 subsets of them.")
    d.notes(s,
           "We build the rule here rather than take it from the paper.\n "
           "Half of it is already done. On the screen slide we picked the "
           "candidates whose HeLa arrow sat out in the tail, and that gives "
           "miR-21 and miR-17-30a.\n "
           "Now the step that explains the shape of the whole circuit. Two "
           "markers that say HeLa are not enough. Their two-marker version "
           "separates HeLa from everything in the atlas except a handful of "
           "HEALTHY cell types \u2014 pancreatic islets, two kinds of "
           "podocyte, and MCF10A, which is breast epithelium. Say what that "
           "is: their model's output over atlas profiles. Nobody put this "
           "circuit into a pancreatic islet. A circuit built on recognition "
           "alone is PREDICTED to fire in those cell types, and that "
           "prediction is what sent them looking for more markers.\n "
           "So they went looking for the opposite kind of marker: something "
           "absent in HeLa and present in exactly the cells that were being "
           "misclassified. Fig. 2B is what they found.\n "
           "One honest wrinkle before we read it: they do not claim clean "
           "coverage. On undifferentiated podocytes they say miR-146a alone "
           "'may not be enough', and that is why a second marker, "
           "miR-142(3p), was added. Judgment call, written down as one.\n "
           "Read it with them. The HeLa column is at the floor on all three "
           "rows, which is what makes them usable as NOT terms. Then across: "
           "miR-141 is high in pancreatic islets and in MCF10A, miR-146a in "
           "both podocyte states, miR-142(3p) in the undifferentiated ones. "
           "Every column that was a false positive is covered by at least "
           "one row.\n "
           "One thing to correct before anyone assumes it: these columns are "
           "healthy cell types out of the atlas, not our seven-line panel. "
           "The three NOT markers were chosen against healthy tissue.\n "
           "That is where two-to-recognize and three-to-reject comes from. "
           "The asymmetry is not an accident of the biology \u2014 it is "
           "what happens when recognition alone leaves bystanders inside "
           "your positive set.\n "
           "Six markers, five sensor modules: miR-17 and miR-30a are read by "
           "one composite module.")

def _product(d):
    """PILOT-SPEC §4 item 1, and move 2's teaching point in one slide.

    The coverage pass found the product itself on no slide: the Boolean
    expression was there, the word "product" was used in three speaker notes,
    and the equation PS9's Q9 is autograded on was nowhere. A formula the deck
    never shows is not assessable (`ps-bar.md` §D).
    """
    s = d.light()
    d.header(s, "segment 2", "from Boolean to arithmetic")
    d.title(s, "A classifier is a threshold on a product")
    d.text(s, "y  =  x₍miR-21₎  ×  x₍miR-17-30a₎  ×  (1 − x₍miR-141₎)  ×  "
              "(1 − x₍miR-142(3p)₎)  ×  (1 − x₍miR-146a₎)",
           M, 2.50, 11.4, 0.95, size=22, bold=True, color=TEAL)
    d.rows(s, [
        ("a HIGH marker contributes x", "Present in the cell, near 1, and the "
                                        "product survives."),
        ("a NOT marker contributes 1 − x", "Present in the cell, so 1 − x is "
                                           "near 0, and the product "
                                           "collapses."),
        ("every factor lies in [0, 1]", "So y does too, and y can only fall "
                                        "as markers are added. AND is "
                                        "multiplication here, not a gate."),
    ], top=3.85, label_w=4.0)
    d.foot(s, "Ours, not theirs: Xie's response function ADDS the two HIGH "
              "terms inside a threshold (SOM eq. 14) and multiplies only the "
              "three NOTs. We multiply all five.")
    d.notes(s,
           "This is the move from logic to arithmetic and it is the reason "
           "today is possible at all.\n "
           "Each HIGH marker contributes its level. Each NOT marker "
           "contributes one minus its level. Multiply the five.\n "
           "Say whose model this is, because it is not quite theirs. Xie "
           "multiply the three HeLa-low contributions, exactly as we do. For "
           "the two HeLa-high arms they do something different: they ADD the "
           "two residual-repression terms and subtract the sum from one, "
           "with a hard zero once the sum crosses one. That is more "
           "switch-like than a "
           "product. Ours is the simpler object and it is the one the "
           "problem set is built on, but when we meet the gap between "
           "prediction and measurement later, part of that gap is this "
           "choice and not the biology.\n "
           "Every factor is between zero and one, so the product is too, and "
           "adding a marker can only push it DOWN. That is worth holding: it "
           "already tells us that more markers is not free.\n "
           "And the last line is the whole reason a therapy can have a "
           "specification. If this were a Boolean circuit there would be "
           "nothing to set and nothing to trade. It is a continuous number "
           "with a cut on it, so we can ask what the cut costs.")


def _fig2d(d):
    s = d.light()
    d.header(s, "segment 2", "the data")
    d.title(s, "What they measured: five sensors, seven lines")
    d.paper_figure(s, "xie2011_fig2d", 0.60, 1.72, 8.0, 4.10,
                   f"{XIE}, Fig. 2D",
                   "Five sensor modules across the seven lines, n = 3. Their "
                   "colours: BLUE the two HIGH modules, RED the three "
                   "NOT ones.",
                   show_caption=True)
    d.text(s, "These are SENSOR OUTPUTS, not marker levels.\n\nEvery series "
              "is oriented so HeLa's DESIRED state reads high \u2014 the NOT "
              "terms were applied by the biology. We undo that first.\n\n"
              "CAVEAT: not one experiment. SH-SY5Y and T47D went in by "
              "nucleofection \u2014 2\u00d7 DNA on the three NOT series, 3\u20133.75\u00d7 "
              "on the two HIGH ones.",
           8.72, 1.95, 3.90, 4.30, size=17, color=INK, spacing=1.10)
    d.notes(s,
           "Thirty-five numbers and they are the whole session. We digitized "
           "them; the three-decimal table is in the notes I post.\n "
           "The trap is on the right. These bars are what the SENSORS report, "
           "and a sensor for a NOT marker is already inverted. So a tall bar "
           "on the miR-141 series does not mean lots of miR-141 — it means "
           "LITTLE miR-141.\n "
           "If we reason about these as marker levels every conclusion comes "
           "out backwards. So we convert first.\n "
           "One caveat off the foot before we use the table, and then we "
           "move on. These seven columns were not all produced the same way. "
           "Five lines went in with Effectene; SH-SY5Y and T47D went in by "
           "nucleofection at double the DNA. Where Xie show nucleofection "
           "data elsewhere in the supplement they pair it with HeLa "
           "nucleofected side by side in the same batch — that is on "
           "their Fig. 3 panels, not this one, but it tells you they treated "
           "the two methods as not directly comparable.\n "
           "We are going to pool them anyway, because that is what you have "
           "to do to get one number out of seven columns. Worth knowing that "
           "T47D is one of the two, and T47D turns out to be the line our "
           "margin is measured against. Flag it and keep going.")


def _to_levels(d):
    """Nine slides of data hygiene, compressed to one. Adam, 22 November:
    "Slides 20-37 - these seem unclear to me. Something about the language
    makes it hard to understand," and the standing instruction to find cuts.

    WHAT THIS REPLACES: `_convert` (4 steps), `_normalize` (4 steps) and
    `_recipe`. The two derivations walked the arithmetic a line at a time;
    the room does not need that walk, the problem set does. `_recipe` put
    four lines of library code on a slide that are ALREADY printed verbatim
    in ps09 with the convention spelled out beside them, so it was pure
    duplication.

    WHAT HAD TO SURVIVE, and did. PS9 Q9 is autograded on the two-case
    conversion, so the rule stays on a slide: a HIGH module's level IS the
    scaled output, and only the three NOT modules subtract. An earlier build
    taught `x = 1 - r` for all five, which inverts the classifier -- that
    error must not come back through a compression.

    The 0.000 trap stays too, because `_real_matrix` plants it early and this
    is where it is paid off: those three cells are each the largest value
    inverted sensor, not a marker that is absent.

    `_hela_row` still follows as the worked instance, which is the whole
    reason this compression is safe -- the general rule here, one line read
    out loud there.
    """
    s = d.light()
    d.header(s, "segment 2", "from their table to marker levels")
    d.title(s, "Only three of the five invert")
    d.text(s, "HIGH module:   x  =  scaled output          "
              "NOT module:   x  =  1  \u2212  scaled output",
           M, 2.30, 11.4, 0.80, size=24, bold=True, color=TEAL)
    d.rows(s, [
        ("scale first", "Divide each MARKER by its own largest value across "
                        "the seven lines, so its biggest reading is 1."),
        ("then convert", "A HIGH module reads high where the marker is "
                         "high, so its level IS the scaled output. The three "
                         "NOT modules were inverted before measurement, so "
                         "they subtract."),
        ("the trap", "Three cells read 0.000 — HEK293 on miR-141 and "
                     "miR-146a, MCF-7 on miR-142(3p). Each was that "
                     "marker's biggest reading, inverted."),
    ], top=3.45, label_w=2.6, bottom=6.30)
    d.foot(s, "Session 17 in one line: you measured a part, then moved it, "
              "and the number moved.")
    d.notes(s,
           "Their table is sensor outputs. The classifier is written in "
           "marker levels. Two steps between them, and one of the two is "
           "where people get it wrong.\n "
           "Scaling first, because several bars run past 1.0 in their units. "
           "Each marker gets divided by its own biggest value across the "
           "seven lines, so a 1.0 means the most of that marker anyone "
           "here shows. That "
           "is panel-relative: measure an eighth line and all thirty-five "
           "numbers move.\n "
           "Now the conversion, and it is two cases. miR-21 and miR-17-30a "
           "are HIGH markers \u2014 their modules read high where the "
           "marker is high, so the level is just the scaled output. The "
           "other three are NOT markers, and the inversion already happened "
           "in the biology, so we take one minus the output to get back to "
           "how much marker is there.\n "
           "Applying the subtraction to all five inverts the classifier. "
           "HeLa comes out at 0.000 on miR-21 instead of 1.000. The "
           "autograder on the problem set checks this.\n "
           "Then the trap we set up with the raw table earlier. Three cells "
           "read exactly 0.000. That is not a marker that is absent \u2014 "
           "it is the line that happened to be the maximum on an inverted "
           "sensor, which after conversion lands at the bottom.\n "
           "The four lines of code for this are printed in the problem set "
           "with the convention beside them, so I do not put them up here.")


def _level_matrix(d):
    """The converted table, on screen, before anything is asked of it.

    ADAM'S RULING, 23 NOVEMBER 2026: "we need to properly introduce and
    explain the table."

    WHY IT EXISTS. `_question` asks the room to choose any subset of the five
    markers and any cut and work it for three minutes. Before this slide the
    converted matrix was on NO slide in the deck: `_hela_row` printed one row
    of it and quoted two loose cells from MCF-7 and T47D, so six of seven rows
    were absent and nobody could start. Two independent critics reached that
    on 23 November.

    IT GOES BEFORE `_hela_row`, NOT INSTEAD OF IT. The worked row is still the
    place the multiplication is done and the one-minus trap is paid off; what
    changes is that the room can now SEE MCF-7's 0.904 against HeLa's 0.192
    while that row is being worked, instead of taking the two numbers on
    faith.

    THE EXPLANATION GOES ABOVE THE PANEL, NOT IN ROWS BELOW IT. Two rows
    under a 3.60-tall table forced the figure down to 3.60, and at that
    height `figure_fit` found every vertically adjacent cell clearing by
    9 px against a 10 px floor and the gutter labels at 18 pt against a
    20 pt floor -- 35 problems. The table needs its full 4.30. A line above
    the panel also introduces it rather than trailing it, which is what
    Adam's ruling asked for.
    """
    s = d.light()
    d.header(s, "segment 2", "the table we are going to search")
    d.title(s, "The same table, in marker levels")
    # ONE LINE, AND IT HAS TO STAY ONE LINE. At 11.4 in and 20 pt this box
    # holds about 100 characters; the first version ran to 158, wrapped, and
    # the panel below covered the second line. `slide_fit` passed it, because
    # the BOX fits -- it is the wrapped text inside the box that did not.
    d.text(s, "Marker levels, 0 to 1. We want HeLa's two HIGH cells large "
              "and its three NOT cells small.",
           M, 1.56, 11.4, 0.52, size=20, color=INK, spacing=1.05)
    d.image_centered(s, FIG + "s26_level_matrix.png", top=2.14, band=4.30)
    d.foot(s, "A NOT marker earns its place only if the RIVALS carry it: "
              "DAOY tops miR-146a at 0.661 against HeLa's 0.306. What "
              "that buys only shows up once we have a cut.")
    d.notes(s,
           "This is the table we just converted, all of it, and it is the "
           "table we work from for the rest of the segment.\n "
           "What moved: only the bottom three rows. The two HIGH markers "
           "were already pointing the right way. Undoing the inversion on "
           "the other three means every cell in here now means the same "
           "thing \u2014 how much of that marker that line carries, on a "
           "scale where 1.000 is the most anyone in the panel shows.\n "
           "Those three 0.000 cells are the ones I warned about earlier. "
           "They are not missing data and they are not a marker that is "
           "absent by fiat. Each is the line that happened to be the "
           "maximum on an inverted sensor, so after conversion it lands at "
           "the bottom. HEK293 carries the least miR-141 of anyone here.\n "
           "Now how to read it as the rule. Two HIGH rows at the top: we "
           "want HeLa's cell big. Three NOT rows underneath: we want HeLa's "
           "cell small. But notice that is only half the job \u2014 a NOT "
           "marker only earns its place if the RIVALS carry a lot of it. "
           "That is what does the rejecting, and it is the thing our "
           "scoring rule is going to turn out to be bad at.\n "
           "miR-146a is the clean case and it is worth pointing at. DAOY "
           "tops that row at 0.661, HeLa is down at 0.306. That one marker "
           "is the one aimed at DAOY. Hold onto it \u2014 we see what it "
           "buys when we set a cut."
           "Give them a moment on it. They need it when we start "
           "scoring marker sets.")


def _hela_row(d):
    s = d.light()
    d.header(s, "segment 2", "the positive line, as five numbers")
    d.title(s, "HeLa's row, after conversion")
    d.rows(s, [
        ("HeLa", "miR-21  1.000   ·   miR-17-30a  0.950   ·   miR-141  0.192 "
                 "  ·   miR-142(3p)  0.167   ·   miR-146a  0.306"),
        ("read it as the rule", "Both HIGH markers near the top. All three "
                                "NOT markers near the bottom. The Boolean "
                                "expression, visible as a row of numbers."),
        ("multiply it out", "1.000 × 0.950 × (1−0.192) × "
                            "(1−0.167) × (1−0.306) = 0.444. A NOT "
                            "marker contributes ONE MINUS its level — "
                            "multiply the row as printed and you get 0.009."),
        ("now MCF-7", "miR-21 reads 0.998 against HeLa's 1.000. The marker we "
                      "would reach for first does not separate them at all."),
        ("what rejects MCF-7", "miR-141. MCF-7 reads 0.904, HeLa 0.192 — "
                               "so the TERMS are 0.096 against 0.808, a "
                               "factor of eight."),
    ], top=2.05, label_w=2.5)
    d.foot(s, "T47D, the best negative line, reaches 0.301. The MARGIN is "
              "HeLa over the highest negative — a minimum over the six "
              "— so 1.475×.")
    d.notes(s,
           "HeLa's five levels read as the expression: two high, three low.\n "
           "Multiply them out on the slide, and multiply them the RIGHT way, "
           "because this is the single easiest place in the hour to get a "
           "wrong answer. These are marker LEVELS. A HIGH marker contributes "
           "its level; a NOT marker contributes one minus its level. Do that "
           "and HeLa is 0.444. Multiply the five numbers exactly as printed "
           "and you get 0.009, and the classifier picks SKBR3 instead of "
           "HeLa. The three inversions are the whole rule, so they have to be "
           "visible in the arithmetic.\n "
           "Then MCF-7 on miR-21 — 0.998 against 1.000. If we had picked the "
           "obvious marker and stopped, MCF-7 and HeLa would be "
           "indistinguishable.\n "
           "What does the work is miR-141. MCF-7 has it at 0.904, HeLa at "
           "0.192, so the terms are 0.096 against 0.808 — a factor of "
           "eight.\n "
           "And the margin for the whole classifier is 1.475 times. I put that "
           "number up now because we spend the rest of the hour finding out "
           "how little room that is.")


def _no_single_marker(d):
    s = d.light()
    d.header(s, "segment 2", "where the separation comes from")
    d.title(s, "No single marker identifies HeLa")
    d.image_centered(s, FIG + "s26_marker_margins.png", top=1.68, band=4.30)
    d.foot(s, "Xie Fig. 2D, digitized. HeLa is the top line on ONE of the "
              "five markers, and even there by only 0.002 — three percent of "
              "its own error bar.")
    d.notes(s,
           "Each column is one marker, each circle one cell line, and the term "
           "is what the classifier multiplies — the level for a HIGH marker, "
           "one minus the level for a NOT marker.\n "
           "HeLa is the teal dot. On four of the five markers some other line "
           "sits above it, marked in red. On miR-21 it wins by 0.002, which "
           "is about three percent of HeLa's own standard deviation on that "
           "sensor.\n "
           "So no single measurement here identifies HeLa. The separation on "
           "the right — 1.475 times — is manufactured entirely by multiplying "
           "the five together.\n "
           "That is the answer to why anyone would build a five-input "
           "circuit instead of a one-input one, and it sets up what comes "
           "next: if multiplying five is good, is multiplying six "
           "better?")


# ------------------------------------------- segment 3 · the cut, and error ---
def _cut_definition(d):
    """What a cut IS, before any cut is used. Adam, 22 November: "Slide 38.
    Again -- not clear where this is coming from after 37." And on the slide
    that uses it: "We need to better say what a 'cut' is and how it is
    'chosen' practically. What does it mean biologically?"

    Both complaints have one cause. The slide opened on THEIR definition of a
    false positive, which presumes the reader already knows a cut turns a
    continuous output into a call. The previous slide ends with a margin --
    1.48x -- and a margin is not a decision. That is the missing sentence and
    it is now the title.

    Three things the slide never said and now does:
      * what a cut is at all -- a threshold above which the circuit acts;
      * what it means BIOLOGICALLY here -- the output is hBax, so clearing
        the cut means making enough killer protein to die;
      * that the 20% is a REPORTING convention read off a simulated
        two-input panel, not a measured lethal dose. Those two numbers are
        not the same quantity, which is what `_output_vs_outcome` collects
        on later.
    """
    s = d.light()
    d.header(s, "segment 3", "turning an output into a call")
    d.title(s, "A margin is not a decision")
    d.paper_figure(s, "xie2011_fig2a", 0.72, 1.72, 3.45, 3.60,
                   f"{XIE}, Fig. 2A",
                   "SIMULATED, two markers. Red is HeLa here, not "
                   "the rival.",
                   show_caption=True)
    d.rows(s, [
        ("a cut", "A threshold on the output. Above it the circuit acts \u2014 "
                  "and the output is hBax, so clearing it means making "
                  "enough killer protein to die."),
        ("theirs", "20% of HeLa's own output, the contour on this panel."),
        ("what it misses", "A fraction cancels dose, not promoter. CAGop "
                           "runs hotter in HEK293 than HeLa — Xie blame that "
                           "for their false positives in the MIXTURE."),
        ("the real cut", "The hBax level a cell needs to die \u2014 its "
                         "property, not ours."),
    ], top=1.84, label_w=2.2, left=5.40, bottom=6.45)
    d.foot(s, "Session 13: a digital threshold costs you a WINDOW on either "
              "side of it. This cut has no window.")
    d.notes(s,
           "We have a margin and no decision. The product separates HeLa "
           "from the nearest line by about one and a half times. Nothing in "
           "that number tells us which cells die.\n "
           "A cut is what turns the output into a call. Pick a level; above "
           "it we say positive and the circuit acts.\n "
           "Here the action is apoptosis, so say what the cut means in the "
           "cell: it is the amount of hBax that kills. A cell clears the cut "
           "when it has made enough killer protein to die.\n "
           "Theirs is twenty percent of HeLa's output, and it is the contour "
           "drawn on this panel. Two things about that. It is a fraction, "
           "not an amount, because how much output a cell makes depends on "
           "how much circuit got into it, and that varies between dishes. "
           "And the panel is simulated, with two markers, not five.\n "
           "Now the part that matters most and is easiest to miss. A "
           "fraction of HeLa's output cancels the DOSE. It does not cancel "
           "the PROMOTER. The output sits behind CAGop, and CAGop is not "
           "equally strong in every cell type — in their own discussion "
           "they put their false positives down to high CAGop activity in "
           "HEK293 relative to HeLa, and say a promoter with more uniform "
           "activity across cell lines would help. So the same five sensors, "
           "doing the same logic, make more output in HEK293 than in HeLa "
           "for a reason that has nothing to do with microRNA.\n "
           "And there is a second cut nobody chose. The one we draw is on "
           "output. The one that decides whether a cell dies is the amount "
           "of hBax that cell needs to commit to apoptosis, and that is a "
           "property of the cell. They measured it: constitutive hBax killed "
           "HeLa and HEK293 efficiently and the other lines poorly, which is "
           "why they restricted the killing experiments to that pair.\n "
           "Put those together and HEK293 is the awkward line twice over: it "
           "has the hotter promoter, and it is one of only two lines "
           "constitutive hBax kills efficiently — the other being HeLa "
           "itself. The paper ranks neither of those two against the other, "
           "so I will not either. Hold onto it, because HEK293 is the line "
           "that gets killed in the mixture later.\n "
           "So twenty percent is how they report an error. It is not a "
           "measured lethal dose. Those are different quantities and we come "
           "back to the difference when we ask what the output actually "
           "did.\n "
           "The last row is what they get asked on the problem set. Because "
           "the cut is a fraction of HeLa's own output, HeLa always clears "
           "it. Sensitivity cannot fall. That is a fact about our "
           "convention, not about the markers \u2014 under an absolute cut, "
           "adding a sixth module shrinks every output including HeLa's, and "
           "the true positive can be lost.\n "
           "Session 13 gave us the other half: a digital threshold is only "
           "safe with a window on either side where you refuse to answer. "
           "This one is a bare line.")

def _rates(d):
    """The two ratios AND the staircase on one slide. Was a four-step
    derivation plus `_staircase`; five slides for four counts and a picture.

    WHAT HAD TO SURVIVE: the units (these are counts of CELL LINES, which is
    the hinge of the whole last third), the counts at Xie's cut, the two
    ratios, and the reason sensitivity is pinned at 1 -- the cut is a
    fraction of HeLa's own output, so HeLa cannot fail it. That last one is
    assessed, and it is a fact about the convention rather than the markers.

    The staircase figure now carries the argument the derivation used to
    walk: the count can only change where a negative line's own output sits,
    so there are six steps and nothing between them, and the 20% cut sits in
    the widest tread.
    """
    s = d.light()
    d.header(s, "segment 3", "the two numbers everyone quotes")
    d.title(s, "Sensitivity and specificity, counted in lines")
    d.image_centered(s, FIG + "s26_threshold_staircase.png", top=1.56,
                     band=3.30)
    d.rows(s, [
        ("the units", "Counts of LINES, not cells: one positive, six."),
        ("at Xie's cut", "PREDICTED: TP 1, FP 2 (T47D, SKBR3), TN 4, "
                         "FN 0. Specificity 4/6."),
        ("sensitivity is pinned", "A fraction of HeLa's output, so HeLa "
                                  "always clears."),
    ], top=4.89, label_w=2.9, bottom=6.80)
    d.notes(s,
           "Four counts, two ratios, and the units are the whole point.\n "
           "Everything here counts CELL LINES. Not cells. Seven lines, one "
           "positive and six negative, and every number in the last third of "
           "this hour is a count out of those six.\n "
           "At their twenty percent cut: one true positive, two false "
           "positives \u2014 SKBR3 and T47D \u2014 four true negatives, no "
           "false negatives. Specificity four out of six, error rate two out "
           "of six.\n "
           "Now the picture, because it explains why those numbers are so "
           "coarse. The count can only change where one of the negative "
           "lines actually sits. Six lines, so six steps, and nothing "
           "between them. Their cut lands in a tread spanning 0.116 "
           "to 0.381 \u2014 a factor of three, the widest by ratio \u2014 and "
           "anywhere in it the answer "
           "is two. The cut is not finely tuned and it could not be, because "
           "there is nothing to tune.\n "
           "Zero false positives needs a cut above 0.678, most of the way to "
           "HeLa itself.\n "
           "The foot is what they get asked. Sensitivity is one at every cut "
           "we are allowed to set, because we defined the cut as a fraction "
           "of HeLa's own output. That is our convention, not a statement "
           "about the markers.")

def _question(d):
    """The exercise, WITH the table it searches on the same slide.

    Adam's ruling, 23 November 2026: "Sure repeat." The converted matrix was
    on `_level_matrix` four slides back, with HeLa's worked row, the dot plot
    and Xie's Fig. 2A in between, and this slide carried neither the data,
    the product rule, nor the word "margin" -- which is its only scoring
    criterion and is defined on `_hela_row`'s foot. The segment critic's
    verdict was that nobody in the room can start. Repeating the figure costs
    no new art; it is the same PNG.
    """
    s = d.light()
    d.header(s, "segment 4", "whether more markers is always better")
    d.title(s, "Can you always buy specificity with another marker?")
    # THE PANEL KEEPS ITS AUTHORED 4.30. Squeezing it to 3.46 to make room
    # for two rows scaled it to 0.80 and put every cell under the type
    # floor. The intuition and the question are spoken, not printed -- the
    # title already asks the question; what the room cannot work without is
    # the data, the rule and the score, and those are all here.
    d.image_centered(s, FIG + "s26_level_matrix.png", top=1.46, band=4.30)
    d.text(s, "y  =  x(21) \u00d7 x(17-30a) \u00d7 (1\u2212x(141)) \u00d7 "
              "(1\u2212x(142)) \u00d7 (1\u2212x(146a))",
           M, 5.90, 11.4, 0.52, size=22, bold=True, color=TEAL)
    d.foot(s, "Three minutes. Any subset of the five, any cut. The score "
              "is the MARGIN: HeLa's y divided by the largest negative y.")
    d.notes(s,
           "I ask it as a real question and take answers before showing "
           "anything.\n "
           "The intuition is good and it is what I have taught: more "
           "biomarkers, more specificity. What follows does not refute it. "
           "It shows that the criterion we would naturally use to test it "
           "cannot settle it either way.\n "
           "Answers I expect: more markers is better; it depends which ones; "
           "you cannot add markers you do not have a sensor for. All three are "
           "correct.")


def _fig2c(d):
    s = d.light()
    d.header(s, "segment 4", "what the paper reports")
    d.title(s, "Their answer is a prediction, not a measurement")
    d.paper_figure(s, "xie2011_fig2c", 0.60, 1.72, 4.13, 4.05,
                   f"{XIE}, Fig. 2C",
                   "Selectivity against number of markers, one to six.",
                   show_caption=True)
    d.rows(s, [
        ("blue — minimal", "HeLa vs its closest ATLAS type. Monotone one "
                           "to five, 1.02 to 6.61."),
        ("red — average", "Rises, DIPS at three (48.7 to 18.3), then "
                          "recovers to ~166 — the paper's own "
                          "\"about 160-fold\"."),
        ("why that is fine", "At each count they keep the circuit with the "
                             "best WORST ratio. The average is a by-product, "
                             "free to drift."),
        # The title claims prediction-not-measurement and nothing in the
        # projected text carried it -- the evidence sat in the speaker note,
        # which is deck-bar C (a load-bearing move stated, not built).
        ("and where it comes from", "A circuit response function over "
                                    "MicroRNA Atlas profiles. Nothing here "
                                    "was transfected."),
    ], top=1.88, label_w=2.6, left=5.05)
    d.notes(s,
           "Their figure says selectivity rises with marker count, which "
           "supports the intuition — but only the blue series is "
           "monotone, and only out to five.\n "
           "The red series dips at three markers, from about forty-nine to "
           "eighteen. That is real and not noise, and their caption explains "
           "it exactly. At each marker count they generate every subset, "
           "then KEEP the circuit that maximizes the worst ratio, and report "
           "that circuit's average alongside. So the minimal is the thing "
           "being optimized and the average is a by-product of whichever "
           "circuit won. The three-marker circuit that best protects the "
           "worst case happens to have a poor average. Nothing is broken.\n "
           "Say the general form, because we are about to run into it "
           "ourselves: the quantity you optimize is the quantity that "
           "behaves, and everything else is free to move.\n "
           "Which one matters for a therapy? The nearest line. The average is "
           "no comfort if one cell type sits right under the cut.\n "
           "And notice their sentence claims the increase only from one to "
           "five, not to six. There IS a dip at six in the artwork — "
           "6.61 to 6.56 — but it is seven tenths of a percent and "
           "nobody should lean on it as a scientific claim. The reason the "
           "sentence stops where it does is structural and much better: at "
           "five markers they pick the best of six candidate circuits, and "
           "at six markers there is only ONE circuit to pick. The freedom to "
           "choose runs out. They stopped where their own curve stopped "
           "rising, and that is honest phrasing.\n "
           "The caption is the part I want them to hold. Nothing on this "
           "panel was transfected. Xie measured each sensor on its own, wrote a "
           "circuit response function, and ran it over expression profiles "
           "from the MicroRNA Atlas — the cell types profiled there, "
           "none of them carrying the circuit. That is where the five markers "
           "were chosen and where the sixfold prediction against USSC-7d "
           "comes from.\n "
           "The circuit was built in seven lines: HeLa and six controls. "
           "Every measured number in this hour comes from those seven, and "
           "six negatives is what the error bound at the end is computed "
           "over.\n "
           "So the rise on this panel and the 1.475 we built are not rival "
           "estimates of one quantity. One is a prediction over the healthy "
           "cell types profiled in the atlas — the paper never says how "
           "many — and the other is a measurement over seven lines.")


def _search(d):
    """Our search AND the corrected claim on one slide. Was `_search` (a
    figure with no rows) plus `_answer` (rows with no figure), which is two
    halves of one argument on two slides.

    Adam chose COMPRESSED ARGUMENTS over stated results, so none of the
    evidence goes: the grid still shows every subset at every cut, and the
    three ways the intuition fails are still named with their numbers.
    """
    s = d.light()
    d.header(s, "segment 4", "search the choices ourselves")
    d.title(s, "Dropping two of the five improves the margin")
    d.image_centered(s, FIG + "s26_grid_and_subset.png", top=1.58, band=3.38)
    d.rows(s, [
        ("every subset, every cut", "2⁵ − 1 = 31 subsets, all but the "
                                    "empty one. miR-21, miR-17-30a and "
                                    "miR-141 give 1.962x against 1.475x for "
                                    "all five."),
        ("and what you searched", "FP = 0, 1 or 2 on this same panel, "
                                  "depending only on the list of cuts."),
    ], top=5.08, label_w=3.1, bottom=6.95)
    d.notes(s,
           "We searched it ourselves rather than take their curve. "
           "Thirty-one subsets, four cuts, every combination. It ran "
           "instantly.\n "
           "And the raw result does contradict the intuition they just voted "
           "on. Dropping two of the five improves the margin: miR-21, "
           "miR-17-30a and miR-141 give 1.962 against 1.475 for the full "
           "set. At three markers the margin runs from 0.48 to 1.96 "
           "depending only on WHICH three, so the count is not the variable "
           "that matters.\n "
           "Second row is about the search and not the circuit. Whether it "
           "reports zero, one or two false positives on this same panel "
           "depends on the list of cuts we handed it. That answer is a "
           "property of the grid we chose.\n "
           "Do not let them leave with the headline. The next slide is why "
           "we are not keeping it.")


def _search_verdict(d):
    """Adam's ruling, 23 November 2026: retire the search's answer and make
    the retirement the payoff -- "be very clear and plain about the move".

    The mechanism is computed on the matrix the room can see, not asserted.
    Our margin is a MINIMUM over rivals, so it is decided one line at a time.
    T47D is the nearest line both times; its sensor outputs on miR-142(3p)
    and miR-146a are 0.994 and 0.970 against HeLa's 0.849 and 0.854, so each
    of those sensors moves HeLa/T47D by 0.854 and 0.880 -- scored as a cost.
    Meanwhile miR-146a is separating DAOY by a factor of two on the same
    panel, and the criterion gives it nothing. NUMBERS.md 8.3 refuses any
    claim that a marker is redundant; this is how the deck honors that
    without throwing the search away.
    """
    s = d.light()
    d.header(s, "segment 4", "why we are not keeping that answer")
    d.title(s, "Our criterion cannot price a NOT marker")
    d.rows(s, [
        ("the two it drops", "miR-142(3p) and miR-146a — both NOT "
                             "markers."),
        ("why they score badly", "The margin is HeLa against its NEAREST "
                                 "rival, T47D — which carries almost none "
                                 "of either, while HeLa carries some. Each "
                                 "sensor costs HeLa more: ×0.854, ×0.880."),
        ("what they were for", "Rejecting cell types that DO express them. "
                               "miR-146a separates DAOY by two here; Xie "
                               "added miR-142(3p) to cover undifferentiated "
                               "podocytes."),
        ("where the margin went", "1.962 × 0.854 × 0.880 = 1.475."),
        ("the move", "A minimum over rivals is decided by ONE line. A NOT "
                     "marker's value is spread over all the others. So the "
                     "search is exhaustive and still cannot settle it."),
    ], top=1.90, label_w=2.7, bottom=6.72)
    d.foot(s, "A bigger search does not fix this. A different criterion, or "
              "a panel with the cells we are afraid of in it, might.")
    d.notes(s,
           "Now I stop and say plainly why we are not keeping that answer, "
           "because it is the most useful thing in this stretch.\n "
           "The two it throws away are miR-142(3p) and miR-146a, and both "
           "are NOT markers. Work out on the printed matrix why they score "
           "badly — and read these as SENSOR outputs, straight off Fig. "
           "2D, not the converted levels we built HeLa's row from. Our "
           "margin is HeLa against the NEAREST negative line, and "
           "that line is T47D both times. T47D's sensor output on miR-142(3p) "
           "is 0.994 and on miR-146a 0.970 — it has essentially none of "
           "either. HeLa reads 0.849 and 0.854, so HeLa has a little of both. "
           "Multiply those sensors in and HeLa loses more than T47D does: the "
           "ratio moves by 0.854 and 0.880. Each of those markers is scored "
           "as a COST.\n "
           "Then ask what they were actually for. Part of the answer is in "
           "the same table: the line that expresses miR-146a is DAOY, at "
           "0.417, a factor of two below HeLa. miR-146a is doing real "
           "rejection work on this very panel, and our criterion gives it "
           "nothing, because DAOY is not the nearest line.\n "
           "The rest of the answer is in their supplement, and it settles "
           "the argument. They say miR-142(3p) was an especially good "
           "candidate because it is highly expressed in more than half of "
           "all healthy cell types, which increases the robustness of the "
           "profile. They even say they set its knockdown parameter "
           "arbitrarily, because it is used mostly as a robustness marker. "
           "So the author's own stated reason for including it is a job it "
           "does in cell types that are not in our seven. We then score it "
           "on our seven and conclude it is dead weight. That is the whole "
           "failure in one marker.\n "
           "That is the whole move, in one sentence. The margin is a minimum "
           "over rivals, so it is decided by one line at a time — and a "
           "NOT marker's value is spread across all the OTHER lines it "
           "rejects, plus every cell type we never put in a dish. A "
           "criterion that looks at one rival cannot price a part whose job "
           "is spread over the rest.\n "
           "So we are not keeping the answer. Not because the search was too "
           "small — it was exhaustive and it was instant — but "
           "because the quantity we asked it to maximize is not the quantity "
           "we care about.\n "
           "This is the same lesson their Fig. 2C already handed us from the "
           "other side. There they optimized the worst ratio and the average "
           "was free to misbehave. Here we optimized the margin to the "
           "nearest line, and what is free to misbehave is every part whose "
           "job is spread over the other lines. Optimize one summary and "
           "that summary behaves; it also decides which parts look "
           "worthless.\n "
           "And remember how the six negatives were chosen — partly "
           "because the model already predicted they were safe. We are "
           "searching for markers on a panel selected to be easy.")


def _fig3a(d):
    """Xie measured the quantity we just reconstructed. Added 15 Nov 2026.

    The source-fidelity pass found that Fig. 3A's bottom row is the complete
    circuit's measured output in all seven lines -- the same quantity the deck
    builds from Fig. 2D -- and that it was on no slide and in no note. Without
    it the session teaches a reconstruction as the circuit's performance.
    """
    s = d.light()
    d.header(s, "segment 4", "what the circuit actually did")
    d.title(s, "The assembled circuit separates HeLa by five times")
    d.paper_figure(s, "xie2011_fig3a", 0.60, 1.80, 5.65, 3.95,
                   f"{XIE}, Fig. 3A, bottom row",
                   "Complete circuit, output per cell. HeLa is the "
                   "green bar here.",
                   show_caption=True)
    d.rows(s, [
        ("what this is", "Not sensors \u2014 the assembled circuit, "
                         "measured in every line."),
        ("HeLa against the rest", "Nearest is DAOY at 0.202 of HeLa. "
                                  "Everything else at or below 0.09."),
        ("the margin", "4.95\u00d7. No marker alone comes close."),
        ("what we predicted", "1.475\u00d7, from our arithmetic on their "
                              "sensors \u2014 low by a factor of 3.4."),
    ], top=1.95, label_w=2.5, left=6.50, bottom=6.25)
    d.notes(s,
           "We built this number all hour. Xie measured it, and it is "
           "better than ours.\n "
           "Stop on this one. Five sensors, wired into one decision, and "
           "the cell type they were aimed at comes out five times above "
           "the nearest of six others. Nothing on the marker table does "
           "that on its own. This is the thing the hour was built to "
           "reach.\n "
           "This is the complete circuit in each of the seven lines, output "
           "normalized to that line's own upper bound \u2014 the same quantity we "
           "computed, measured instead of predicted.\n "
           "HeLa is 1. DAOY is 0.202. SH-SY5Y and T47D are 0.088. HEK293 is "
           "0.009. MCF-7 and SKBR3 do not clear the baseline on the printed "
           "panel at all.\n "
           "So the measured margin is 4.95 times, and ours was 1.475. We are "
           "out by a factor of three and a bit, and in the direction that "
           "makes our argument look better than it is.\n "
           "The next slide is where that gap comes from.")


def _measured(d):
    """The model-against-measurement reconciliation, and why they differ.

    REPLACES the Gam composition slide of 14-15 November. That slide imported
    Gam's antagonism into a composition Xie had measured himself and reported
    in the opposite direction (fig. S5B), and asserted that the two HeLa-high
    modules multiply where Xie reports them as additive (fig. S5D). Gam stays
    as the contrasting general result whose activity regime does not match.
    """
    s = d.light()
    d.header(s, "segment 4", "where the gap comes from")
    d.title(s, "Our model names the wrong lines")
    d.image_centered(s, FIG + "s26_model_vs_measured.png", top=1.56,
                     band=3.15)
    d.rows(s, [
        ("our model", "Product of five terms from Fig. 2D."),
        ("where it breaks", "The three NOTs repress MORE than the product "
                            "of their parts. The two HIGHs Xie report as "
                            "ADDITIVE \u2014 we multiplied them."),
        ("one cause is ours", "We multiply the two HIGHs. Xie add them "
                              "inside a threshold."),
    ], top=4.84, label_w=2.7, bottom=6.50)
    d.foot(s, "Same 3' UTR, opposite signs: Xie measures synergy, Gam "
              "antagonism. Xie fig. S5B/S5D; Gam, Babb & Weiss, Nat. "
              "Commun. 9:2430 (2018).")
    d.notes(s,
           "The gap is not noise and it is not a scaling constant. Look at "
           "which lines move.\n "
           "Our model's nearest negative is T47D. Measured, T47D is 0.088 and "
           "the nearest line is DAOY, which our model ranked fourth. Our "
           "model puts T47D and SKBR3 above the cut; measured, SKBR3 is on "
           "the floor and T47D is mid-pack at 0.088 \u2014 neither is near "
           "the cut.\n "
           "So the model is not pessimistic by a factor. It names the wrong "
           "lines. A specificity claim read off single-sensor data is not "
           "available from the built circuit.\n "
           "Xie says why, twice, and both are failures of independence in "
           "opposite directions. The three HeLa-low sensors share one 3' UTR, "
           "and he measured their combined effect as stronger than the "
           "product of the individual activities. The two HeLa-high sensors "
           "act through separate regulatory steps, and he reports the "
           "all-high circuits as behaving additively rather than "
           "multiplicatively.\n "
           "Gam measured the same 3' UTR arrangement in a different system "
           "and found the opposite \u2014 three target sets behaving like the "
           "strongest one alone. Different cells, different sensors, and the "
           "activity regime is not the same. That is the reading lesson: a "
           "composition rule is a measurement in a system, not a law, and the "
           "system that settles it here is the one the circuit was built in.\n "
           "Plainly: the two false positives we counted at the "
           "20 percent cut were our model's, not the circuit's, and they are "
           "an artifact of assuming independence.\n "
           "This is also why the problem set has you compute the product. "
           "Building the model is how you find out it is wrong.")


# --------------------------------- segment 5 · put them in the same dish ---
def _killing_alone(d):
    """Fig. 3C -- where the 0.145 comes from.

    The first build ran the killing derivation off a number the room never
    saw. The manifest declared Fig. 3C used in this session and no slide
    showed it, which is the defect of quoting a figure you do not put up.
    """
    s = d.light()
    d.header(s, "segment 5", "the two lines they could test")
    d.title(s, "Killing, measured one line at a time")
    d.paper_figure(s, "xie2011_fig3c", 0.60, 1.78, 6.9, 3.93,
                   f"{XIE}, Fig. 3C",
                   "Left: % AmCyan⁺. Right: killing efficiency, rel. u. "
                   "Their colours: HeLa green, HEK293 red.",
                   show_caption=True)
    d.rows(s, [
        ("which lines", "HeLa and HEK293 only. The other five were "
                        "never tested for killing."),
        ("HeLa", "Killed, as designed."),
        ("HEK293", "0.145 \u2014 mostly spared."),
        ("the N", "One positive line, ONE negative."),
    ], top=2.15, label_w=2.2, left=7.75, bottom=6.20)
    d.notes(s,
           "This is the characterization that would go in a report: every line "
           "on its own, scored through their printed formula.\n "
           "HeLa is killed. HEK293 scores 0.145 — largely spared. On this "
           "evidence the circuit works.\n "
           "Every number in the hour up to here comes from experiments shaped "
           "like this one. What follows is what happens when the two "
           "cell types are not in separate wells.")


def _mixture_design(d):
    s = d.light()
    d.header(s, "segment 5", "the experiment that matters")
    d.title(s, "Two cell lines, one dish")
    d.paper_figure(s, "xie2011_fig4b", 0.95, 1.72, 3.96, 4.05,
                   f"{XIE}, Fig. 4B",
                   "Counted by marker. Here HeLa is amber, HEK293 "
                   "blue.",
                   show_caption=True)
    d.rows(s, [
        ("what changes", "Everything so far was one cell line in one well. "
                         "Here the target and the off-target line are in the "
                         "same dish, sharing medium and delivery."),
        ("the question", "Does the off-target line die at the rate the "
                         "one-at-a-time measurements predicted?"),
    ], top=2.20, label_w=2.4, left=5.55)
    d.notes(s,
           "Every number up to here came from a cell line measured on its "
           "own. A patient is not that.\n "
           "In this experiment the two lines are mixed before delivery, so "
           "they share the medium and the transfection.\n "
           "I ask for a show of hands on higher, lower or the same before "
           "turning the slide. Most say the same.")


def _killing(d):
    """The 2.5x AND everything it cannot settle, on one slide. Was a
    four-step derivation plus `_guards`.

    I did NOT take the killing run down to two slides as first proposed,
    because the only way to reach two was to drop `_mixture_design`, and
    that is a release -- one of three moments in this hour where the room
    predicts before being told. Seven slides become three instead: the
    one-at-a-time panel, the release, and this.

    Adam chose compressed arguments over stated results, so the arithmetic
    stays visible and so do all three confounds. The slide must not let the
    2.5x read as a measurement of bystander killing: the two experiments
    differ in dose, reporter and density, and the paper's own error bar does
    not separate 0.145 from 0.360.
    """
    s = d.light()
    d.header(s, "segment 5", "scoring the killing")
    d.title(s, "One line at a time looks optimistic by 2.5 times")
    d.text(s, "KE  =  (no-death  \u2212  circuit)  /  (no-death  \u2212  "
              "all-low hBax)",
           M, 1.95, 11.4, 0.52, size=22, bold=True, color=TEAL)
    d.text(s, "HEK293 alone:  0.145            in the mixture:  "
              "(1906 \u2212 1276) / (1906 \u2212 158)  =  0.360"
              "            ratio  2.48",
           M, 2.62, 11.4, 0.52, size=20, color=INK)
    d.rows(s, [
        ("what it might be", "Xie name high CAGop activity in HEK293. "
                             "Bystander effects, shared medium, leaky "
                             "delivery \u2014 nothing separates them."),
        ("three confounds", "More than mixing differs: 80 ng of hBax "
                            "against 50, a PERCENT of AmCyan+ against a "
                            "COUNT of DsRed+, and cell density. Two of the "
                            "three push 0.360 down, so 2.5\u00d7 is a floor."),
        ("a coincidence", "33.1% of HEK293 killed in the mixture; the "
                          "MODEL's false-positive rate at that cut is 33.3%. "
                          "Different quantities \u2014 the agreement is "
                          "an accident."),
    ], top=3.45, label_w=2.7, bottom=6.35)
    d.foot(s, "Xie's formula, our application: they define KE on Fig. 3C "
              "percentages and report none for the mixture. Fig. 3C's SD on "
              "0.145 is 0.267 — 0.81 of one SD from 0.360.")
    d.notes(s,
           "Their formula. Our application of it, and I say so: Xie define "
           "killing efficiency on the PERCENTAGE of AmCyan-positive cells in "
           "Fig. 3C, and they report no killing efficiency at all for the "
           "mixture. What we are feeding it are absolute counts of "
           "DsRed-positive cells out of Fig. 4B. Different survival marker, "
           "different unit, and a count carries transfection efficiency and "
           "growth that a within-sample percentage divides out.\n "
           "So sign the confounds rather than just listing them. Less hBax "
           "in the mixture — fifty nanograms against eighty — "
           "should kill LESS, and the mixture killed more, so that one works "
           "against the effect we are reporting. The density change works "
           "the same way. Both make 2.5 a floor. The reporter change is the "
           "one I cannot sign, and it is the one that matters, because it is "
           "not a change of magnitude — it is a change of quantity.\n "
           "Killing efficiency is scored against two controls: no killer at "
           "all, and hBax put under the low sites so it fires everywhere. "
           "HEK293 on its own came out at 0.145, which is the panel we just "
           "looked at.\n "
           "In the mixture the same cell type scores 0.360. That is two and "
           "a half times worse, and the target line barely moves \u2014 "
           "0.915 to 0.930. So measuring one line at a time flattered the "
           "circuit.\n "
           "Now the part that matters more than the number. We cannot say "
           "WHY. Xie names one candidate, high CAGop activity in HEK293. "
           "Bystander killing, shared medium and delivery that crosses "
           "between cell types would all look the same here.\n "
           "And the two experiments are not otherwise matched: eighty "
           "nanograms of hBax against fifty, a different reporter read, and "
           "different density. Any of those three moves a killing score.\n "
           "The coincidence is worth pre-empting because somebody always "
           "spots it. Thirty-three point one percent of HEK293 died in the "
           "mixture; our false-positive rate at the twenty percent cut is "
           "thirty-three point three. Those are different quantities "
           "measured in different units, and the agreement is an accident.\n "
           "Last line is the honest one. Their own error bar on 0.145 is "
           "0.267. The gap to 0.360 is less than one standard deviation, so "
           "the paper's statistics do not separate the two numbers at all.")

def _floor(d):
    d.derivation(
        None, "segment 5", "what six lines can establish",
        "Zero false positives is not a rate of zero",
        [
            ("six lines cannot resolve it",
             "smallest nonzero rate = 1/N_{neg} = 1/6 = 0.167",
             "a reported 0 is below resolution, not a measured zero"),
            ("define the rate per LINE",
             "φ = P(a negative LINE is called positive)",
             "per line, because that is the unit we counted"),
            ("bound it, if independent",
             "(1 − φ)^{6} ≥ 0.05  →  1−φ ≥ 0.05^{1/6} = 0.607  →  φ ≤ 0.393",
             "0.05: every φ that could still give a clean six"),
            ("allow one, then two",
             "P(≤ 1) = (1−φ)^{6} + 6φ(1−φ)^{5} ≥ 0.05",
             "6 = ways one of six is the bad line; solved numerically. Add "
             "15φ²(1−φ)⁴, ways two of six, for φ ≤ 0.729"),
        ],
        closing="Measured: 39% per LINE, or 58% with one FP. Our model's two FPs would give 73%.",
        note="This is the second of the two failures I promised in the first "
             "five minutes, and it is the one that generalizes.\n "
             "Six negative lines can express seven rates: 0, 1/6, 2/6 and so "
             "on. There is nothing between zero and 0.167, so a reported zero "
             "means below resolution.\n "
             "Say the unit out loud before the algebra, because the whole "
             "last third turns on it. Phi is the probability that one "
             "negative LINE gets called positive. Per line. That is the unit "
             "we counted, so it is the unit the bound is in. It is not a "
             "per-cell rate yet, and turning it into one is the step the "
             "closing slide makes on purpose.\n "
             "The bound: if the true per-line rate were phi, the chance all "
             "six lines come back clean is one minus phi, to the sixth. Set "
             "that at 0.05 and solve — phi is 0.393.\n "
             "So a clean panel of six lines is consistent with a true rate of "
             "nearly forty percent. This has nothing to do with the circuit. "
             "It is how many lines we tested.\n "
             "The last step is the one the rest of the hour uses, and it is "
             "worth writing rather than asserting. To allow one false "
             "positive, add the chance of seeing exactly one to the chance of "
             "seeing none: one minus phi to the sixth, plus six phi times one "
             "minus phi to the fifth. Set that at 0.05 and phi is 0.582. Add "
             "the exactly-two term, fifteen phi squared times one minus phi "
             "to the fourth, and it is 0.729.\n "
             "Now which of the three is OURS, because they come from "
             "different tables and the difference is the point. On the "
             "MEASURED panel the count is none or one, so the measurement "
             "gives 0.393 to 0.582, and that range is what closes the "
             "session. The 0.729 belongs to the MODEL: predicted output at "
             "Xie's twenty percent cut puts two negative lines over the line, "
             "T47D and SKBR3. We keep it because it is the number their own "
             "reported cut implies on their own predicted table — and "
             "because the conclusion does not care which of the three is "
             "right. All three are upper bounds on a rate nobody has "
             "measured directly.")


def _cross_check(d):
    """CUT on 15 November, second on DESIGN.md §8's cut order, to pay for the
    translation block. Kept in the source because it is the first thing to
    restore if the session comes in short: its lesson is that inside Fig. 4A
    alone a normalization choice moves the answer by a factor of two. That
    sentence now rides in `_output_vs_outcome`'s note. If this is restored,
    put `xie2011_fig4a` back to `used_in: ["s26"]` in paper_figures.yaml.
    """
    s = d.light()
    d.header(s, "segment 5", "a second estimate")
    d.title(s, "The reporter version agrees, and that is informative")
    d.paper_figure(s, "xie2011_fig4a", 0.60, 1.72, 4.4, 4.05,
                   f"{XIE}, Fig. 4A",
                   "The same mixture, read by reporter instead of killing.",
                   show_caption=True)
    d.rows(s, [
        ("what it gives", "A second, independent estimate of how much the "
                          "off-target line is spared — from a different "
                          "readout on the same design."),
        ("and a warning", "Inside Fig. 4A alone, choosing a different "
                          "normalizing control moves the answer by a factor "
                          "of two. The number is not robust to a choice "
                          "nobody announces."),
    ], top=2.25, label_w=2.3, left=5.35)
    d.notes(s,
           "A second readout on the same design, and broadly it agrees, which "
           "is reassuring.\n "
           "The warning is the useful part. Within this one panel, which "
           "control you divide by changes the answer by a factor of two. "
           "Nobody reports that choice, in this paper or most others.\n "
           "So when two estimates agree, ask what both of them had to assume.")


# ------------------------------ segment 6 · the budget, in the wrong units ---
def _output_vs_outcome(d):
    s = d.light()
    d.header(s, "segment 6", "which readout the specification was written on")
    d.title(s, "Written on the output, paid on the outcome")
    d.image_centered(s, FIG + "s26_output_vs_outcome.png", top=1.78, band=3.90)
    d.foot(s, "Xie Figs. 4A and 4B, digitized. 0.125 of the output range "
              "against 0.360 of the killing range — different normalizers.")
    d.notes(s,
           "The reporter says the off-target line is held to 0.125 of the "
           "output range. The killer says that same line still takes 0.360 of "
           "the achievable killing.\n "
           "An engineer who writes a specification against the reporter — "
           "which is what you can measure cheaply, and what every "
           "characterization in this hour used — is writing it in a currency "
           "the therapy does not pay in.\n "
           "I say the caveat out loud because it is on the slide: these two "
           "fractions have different normalizers, each defined by its own "
           "controls. So 2.88 is a comparison of two normalized quantities, "
           "not a ratio of one thing to itself. We inferred it; the paper "
           "does not state it.\n "
           "And their Fig. 4A, which reads the same mixture with a reporter "
           "instead of killing, broadly agrees — but inside that one panel, "
           "which control you normalize to moves the answer by a factor of "
           "two. When two estimates agree, ask what both had to assume.")


def _principles(d):
    """The transferable rules, stated as rules. Adam, 22 November: the back
    half "seems unclear... Something about the language makes it hard to
    understand", and across the review, that the deck steps through very
    little in the way of DESIGN PRINCIPLES AND TESTS.

    The diagnosis that produced this slide: the front half states its
    principles on the slides themselves -- a truth table is a contract, the
    medium only subtracts, a wired-OR of vetoes is an AND of negated
    literals -- and the back half states none. It performs the analysis and
    leaves the rule implicit in the work, so a student leaves knowing what
    Xie's circuit did and with nothing to apply.

    SIX rules, and not one of them is a fact about this circuit. The first
    is the achievement stated as a rule and it leads deliberately: Adam's
    ruling of 23 November 2026 is that "the achievement is the point and
    should be celebrated throughout", and a transfer list that opened on
    three design rules and closed on two limits was read, correctly, as a
    list of things that went wrong. Four are the engineering thesis, two
    the epistemic one. The cold-start rule no longer carries "and neither
    was measured" -- the rule is the ratio, and the grievance was riding
    on it. `_ledger` still closes
    the board-slide loop just before this, because that list is about what
    WE chose today; this one is about what holds next time.
    """
    s = d.light()
    d.header(s, "segment 6", "what transfers")
    d.title(s, "What transfers to the next circuit")
    d.rows(s, [
        ("a combination can beat every part", "No single marker separates "
                                              "HeLa. The assembled "
                                              "circuit separates it by "
                                              "4.95\u00d7 \u2014 our product model "
                                              "said 1.475\u00d7."),
        ("the medium picks the cheap half", "Where parts only subtract, a "
                                            "wired-OR of vetoes IS an AND "
                                            "of negated literals."),
        ("a contract says nothing about the way there", "A truth table "
                                                        "fixes the "
                                                        "settled state, "
                                                        "not the route."),
        ("size a cold start before you build it", "glitch / intended  =  "
                                                  "window / lifetime. Both "
                                                  "hours, so order one."),
        ("specificity belongs to a panel", "N negative lines cannot "
                                           "resolve an error rate finer "
                                           "than 1/N."),
        ("output is not outcome", "A reporter tells you what was made. It "
                                  "does not tell you what died."),
    ], top=1.95, label_w=3.6, bottom=6.60)
    d.notes(s,
           "Six rules, and none of them is about Xie's circuit. This is "
           "what I want them to leave with.\n "
           "First, and the one I most want them to take: no single "
           "marker separates HeLa from these seven lines, and the "
           "assembled circuit separates it by nearly five. That is why "
           "you build a classifier instead of hunting a better single "
           "marker.\n "
           "Second is the synthesis argument in a line. When your "
           "parts only subtract, vetoes are nearly free \u2014 more sites "
           "on the same molecule \u2014 and a wired-OR of vetoes is already "
           "an AND of negated literals. The literals that cost are the plain "
           "ones, because each needs its own inversion chain.\n "
           "Third: a truth table is a statement about where you end up. It "
           "is silent about the route, and the route is where this circuit "
           "fails.\n "
           "Fourth is the one I would most like them to use. You can size a "
           "cold-start hazard before you build anything: the fraction of a "
           "lethal dose a bystander receives is the brake's build time over "
           "the output's lifetime, and the promoter strength cancels.\n "
           "Fifth and sixth are the measurement half. A specificity number "
           "is a claim about the panel it was measured on, and six negative "
           "lines cannot resolve a rate finer than one in six \u2014 which "
           "is why zero errors is not a rate of zero. And a reporter "
           "readout is not a killing rate.\n "
           "Those last two are why a circuit three times more selective "
           "than ours lands in the same place: what bounds the rate is "
           "the size of the panel, not the quality of the device.")


def _delivery(d):
    """The hole the first build had: how does any of this get into a cell?

    Xie transfected plasmids into cells in a dish. Every number in this hour
    assumes the circuit is already inside. A therapy has to carry it, and the
    carrier is a design choice with its own constraints -- which is the half
    of the prior-years treatment this session was missing.
    """
    s = d.light()
    d.header(s, "segment 7", "out of the dish")
    d.title(s, "Everything so far has been cells in a well")
    d.rows(s, [
        ("where we are", "Seven cell lines, one at a time, then two in a "
                         "dish. No tissue, no immune system, no delivery."),
        ("what Xie did", "Co-transfected six DNAs into cells already in "
                         "front of them — five circuit plasmids plus a "
                         "transfection marker."),
        ("what a therapy needs", "A carrier that reaches the tumor, holds "
                                 "the whole circuit, and expresses it. "
                                 "Payload size and TROPISM — which cell "
                                 "types it can infect — are now design "
                                 "constraints."),
        ("the vector that got there", "Engineered herpes simplex virus — "
                                      "broad tropism, a large payload, and "
                                      "an "
                                      "approved oncolytic product already "
                                      "built on it: a virus engineered to "
                                      "replicate in and lyse tumor cells."),
        ("and it changes the unit", "A delivered dose is a vector dose, "
                                    "with its own efficiency and "
                                    "biodistribution \u2014 not a cell count "
                                    "we get to choose."),
    ], top=2.05, label_w=2.6)
    d.notes(s,
           "This is the turn. Everything to this point is cells in a well, and "
           "I say so plainly — no tissue, no immune system, no delivery.\n "
           "We have spent the hour on the decision and said nothing about how "
           "the decision gets into a cell. That is the gap between this paper "
           "and a therapy.\n "
           "Xie co-transfected six DNAs into cultured cells — five "
           "plasmids of circuit and an AmCyan transfection and survival "
           "marker. Nothing about "
           "that is deliverable.\n "
           "The vector that carried this idea furthest is engineered herpes "
           "simplex virus: it takes a large payload, it infects broadly, and "
           "there is already an approved oncolytic HSV product, so the "
           "regulatory path exists.\n "
           "And it makes the last row honest. Whatever rate we could not "
           "bound gets applied to a delivered dose \u2014 a quantity set by "
           "the vector, not by us.")


def _architecture_fix(d):
    """What the field did about the problem this hour just posed.

    The session's lesson is that six cell lines cannot verify the error rate.
    The engineering answer was not a better measurement -- it was an
    architecture where a wrong call does not amplify.
    """
    s = d.light()
    d.header(s, "segment 7", "what was done about it")
    d.title(s, "Make the error fail to amplify")
    d.rows(s, [
        ("the problem we found", "A wrong call kills a cell \u2014 and a panel "
                                 "of seven lines cannot say how often. We "
                                 "put a number on that at the end."),
        ("the move", "Put the marker sensing on genes the VIRUS needs in "
                     "order to replicate, rather than on a killing gene."),
        ("what changes", "Not the error RATE — the error's COST. The "
                         "sensor still leaks; the leak now costs burst size "
                         "— the progeny one infected cell releases — "
                         "instead of a cell."),
        ("why it stops there", "In the right cell the vector amplifies and "
                               "spreads. In the wrong one it is a dead end "
                               "that goes no further."),
    ], top=2.05, label_w=2.9)
    d.sources(s, [("Kitada et al., Science 359:eaad1067 (2018) — review",
                   "programming therapeutic function from biomarkers"),
                  ("Mol. Ther. Oncolytics 19:214 (2020)",
                   "target cassettes in essential viral genes")])
    d.notes(s,
           "The hour leaves a question open and the field has an answer to "
           "it, so I give it.\n "
           "We could not verify the error rate. The engineering response was "
           "not a better assay — it was to change what an error DOES. "
           "Put the microRNA target sites in a gene the virus needs in order "
           "to replicate. Now a wrong call gives a blocked infection that "
           "goes nowhere, instead of a lysed cell whose progeny go on to "
           "infect more.\n "
           "Say the limit of that plainly, because the hour has earned it. "
           "The per-cell error rate did not improve. Nothing about moving the "
           "target sites makes a sensor tighter, and we have spent the "
           "session establishing that these sensors leak — a third of "
           "the HEK293 cells died in the mixture. What changes is the price "
           "of a leak. Partial repression of an essential viral gene gives "
           "you FEWER progeny, not zero. So this is not a fix. It is a change "
           "of failure mode, from one that compounds to one that does not, "
           "and that is a legitimate design response to a quantity you cannot "
           "measure.\n "
           "On the citations: the Kitada paper is a review, so take it as the "
           "statement that this class of design exists, not as the primary "
           "measurement. The 2020 paper is where the target cassettes in "
           "essential genes are.")


def _mouse_design(d):
    """The in vivo experiment, with the circuit stated on the slide.

    Unpublished Weiss-lab data, used with permission (Adam, 15 Nov 2026:
    Ron Weiss has approved its release in bCourses across multiple years).
    Searched the same day for a publication and found none, so the slide
    says it is preliminary -- which the hour has earned the right to say.
    """
    s = d.light()
    d.header(s, "segment 7", "the same architecture, in an animal")
    d.title(s, "Five groups, five mice each, twenty days")
    d.paper_figure(s, "weiss_invivo_design", 6.30, 1.95, 5.45, 3.40,
                   "Weiss lab, MIT \u2014 unpublished, used with permission",
                   "4T1 breast tumors, engineered HSV-1 injected into the "
                   "tumor.",
                   show_caption=True)
    d.rows(s, [
        ("the circuit", "high miR-21 AND low miR-122a, miR-138, miR-199a "
                        "\u2014 one HIGH and three NOT. miR-21 carries over "
                        "from Xie's circuit."),
        ("the host", "An immunocompetent mouse with its own tumor."),
    ], top=2.05, label_w=1.5, right=6.05, bottom=6.30)
    d.notes(s,
           "This is the same architecture, three cell lines deeper into "
           "reality. One high marker and three low ones, and miR-21 is in "
           "both — the marker we spent the hour on.\n "
           "Two things have changed. The payload is IL-12, so the circuit "
           "gates an immune signal rather than killing the cell directly. "
           "And the host is an immunocompetent mouse carrying its own tumor, "
           "so there is an immune system in the experiment for the first "
           "time today.\n "
           "Five groups: no treatment, a virus that cannot replicate, one "
           "that replicates everywhere, one whose replication the classifier "
           "controls, and that last one plus the therapy.\n "
           "This is unpublished and I say so. We are looking at what evidence "
           "looks like before it is a paper.")


def _mouse_survival(d):
    """The survival curve, and then the n = 5 problem, which is ours."""
    s = d.light()
    d.header(s, "segment 7", "does it matter")
    d.title(s, "Gating replication is what keeps them alive")
    d.paper_figure(s, "weiss_invivo_survival", 2.15, 1.70, 7.15, 2.80,
                   "Weiss lab, MIT \u2014 unpublished, used with permission",
                   "Percent survival to day 20, five groups of five.",
                   show_caption=True)
    d.rows(s, [
        ("day 18", "Gated groups 100%. Constitutive 40%, untreated 0."),
        ("day 20", "Gating alone 80%. Gating PLUS IL-12 40% — worst "
                   "of the two gated arms."),
    ], top=5.34, label_w=2.0, bottom=6.78)
    d.foot(s, "Five mice: one death is 20 points. Even five survivors "
              "would allow a 45% death rate. We do that arithmetic "
              "properly at the end of the hour.")
    d.notes(s,
           "The comparison that matters is constitutive against conditional. "
           "Same virus, same payload; the only difference is whether the "
           "classifier controls replication. At day 18 that difference is "
           "100 percent against 40.\n "
           "So the classifier is not a refinement here. It is what makes the "
           "thing survivable at all.\n "
           "Now read the last two days, because the figure runs to twenty and "
           "the good news is a day-18 reading. Both gated groups come down "
           "after day 18. Gating alone ends at eighty. Gating plus the IL-12 "
           "payload ends at FORTY — half of gating alone, and the only "
           "arm of the five that carries a therapeutic gene at all.\n "
           "I am not going to over-read that. At five mice per group it is "
           "three deaths against one, and the honest statement is that this "
           "experiment cannot separate them. But I say it out loud, because "
           "the alternative is quoting the one timepoint where the answer "
           "looks best, which is exactly the move we spent the hour learning "
           "to catch.\n "
           "Then the arithmetic, which is ours. Five mice means one death is "
           "twenty points. And run the bound we get to at the end of the "
           "hour: even if all five had survived, one minus 0.05 to the one "
           "fifth allows a death rate of forty-five percent. Fewer "
           "denominators, weaker bound \u2014 and I will put that next to the "
           "cell-panel number when we build it.\n "
           "That is not a criticism of the experiment — it is what a "
           "preliminary result is. The question to carry out of here is what "
           "it would take to know.")


def _clinic(d):
    """T-VEC: move 6's mismatch, at the only scale that counts.

    Facts verified 23 November 2026 against the OPTiM reports: Andtbacka et
    al., J Clin Oncol 33:2780-2788 (2015). DRR is defined there as an
    objective response beginning within the first 12 months and lasting
    continuously at least 6 months; the comparator was subcutaneous GM-CSF,
    an active drug, not placebo; 436 patients in the ITT population (295
    T-VEC, 141 GM-CSF); DRR 16.3% against 2.1%. Median OS 23.3 against 18.9
    months, HR 0.79 (95% CI 0.62-1.00), p = 0.051 -- which is the sharper
    version of "no demonstrated survival benefit": it missed.
    """
    s = d.light()
    d.header(s, "segment 7", "the same mismatch, in the clinic")
    d.title(s, "One endpoint hit, the other missed")
    d.rows(s, [
        ("approved", "Talimogene laherparepvec, October 2015 \u2014 the first "
                     "oncolytic virus therapy approved in the US, for "
                     "melanoma in skin and lymph nodes."),
        ("the endpoint it hit", "Durable response: an objective response "
                                "starting within 12 months and lasting \u2265 6 "
                                "months. 16.3% against 2.1% on GM-CSF \u2014 an "
                                "active drug, not placebo \u2014 in 436 "
                                "patients."),
        ("the one it missed", "Median overall survival 23.3 months against "
                              "18.9. HR 0.79, p = 0.051."),
        ("output, not outcome", "Durable response is the output. Survival is "
                                "the outcome."),
    ], top=2.00, label_w=2.9, bottom=6.40)
    d.sources(s, [("Andtbacka et al., J. Clin. Oncol. 33:2780 (2015)",
                   "the OPTiM phase III trial")])
    d.notes(s,
           "Same structure as the output-and-outcome slide, at the scale that "
           "decides whether any of this matters.\n "
           "Read the endpoint before the number, because the endpoint is the "
           "argument. Durable response rate is an objective response that "
           "begins inside the first year and then holds for at least six "
           "months. That is a real clinical quantity and it is not survival.\n "
           "On that endpoint the drug won clearly: 16.3 percent against 2.1. "
           "And notice what it won against — GM-CSF, which is itself an "
           "active drug, not a placebo. That makes the comparison harder, not "
           "easier, so the result is stronger than it first looks.\n "
           "Then survival. Median 23.3 months against 18.9, hazard ratio "
           "0.79, p equals 0.051. I want the number rather than the phrase, "
           "because 0.051 is not 'no effect' — it is a trial that did "
           "not establish one. The confidence interval runs to exactly 1.00. "
           "Somebody will ask whether that is a real difference, and the "
           "honest answer is that this trial cannot say.\n "
           "So: it hit the endpoint it was powered on and missed the one a "
           "patient asks about. Durable response is the output. Survival is "
           "the outcome. That is the same gap we met in the dish, and it does "
           "not close by itself at any scale.")



def _ledger(d):
    """Closing the loop opened on the board slide.

    That slide tells the room "we keep this list and check it at the end of
    the hour", and until 15 November 2026 nothing did -- the close only
    referred to it in a speaker note.
    """
    s = d.light()
    d.header(s, "segment 6", "the list from the start of the hour")
    d.title(s, "What each choice bought")
    d.rows(s, [
        ("which markers", "On our model the best three beat all five, "
                          "1.962\u00d7 against 1.475\u00d7."),
        ("how many markers", "Nothing on its own. At three the margin runs "
                             "0.48 to 1.96."),
        ("the cut", "Moves the false-positive count on a fixed panel, "
                    "without touching any biology."),
        ("what the output does", "The output stayed under Xie's 20% cut. "
                                 "The killing did not follow \u2014 the two "
                                 "readouts differ by 2.88\u00d7."),
        ("the delivered dose", "Multiplies the per-CELL rate \u2014 the one "
                               "we could not bound."),
    ], top=2.00, label_w=3.0)
    d.foot(s, "Not ours: the marker levels, the seven lines anyone has "
              "measured, and how the sensors interact once they share a "
              "transcript. The promoter IS ours.")
    d.notes(s,
           "The list we built at the start, marked up.\n "
           "Five things were ours to pick and every one moved a number "
           "today. Which markers moved the margin most \u2014 on our model the "
           "best three beat all five. The measured circuit separates HeLa by "
           "4.95 and ranks the lines differently again. "
           "How many, on its own, bought nothing: the spread at a fixed "
           "count is wider than anything the count explains.\n "
           "The cut moves the false-positive count without touching any "
           "biology — on our model it moved it from two to zero. The output "
           "did what we asked and the killing did not follow. The dose "
           "multiplies whatever rate we failed to bound.\n "
           "The foot is the other half. The marker levels belong to the "
           "cells. The panel is whatever anyone has measured, and six "
           "negative lines sets the resolution floor.\n "
           "But the promoter is ours, and Xie names it: the off-target "
           "killing is in part high CAGop activity in HEK293 relative to "
           "HeLa, which a promoter with more uniform activity across cell "
           "types would reduce. A design choice sitting inside what looked "
           "like biology.")


def _close(d):
    s = d.light()
    d.header(s, "segment 7", "what we still cannot say")
    d.title(s, "Six lines bound the rate, not the circuit")
    d.rows(s, [
        ("the substitution", "We bounded a per-LINE rate. We need a "
                             "per-CELL one. That swap is a modeling leap "
                             "nobody states."),
        ("at Xie's cut", "DAOY sits ON the cut \u2014 one false positive in "
                         "six lines, or none."),
        ("the bound", "\u03c6 \u2264 0.393 if DAOY is clean, \u03c6 \u2264 0.582 if not. "
                      "Upper either way, no lower bound."),
        ("not a safe one", "The sixth power treats the six as independent "
                           "and equally risky. They were picked partly "
                           "BECAUSE the model called them safe \u2014 so the "
                           "real bound is HIGHER."),
        ("a better circuit?", "4.95\u00d7 lands in the same place. What bounds "
                              "us is the panel."),
        ("what would settle it", "Not a bigger panel. The animal and the "
                                 "trial data."),
    ], top=2.05, label_w=2.7)
    # THE DOSE PROJECTION IS CUT, ADAM'S RULING 23 NOVEMBER 2026: "I agree to
    # cut the projection -- do not overextend our critique." What stood here
    # multiplied our bound by 10^9 to produce 3.9-5.8 x 10^8 unintended
    # deaths, and closed on "misses it by eight orders of magnitude on day
    # one". Xie never claimed a false-positive rate: we constructed the claim,
    # bounded it, and then priced it clinically. The arithmetic was right and
    # the target was ours. The bound stays, because the 1/N argument is real
    # and it is the best thing in the hour; the verdict goes.
    d.foot(s, "The circuit does what it was built to do. What no panel of "
              "seven lines can tell us is how often it does it to the "
              "wrong cell.")
    d.notes(s,

           "This is the last thing I want to leave you with, and it is "
           "about what we can and cannot claim, not about whether the "
           "circuit is any good. It is good. It does what it was built to "
           "do, in a dish and in an animal.\n "
           "The substitution in the first row is the one everything rests "
           "on and nobody announces. We counted CELL LINES. A rate per "
           "line and a rate per cell are different objects, and stepping "
           "from one to the other is a modeling decision, not arithmetic. "
           "I want them to see the step, because they will make it "
           "themselves in the project.\n "
           "On the measured panel DAOY lands on Xie's cut, so the count is "
           "one false positive or none and nothing in the figure says "
           "which. Six lines bound the per-LINE rate at 0.393 if none, "
           "0.582 if one. Both of those are UPPER bounds. We have no lower "
           "bound at all \u2014 the rate could be zero. That is worth saying "
           "plainly, because a bound is not an estimate, and I do not want "
           "anyone leaving here thinking we measured a failure rate.\n "
           "Then the row that matters most. A better circuit does not fix "
           "this. The measured circuit is three times more selective than "
           "our model said, and it lands in exactly the same place, "
           "because what is doing the bounding is the SIZE OF THE PANEL "
           "and not the quality of the device. Six lines is six lines.\n "
           "So what would settle it? Not a bigger panel \u2014 resolving one "
           "in a million would take a million negative lines, and nobody "
           "is going to culture those. It takes a different kind of "
           "evidence, and that is what the animal work and the trial "
           "data are for. That is why the move out of the dish is not an "
           "afterthought here. It is the only instrument that can see "
           "what the panel cannot.\n "
           "Leave it there. The design is a real achievement and the open "
           "question is a real question, and the two sit together "
           "comfortably.")


def _reading(d):
    s = d.light()
    d.header(s, "close", "for next time")
    d.title(s, "We searched 124 designs. The space is far bigger.")
    d.rows(s, [
        ("what we searched", "31 subsets × 4 thresholds = 124 designs. "
                             "That took no time at all."),
        ("what we did not", "Choosing 5 from the 620 high-confidence human "
                            "microRNAs Gam built against is 7.5 × 10¹¹ "
                            "subsets — a FLOOR, before any choice of site "
                            "count, placement, promoter or effector."),
        ("so", "No published search covers the space the five came from."),
    ], top=2.05, label_w=2.5, bottom=4.75)
    d.assignment(s, y=5.05)
    d.notes(s,
           "The open end of today is step one, which we never actually did.\n "
           "Our search was 124 designs and it was instant. But we searched "
           "subsets of five markers somebody else picked. Take the "
           "denominator from a source we have actually read: Gam built "
           "sensors against the 620 mature human microRNAs that miRBase "
           "calls high confidence. Choosing five of those is seven and a "
           "half times ten to the eleventh, before any decision about how "
           "many target sites, where they sit, which promoter or which "
           "effector. Count all the annotated microRNAs instead, a couple of "
           "thousand, and it is 2.7 times ten to the fourteenth \u2014 three "
           "hundred and fifty times larger. Even the size of the space "
           "depends on "
           "which list you trust.\n "
           "No published search covers that, and note the two numbers are "
           "not like for like: our 124 counts subsets times thresholds, while "
           "the 2.7 times ten to the fourteenth counts subsets alone. It is a "
           "floor on the real space, not the size of it. So either you choose "
           "by prior biology, "
           "the way Xie did, or you learn the specification from data. That "
           "is session 27, and the question we asked all today comes with "
           "it: what did it search, and what can the data it searched "
           "establish?")
