# S28 — Biosecurity · 3 December 2026

## Additional restoration requested on 27 November

After the current tutorial revision, Adam requested actual sequence examples,
clearer transitions between the paper cases, and restoration of the semester
closing: the educational arc, final-exam time/place, final-project deadline,
and a warm ending about the field's challenges and possibilities. This is
part of the active scope. Tutorial-deck-v5 includes these additions.

The closing research is in
`_scratch/s28-tutorial-20261127/CLOSING-SOURCES.md`. The official Berkeley
listings for BIOENG 147 and 247 explicitly give the final as Wednesday,
16 December 2026, 3–6 pm, Dwinelle 219. The current syllabus and November 23
Canvas import give the final proposal and package deadline as Monday,
14 December, 11:59 pm PST. The exact earlier farewell was not recovered;
the restored ending is a new draft grounded in the taught course and voice.

The benign sequence example is prepared in
`_scratch/s28-tutorial-20261127/SEQUENCE-EXAMPLE-SOURCES.md`. Actual published
reporter sequences and measured behavior must remain distinct from the
biosecurity benchmark, with no invented screening score or empirical flag.
The final build and gauntlet must include these additions. A short semester
reflection is not a return to long in-class review exercises.

## Tutorial correction, later on 27 November

Adam: “We need this to be concrete, clear and extracted from the papers we
are presenting. We should be using figures from the papers to help orient.”
Students cannot be assumed to have read the papers. Each section must build
its question, object, comparison, readout, result and bounded conclusion on
the slides. The earlier 37-slide restructuring V4 review cleared local correctness and rendering
findings; it did not establish tutorial readiness.

Worked screening cases now precede error counts. A match is comparison
evidence; a miss requires a separate review label. Adversarial evaluation
deliberately seeks failure cases to inform repair; it does not estimate
ordinary-order error prevalence. Original result panels anchor the five core
papers and the benign Andersen sequence example, with visible explanations of
the axes, conditions and symbols used.
Notes do not supply missing lessons.

Implementation: `decks/_s28_tutorial.py`, called by
`decks/s28_biosecurity.py`. Pre-tutorial files are preserved under
`_scratch/s28-tutorial-20261127/before/`. Current acceptance belongs in
`private/review/s28-gauntlet-2026-11-27-tutorial.md`; the previous acceptance is historical.

## Governing decision, 27 November

Adam: “restructure S28 around biosecurity. Keep minimal cell, cell reboot and
SpudCell compact, move longer exercises to the home guide, but I would
eliminate in class review and instead create a review home guide.”

This replaces the earlier second-half consolidation plan and the November 26
minimal-cell-led design. The earlier design is preserved in
`_scratch/s28-biosecurity-restructure-20261127/before-deck/DESIGN.md`.
The historical October decision remains a record of what was intended then;
it no longer controls S28's classroom allocation.

## Thesis and course arc

Title: **Biosecurity**.
Claim: **The error depends on what you screen and how you judge it.**

S26 therapeutic classifiers → S27 design filters → S28 screening decisions.
The session evaluates what a screen establishes, what its evidence does not
establish, and who bears the consequences of its errors. Governance follows
from those consequences and from disputed labels; it is not an unrelated
closing policy topic. Biosecurity opens the class and supplies its final
technical synthesis, followed by the requested semester reflection and farewell.

## 80-minute draft allocation

| Minutes | Lesson |
|---|---|
| 0–3 | A synthesis request, course connection, Wittmann's question |
| 3–6 | Sequence information, references, rule and expert review |
| 6–9 | Actual GFP sequences and Andersen's original measured result |
| 9–13 | Worked correct flag, false alarm and missed-review activity analogies |
| 13–16 | Sequence/function/context; adversarial versus routine evaluation |
| 16–21 | Worked counts, denominators and workload |
| 21–23 | One short denominator check |
| 23–24 | Answer and interpretation |
| 24–33 | Guided original Wittmann plots: comparison, axes, flags, medians, update and limits |
| 33–40 | Reported disputes; relabeling; invented rule trade-off |
| 40–53 | Compact cell cases with original microscopy/growth/DNA evidence |
| 53–60 | Original containment observations and assay limits |
| 60–69 | Documented disclosure; worked governance, capacity and evaluation |
| 69–72 | Home-guide pointer and biosecurity synthesis |
| 72–75 | The semester's educational arc |
| 75–77 | Final proposal/package and final-exam logistics |
| 77–80 | Thanks, unresolved challenges and hopes for useful biology |

There is no classroom review exercise block. The semester arc is a short
instructor-led reflection requested by Adam. The only independent work is a two-minute
check embedded in the new lesson. Questions elsewhere support instructor-led
explanation, not timed independent exercises. This is a teaching allocation,
not a measured rehearsal time. Do not satisfy it by padding slides or by
compressing multiple unfamiliar definitions into one minute.

## Cell cases: thirteen minutes, selected original evidence

- **Cell reboot:** Gibson 2010 establishes synthetic-genome control of a
  self-replicating cell; the existing recipient supplies initial cytoplasm
  and machinery. No transplantation procedure.
- **Minimal genome:** Hutchison 2016 reports 473 genes, 149 without a specific
  function assigned at that time. A supplied redundant-function example
  demonstrates why individual deletions do not establish combined viability.
- **SpudCell:** Gaut 2026 is a preprint. The five-generation experiment uses
  mechanical division and supplied ribosomes. A defined component inventory
  does not establish independence from external support.
- **Comparison:** these construction results answer different questions and
  establish neither containment nor screening performance by themselves.

T68 remains demonstrated. The live deck reads Hutchison's original growth
panel and a supplied two-gene redundancy example. The fuller annotation
exercise remains in the home guide; it is not an in-class review block.

## Evidence and scope

The screening study is the main paper. Distinguish software outputs,
computational functional proxies and biological measurements. None of the
generated proteins was constructed or wet-lab tested in the study. Do not
turn selected computational inputs into an order-queue error rate.

The fresh source review found a Tool 3 figure/text count discrepancy. Use the
qualitative supported update result rather than silently reconcile it.
Three tools were updated; the fourth was not. Do not call a four-tool average
a patched-tool average. Historical guidance in the paper is not a statement
of current law. Institutional recommendations are identified as proposals.

No hazardous sequence examples, target identities, design settings or
actionable screening-evasion instructions. Conceptual comparisons and original
aggregate outcome plots explain the evidence. Structural predictions in the
Wittmann plot are an independent evaluation lens, not necessarily inputs to
the screen. Containment and
screening are separate tests; one does not establish the other's performance.

## Reading load

Wittmann is the required six-page paper. Gibson, Hutchison and Gaut are
optional background for the compact cases. The updated reading specification
and generated reading list pass validation. S27 assigns these readings
through its existing dynamic assignment slide. Its built deck must be
refreshed separately before teaching; this S28 rebuild does not overwrite it.

## Home review guide and answer sheet

`handouts/s28-biosecurity.md` and its PDF carry selected late-course review:
T57 (S21), T76 (S24), T75 (S25), and T68/T74 (S28), plus the compact cell-case
comparison. S27 retains its own guide. This is not a complete cumulative
final-exam syllabus.

Every moved technique has a worked example before a distinct exercise.
The private answer sheet answers all parts with the relevant assumptions and
interpretation. It does not claim that removed examples were worked in S28.
Verify prior lecture support, numerical consistency, student usability and
PS9 separation. An actual final-exam comparison remains pending until the
exam exists; the guide does not approve a T68 final item.

## Acceptance

Source-first cold review → blind segment reviews → independent biology and
quantitative readers → voice/notes and full-arc review → fix → independent
review of fixes. Inspect rendered slides and handouts at ordinary page size;
inspect changed figures at high resolution. Check actual allocation, total
independent work and course arc, not merely each block's ten-minute ceiling.

Build only the selected S28 deck and handouts. Verify rendered artifacts and
dependency sidecars directly. Never run git, global rebuilds or build_decks
with --help. Taught records remain separate. The current draft's acceptance
record belongs in private/review/s28-gauntlet-2026-11-27-tutorial.md.
