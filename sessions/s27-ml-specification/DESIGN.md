# Session 27 — Write it or grow it · Tue 1 December 2026

> **IF THIS FILE DISAGREES WITH THE BUILT DECK, THE DECK IS RIGHT.**
> Written 25 November 2026 and specified a deck that did not exist yet. The
> deck was then built against the four papers and taken through the gauntlet
> on 26 November, which corrected the specification in eight places. They are
> listed immediately below; the sections further down have **not** been
> rewritten, so read this list first. Items 6, 7 and 8 were open questions;
> Adam settled all three on 26 November and the resolutions are recorded in
> place.
>
> **1 · Ravikumar Fig. 5 is an ENGINEERED recoding, not a discovered adaptive
> mutation.** §4's close ("synonymous mutations turned out to be adaptive,
> reducing translational suppression…") states a hypothesis as a result and
> attributes it to the wrong figure. What the paper has: synonymous changes
> appear singly among the 37 mutations recovered (Fig. 3B) and **none of the
> seven pervasive changes is synonymous**; the translational-suppression
> mechanism is a sentence on p. 1950 beginning "we hypothesize"; and Fig. 5
> is a separate experiment in which the authors recoded S108 (AGC → TCA) so
> that S108N needs two base changes, restarted evolution, and watched the
> outcome move (S108N 94% → 0%, D54N 14% → 100%, ten of twelve populations
> surviving). The deck teaches the observation and the demonstration as two
> slides, in that order.
>
> **2 · Esvelt's ">200% at 108 h" and ">600% at 192 h" are FLOORS**, satisfied
> by both lagoons and set by lagoon 2. Lagoon 1 runs past 1,400% on its own
> axis, and Figs. 3b and 3c carry different y-axis maxima (2,000 and 800).
> §4 states them without the qualification.
>
> **3 · The leak result belongs to the IPTG series and its comparator is the
> substitution control**, not the template: "higher levels of leaky
> expression **compared to the corresponding substitution sequences** on
> average". §0 and §3 call it "basal expression"; the paper's word, and the
> deck's, is the leak.
>
> **4 · MP6's rate is measured: 6.2 × 10⁻⁶ substitutions per base per
> generation**, a hundred times the plasmid it replaced. The 322,000-fold is
> against wild-type *E. coli*, not against the "one per billion" literature
> line, so the two numbers must not be multiplied together.
>
> **5 · The figure list in §5 is superseded.** The deck uses nineteen keys,
> not twelve — the eighteen below plus `zhang2023_fig4c`, added under item 6: `zhang2023_fig1a`, `zhang2023_fig1`, `zhang2023_fig3a_seed`,
> `zhang2023_fig3cd`, `zhang2023_fig5ab`, `zhang2023_fig5c`,
> `zhang2023_fig5d`, `esvelt2011_fig1`, `esvelt2011_fig3a`,
> `esvelt2011_fig3b`, `esvelt2011_fig3c`, `esvelt2011_fig3d`,
> `ravikumar2018_fig1a`, `ravikumar2018_fig1c`, `ravikumar2018_fig2b`,
> `ravikumar2018_fig3a`, `ravikumar2018_fig3b`, `ravikumar2018_fig5b`. They
> are cut by `tools/extract_s27_panels.py`.
>
> **6 · §7's supplemental list is RESOLVED — one built, four retired.**
> Adam's call, 26 November. Zhang's IPTG *lacO* series is built, because the
> hour claims the leak rose on that series and showed nothing: it is
> `zhang2023_fig4c` (Fig. 4c, p. 6), appendix slide 56, carrying the
> 8.96-fold induced-activity gain against the 0.61-fold fold-change at two
> lacO and the paper's own attribution of that gap to higher uninduced
> expression (p. 7). The other four — Esvelt Figs. 2 and 4, Ravikumar Fig. 6,
> the five-mutation landscape — are **retired**, not deferred, and struck
> from §7. The appendix is Zhang Fig. 1 entire, Zhang Fig. 4c, Esvelt Fig. 3d
> at full size, and Ravikumar Fig. 3B.
>
> **7 · The two missing re-shows in §2 are RESOLVED — one built, one
> dropped.** Adam's call, 26 November. **Session 1 is built**: slide 49, "The
> question from session 1", quotes the course's opening question and its own
> answer ("there is no language in which you state what you want and get an
> implementation. English is the state of the art.") and answers it with the
> hour's result — still no language, but two ways of stating a specification
> something else can act on, a training set and a selection, each charging you
> for what you did not say. It closes a twenty-seven-session arc on a
> cumulative final. **Session 26's closing question is deliberately
> dropped**: retrieval question 2 already does that work, and does it better,
> because the room answers it rather than being reminded of it.
>
> **8 · §8 item 1 — "filter" — is RESOLVED: the ban is retired, the word
> stays.** Adam's call, 26 November. The pipeline word is "filter" in the
> literature the room is about to read, in §1 of this file, in the slide
> title, and in session 28's own subject matter; banning it would have cost
> more in circumlocution than the collision costs in confusion. The collision
> is handled instead by one disambiguating clause where the word first
> appears student-facing — slide 4, "Generate, filter, build the survivors":
> *filter here means a scoring step that decides what gets built, not the
> sense from sessions 10, 13 and 21.* §8 item 1 is struck.


**Machine learning as the specification layer.** Settled with Adam in
conversation on 25 November 2026. Nothing is built until he has read this.

---

## 0 · The main point, the title, and the opening

**Main point.** *What you can specify is what you get. Everything else moves on
its own.*

Established three times, by three different mechanisms, each from a paper:

- DeepSEED optimises expression level, the one property it had training data
  for, and the property it never trained on — basal expression — got worse.
- PACE's evolved polymerases gained expression, folding and stability that
  nobody selected for; the authors infer it from the gap between the in-cell
  and in-vitro improvements.
- OrthoRep found *synonymous* mutations to be adaptive, through translational
  suppression nobody modelled.

**Title / subtitle.**

> **Learning the specification from data**
> A model designs the promoters; you still build and measure every one. Twelve
> built — nine stronger, six switching further, four better on both. The
> stricter the specification, the fewer come back.

Adam chose the spread over the single ratio, 25 November. The four-of-twelve
figure is the one to say out loud, because "better on both" is the
specification an engineer actually wants.

**The frame, and it sets every title in the deck: write it or grow it.**
Approved by Adam 25 November. You want a promoter that does something
specific. Two routes — write the sequence, or grow it. The hour is what each
costs and what each gives you that you did not ask for.

**Goals, as three questions they cannot yet answer:**

1. You have a model that designs promoters. How many must you build to get one
   that works?
2. What can a selection measure that a plate reader cannot?
3. Why can you not simply raise the mutation rate?

---

## 1 · Where this sits

Part II's closing three sessions are one pipeline seen three times — generate
candidates, filter them with a model, build the survivors — differing only in
who pays for the ones the filter got wrong.

| | the filter | a false positive is | who pays |
|---|---|---|---|
| s26 | Xie's circuit, filtering cell types | a healthy cell killed | the patient |
| **s27** | **DeepSEED's predictor, filtering designs** | **a promoter you built that did not work** | **you, in builds** |
| s28 | screening software, filtering synthesis orders | a hazardous sequence synthesised | people who never chose the risk |

**The link to s28 is quantitative, not thematic, and it is the reason this
session comes first.** Wittmann et al. do not test the screeners on all 76,080
synthetic homologs they generated from 72 template proteins. They test on the
subset with high in-silico metrics — TM-Score > 0.5 and ΔpLDDT > −10 — and say
why: the cutoffs "were selected to simulate the behavior of an adversarial
actor, who would, as is common practice when selecting" what to order. The
adversary runs design–filter–validate. **s27's hit rate is s28's threat
model.** Screening is hard precisely because generative design works often
enough to be worth doing.

Session 26 hands this hour its opening in its own closing note: *"either you
choose by prior biology, the way Xie did, or you learn the specification from
data. That is session 27, and the question we asked all today comes with it:
what did it search, and what can the data it searched establish?"*

**Assessed here, both final-only** (locked decision 16 forbids a set due after
the last class, so the home guide is the only practice instrument — locked
decision 20):

- the design–filter–validate hit rate, computable — **stop 1's release is its
  only practice**
- generative design against directed-evolution yield, hand-graded — **stop 2
  and stop 3 carry it**

---

## 2 · What the room has never seen, and the load is inverted here

**This session is heavy on molecular biology and almost empty of mathematics.**
That inverts the usual Part II risk and it changes what must survive a cut.
The only real quantitative objects are counting fractions and one inequality
the room already derived in session 23. So **the frames and the drawn objects
are what must be protected here, not the derivations** — there is barely a
derivation to protect.

**The quantitative reader** (thermodynamics, kinetics, differential equations;
no molecular biology) has never been given, and must be given on the slide
where it first appears:

- **plasmid** — a DNA molecule that replicates separately from the chromosome
- **phage** — a virus of bacteria; M13 specifically, and what infection means
- **pIII** — the coat protein M13 needs to enter a cell, and that phage without
  it are ~10⁸-fold less infectious (Esvelt's own figure)
- **replicon** — a DNA molecule with its own replication machinery, which is
  the whole of OrthoRep's idea
- **selection** — distinguished explicitly from a screen: a screen measures
  each candidate, a selection lets the candidate's own survival do the measuring

Verified absent from every prior deck: no mention anywhere in s01–s26 of PACE,
phage-assisted anything, continuous evolution, mutagenesis plasmid, MP6 or
Badran. Two uses of "directed evolution" in the whole course, both on one
session-23 slide. The six prior uses of "filter" are all signal-processing
(s10's persistence filter, s13's low-pass, s21), so **the word "filter" is not
used in the pedagogical sense anywhere student-facing in this deck** — it
would collide with a meaning the course already taught.

**The biological reader** (molecular biology and the literature; no
differential equations) needs one thing built properly, and it is the hour's
only derivation: **why a mutation rate above a threshold destroys the lineage
that carries it.** One step from session 23's mutation–selection balance.

**What the room already has and must be re-shown, not referenced** — Adam,
25 November: *"We cannot expect the students to fully remember what was in past
sessions by topic or by number. So we need to explicitly reintroduce that
context."*

- **session 6's promoter**, redrawn: −10/−35 and the flanks around them. The
  whole of DeepSEED's claim is about the sequence between and around the
  motifs, so the anatomy is on screen before the word "flanking" is used.
  Session 6 is where the room got core promoter, RNA polymerase, operator,
  recruitment and the closed-to-open transition; nothing earlier has them.
- **session 23's recipe**, restated in full at stop 3 — raise μ on one locus,
  hold it at background everywhere else, impose a selection you designed —
  because stop 3 then amends it.
- **session 26's closing question**, restated as this hour's opening. It was
  only ever spoken, in a note.
- **session 1's specification problem**, one line, redrawn. The hour's result
  is its answer.

---

## 3 · The convention: one table, filled in across the hour

Introduced empty at the frame, one row added at the close of each stop,
complete on the last content slide. It replaces a separate summary, gives a
mixed room somewhere to stand at every moment, and makes the main point
**emerge** rather than get asserted — a build, not a wall of text (deck-bar
C1).

| | what you specify | what you build and measure | what you got that you did not ask for |
|---|---|---|---|
| **Write it** | expression level — the one property with data behind it | 12 designs, each measured | the leak rose |
| **Grow it** | one coupling to survival | nothing individually; the selection measures | folding, stability, expression — and the path diverged |
| **Grow it 90 times** | the same, plus the rate | 90 lines in parallel | synonymous mutations were adaptive |

The third column is the main point. The room fills it three times and then
states it.

Row labels also carry **what each method teaches you**, which is a different
object each time and is the honest reason all three are here: a **hit rate**
(12 designs, each scored), a **single trajectory** (two lagoons, which
diverged), a **distribution** (90 replicates, which is a landscape).

---

## 4 · The three stops

Paper cost is deliberately asymmetric: two full setups, one short, one cited
number. Four full setups is the session-24 signature and the scope review found
paper count to be the strongest single correlate of deck length.

Every stop is four moves, none optional — FRAME (the object, drawn), BUILD (the
argument, with the picture advancing beside it), RELEASE (their turn, on a
different object), DEBRIEF (the answer immediately, illustrated, on the item's
own object).

### Stop 1 — Write it · Zhang et al., DeepSEED

- **Technique, and where assessed:** the design–filter–validate hit rate.
  Final only; this release is its only practice.
- **Teaching point:** a model can write the sequence, and the predictor decides
  what gets built.
- **The biology it draws:** the promoter — motifs and flanks — from session 6.
- **The derivation it builds:** none. The arithmetic is counting, and that is
  the point: the number moves when the specification does.

**FRAME.** The promoter redrawn. Then the paper's setup in Adam's four parts:
name and title, main finding, why this paper and not RFdiffusion (its subject
is protein structure, which this course has not taught; this one designs,
synthesises and measures promoters, so the hit rate is in the reading), and
what we teach from it.

**BUILD.** Their Fig. 1, which is the architecture, on one slide: you supply
the motifs you already know as a 'seed'; a conditional GAN fills the flanking
sequence; a DenseNet-LSTM predictor scores the result; a genetic algorithm
searches. Then the step that matters and is easy to miss — **the predictor is
what decides what gets made.** Quoted: for the IPTG promoters they took 25
randomly chosen backbones and "selected three sequences that were predicted to
have high activity for experimental validation"; for the mammalian set, "after
examining the predicted promoter performance from the predictor model and
filtering out all sequences with known motifs, we obtained 12 optimized
promoters to test in vivo."

One slide, kept against the instinct to cut it, because a sharp student will
ask why not just use the model: expert knowledge alone (Control-2 — motifs
preserved, everything else randomised), model alone (Wang et al. 2020, whole
sequence), and both (DeepSEED, 6.73-fold over the whole-sequence method). Their
Fig. 3c,d.

**RELEASE.** Their Fig. 5 data. Twelve 3-tetO designs were built. Nine beat the
template on induced activity, six on fold-change, four on both. *Compute the
hit rate under each of the three specifications.*

**DEBRIEF.** 9/12, 6/12, 4/12 — 75%, 50%, 33%. Same model, same sequences, same
experiment. **The number moved because the specification got stricter.** Then
the 7-tetO combination set as the check: 18 built, 77.8% / 83.3% / 72.2%.

A caution that goes on the slide rather than being hidden: twelve and eighteen
are small, and the paper reports no interval. The honest statement is three
builds per success *in this experiment*, not as a property of the method.

**Closing the stop.** What it could not specify, in the authors' words: the
model "is specifically designed to optimize the expression level of promoters,
as there is a lack of sufficient big data training sets for other functional
properties," and while many designs achieve high induction by raising maximum
output, "some of these promoters also exhibit elevated basal expression levels,
leading to compromised induction rates." Their own proposed fix is more
measured data via massively parallel reporter assays — so the binding
constraint is the measurement, not the model. **Table row 1.**

### Stop 2 — Grow it · Esvelt, Carlson & Liu, PACE

- **Technique, and where assessed:** generative design against
  directed-evolution yield. Final only, hand-graded.
- **Teaching point:** you can specify the selection instead of the sequence,
  and then the selection does the measuring.
- **The biology it draws:** the PACE loop — phage, host, accessory plasmid,
  lagoon — from their Fig. 1.
- **The derivation it builds:** none here. Stop 3 carries the hour's one
  inequality.

**FRAME.** Paper setup, four parts. Then the architecture drawn once from their
Fig. 1, as three parts that stop 3 will reuse: a replicating element carrying
your gene (M13 with gene III deleted, the gene of interest in its place); a
selection coupling activity to replication (gene III moved to an accessory
plasmid in the host, its expression dependent on the evolving gene's activity);
and a mutation rate raised on that element. Their own caption carries the
chassis mechanism: "Host cells flow out of the lagoon on average faster than
they can replicate, confining the accumulation of mutations to replicating
phage."

**BUILD.** The object, and it is the same interface session 6 built, from the
other side. T7 RNAP is specific for `TAATACGACTCACTATA`; T3's consensus is
`AATTAACCCTCACTAAA`. DeepSEED redesigns the promoter to suit the polymerase;
PACE redesigns the polymerase to read a different 17-mer. The paper's own
framing: despite decades of study, "a mutant T7 RNAP capable of recognizing the
T3 promoter has not been previously reported."

**RELEASE.** The starting phage "failed to propagate on host cells containing
the T3 promoter accessory plasmid." *The selection you designed does not work.
What do you change?*

**DEBRIEF.** Their Fig. 3a, which is the schedule and is literally the answer:
a hybrid T7/T3 promoter keeping the T7 base at the important −11 position with
every other position switched to T3, 60 h; then the complete T3 promoter, 48 h;
then a high-stringency very-low-copy T3 promoter, 84 h. **You do not specify
the sequence — you specify the selection, and designing the selection is the
hard part.** The first one they designed was unusable.

**The result.** Their Fig. 3b,c. Taking wild-type T7 RNAP on the T7 promoter as
100%, the starting enzyme was undetectable (<3%) on T3; evolved variants
reached more than 200% at 108 h and more than 600% after the high-stringency
stage. Eight days; net dilution of 10¹⁶⁷-fold, "the equivalent of 555 phage
population doublings and 200 rounds of evolution by the average phage."

**Closing the stop.** Two things nobody asked for. Purified in vitro the
mutants improved up to 89-fold, less than in cells, which the authors read as
the enzymes having also evolved "expression level, polymerase folding or
stability that are specific to the context of the cytoplasm" — the selection
improved everything coupled to fitness. And the two initially identical lagoons
diverged significantly within 24 h (their Fig. 3d), so the path is not yours to
control. **Table row 2.**

### Stop 3 — The rate, and what keeps the host alive · Ravikumar et al., OrthoRep

Short and sharp. This is OrthoRep's stop and it is also where session 23 gets
corrected — **deliberately fused, because the paper's error-threshold section
is the correction.** Separating them would teach the error threshold twice.

- **Technique, and where assessed:** the same hand-graded comparison as stop 2,
  from the cost side.
- **Teaching point:** the mutation rate you can run is set by what you are
  willing to lose.
- **The biology it draws:** the two host-protection schemes, side by side.
- **The derivation it builds:** the error threshold. The hour's one inequality,
  one step from session 23.

**FRAME.** Session 23's recipe restated in full, on the slide, not referenced.

**RELEASE.** *Why can you not simply raise the mutation rate on the genome?*
They have session 23's arithmetic.

**DEBRIEF.** The error threshold, built. Then the paper's own evidence, their
Fig. 2 and its section heading "OrthoRep Crosses Mutation-Induced Error
Thresholds": a *pol3-01* Δ*msh6* yeast strain sits at a genomic rate "presumed
to exceed the haploid yeast error-induced extinction threshold thereby killing
the host cell," and across replicates that strain's mutation rate *dropped* —
the lineage shed its own mutator. Their conclusion: genome mutagenesis is
unsustainable where orthogonal mutagenesis is not.

**BUILD — the amendment, one slide, two columns.** Session 23 said hold the
rate at background everywhere else. Two systems do something better and they
do not agree:

| | how the host survives | the rate |
|---|---|---|
| PACE | the host is discarded — it flows out faster than it divides, so host mutation does not reach the next round, and "mutagenesis conditions are not limited to those that preserve *E. coli* viability" | MP1 — Esvelt's plasmid, and Badran's baseline — ~100-fold, enough "to sample all possible single and double mutants of a given phage-encoded sequence in each generation" |
| OrthoRep | the mutator is orthogonal — TP-DNAP1 replicates the cytoplasmic linear plasmid p1 and not the genome, so the plasmid runs above the genomic error threshold while genomic rates do not move | ~100,000-fold above the host genome; ~1 × 10⁻⁵ substitutions per base |

**The recipe was not wrong; it was underspecified.** Showing both answers is
Adam's standing rule on teaching the evolution of the logic including the wrong
turn, applied to the course's own earlier claim.

**The rate as a design variable, and the consequence is categorical.** This is
the sharpest thing in stop 3 and it is Badran & Liu's own claim, not our
inference. On the old plasmid, MP1, the staircase was not a convenience — it was
the only route: PACE could reach the T3 promoter "only using either an
intermediate evolutionary stepping stone (a T7/T3 hybrid promoter), or an
initial period of evolutionary drift in the absence of selection pressure,"
and "without either an evolutionary stepping stone or initial evolutionary
drift, PACE cannot evolve T7 RNAP variants that recognize P_T3, leading to
rapid phage washout." Their earlier attempt needed 18 h of virtually no
selection pressure; anything stringent washed out.

MP6 is arabinose-inducible and raises mutation 322,000-fold over basal, against
a native rate of about one mutation per billion replicated DNA bases. With it,
T3-active variants reached "nearly 10% of both populations after only 10 h of
PACE," with no stepping stone and no drift period.

**So the same selection that was impossible becomes a ten-hour experiment when
you raise the mutation rate.** Session 23's arithmetic used as a design rule
instead of a failure prediction. Cited for these numbers only — no setup, no
stop of its own.

**What ninety replicates buys.** Their Fig. 3: PfDHFR resistance to
pyrimethamine evolved in 90 independent 0.5 mL cultures, concentration raised
in steps. Not one answer — a distribution, and a landscape. Of the mutations
recovered, ten of 37 had been previously reported to confer resistance.

**Closing the stop.** What nobody asked for, their Fig. 5: *synonymous*
mutations turned out to be adaptive, reducing translational suppression caused
by PfDHFR binding its own message. A route through the sequence that no model
of the enzyme's active site would propose. **Table row 3.**

---

## 5 · Figures — every one from a paper, none of ours

Adam, 25 November: *"we should be sourcing figures and analyses from the papers
rather than inventing our own."* Nothing in this session is a figure we drew.
Entries to add to `decks/paper_figures.yaml`; images to
`private/paper-figures/<key>.png`, which is gitignored.

| key | figure | what it carries |
|---|---|---|
| `zhang2023_fig1` | Fig. 1 | the DeepSEED architecture — seed, cGAN, predictor, GA |
| `zhang2023_fig3cd` | Fig. 3c,d | expert alone vs model alone vs both; the 6.73-fold |
| `zhang2023_fig5c` | Fig. 5c | the twelve 3-tetO designs — the release's data |
| `zhang2023_fig5d` | Fig. 5d | the 7-tetO combination set — the check |
| `esvelt2011_fig1` | Figure 1 | the PACE loop, and the chassis sentence is in its caption |
| `esvelt2011_fig3a` | Figure 3a | the PACE schedule — the staircase, which is the debrief |
| `esvelt2011_fig3bc` | Figure 3b,c | activity on T7 and T3 at 48, 108, 192 h |
| `esvelt2011_fig3d` | Figure 3d | the two lagoons diverging |
| `ravikumar2018_fig1` | Figure 1 | OrthoRep overview — p1 and TP-DNAP1 |
| `ravikumar2018_fig2` | Figure 2 | crossing the error threshold; the mutator being shed |
| `ravikumar2018_fig3` | Figure 3 | the 90 parallel lines |
| `ravikumar2018_fig5` | Figure 5 | the synonymous trajectory |

Per the source-fidelity rules, each paper figure on a slide states **what was
physically done to produce it**, and every claim attributed to a paper is
checked against that paper's own sentence with the sentence quoted in
`NUMBERS.md`.

**Readings on disk**, all three in `private/readings/`:
`Session 27 - zhang-2023-deepseed-promoter-design.pdf` (the assigned reading),
`Session 27 - esvelt-2011-pace-continuous-directed-evolution.pdf`,
`Session 27 - ravikumar-2018-orthorep-above-error-thresholds.pdf`. Badran & Liu
2015 is on disk as
`Session 27 - badran-2015-mutagenesis-plasmids-broad-spectra.pdf`, cited for its
numbers only.

**Only DeepSEED was assigned.** PACE and OrthoRep are taught from papers the
room has not read, so their setups carry more weight than usual and nothing in
either may be assumed read.

---

## 6 · The design ledger

Written last, in the session's own quantities.

- **Knobs.** What you put in the seed — which motifs, how many, where. The
  specification you write, and stop 1 shows that tightening it lowers the hit
  rate. The selection's stringency — accessory-plasmid copy number and the
  gene III ribosome-binding site, which Esvelt names as the way to shift the
  window. The mutation rate, inducible by arabinose. How many lines you run in
  parallel.
- **Constraints.** You can only specify what you have measured data for. A
  selection only sees what you coupled to survival. The genomic error threshold
  — which is why the mutator must be orthogonal or the host disposable. For
  PACE: the activity must be linkable to an essential phage gene's expression,
  the protein must fold in the *E. coli* cytosol, and it must fit the phage's
  packaging limit.
- **Limits.** Where today stops being true. DeepSEED was validated in a plasmid
  system only; the authors say genomic context — chromatin accessibility,
  nucleosome arrangement, epigenetic modification — is untested, and name CAR-T
  as where that matters, which is session 26's delivery problem. A selection
  optimises everything coupled to fitness, so improvements arrive in properties
  you never specified and cannot audit. And two identical lagoons diverge, so a
  single run is a sample, not a result.

---

## 7 · Cut order, and what must never be cut

The deck records its own cut order because a long deck without one is the
defect the scope review named. Ranked by what each slide is assessed on.

**If short, cut in this order:**

1. The expert-alone / model-alone / both slide. Nothing is assessed on it.
2. The PfDHFR landscape detail, down to the ninety-replicate count.
3. The staircase, down to one line — keeping the fact that the first selection
   failed, which is the teaching point.
4. The 7-tetO check set, keeping the 3-tetO twelve.

**Never cut:**

- stop 1's release and debrief — it is the only practice for the final's
  computable item
- stop 3's release and debrief — it is the session-23 correction and it feeds
  the final's hand-graded comparison
- any release/debrief pair
- the session-6 promoter redraw, or the session-23 recipe restatement
- the three "did not ask for it" findings — they are the main point
- the running table

**Supplemental appendix — settled 26 November, see banner item 6.** Built:
DeepSEED's IPTG *lacO* series (Zhang Fig. 4c). Retired, not deferred: PACE's
ATP- and CTP-initiating variants (Esvelt Fig. 4), the binding and recombinase
linkages (Esvelt Fig. 2), OrthoRep's second replication system and its
copy-number control (Ravikumar Fig. 6), and the full five-mutation landscape
(Ravikumar Fig. 4). None of the four is load-bearing for anything the hour
asserts or the final assesses, which is why they went rather than waited.

---

## 8 · What a later pass must not undo

1. ~~**"Filter" is not used in the pedagogical sense anywhere
   student-facing.**~~ **STRUCK 26 November — see banner item 8.** The word
   is used freely; the collision with the signal-processing sense of
   sessions 10, 13 and 21 is handled by one clause on slide 4. Do not
   reinstate the ban without reinstating that clause's removal too.
2. **The three "did not ask for it" findings are the main point**, not
   criticism of three papers. Adam's standing rule: the achievement is
   celebrated throughout and critique mitigates but does not nullify it.
3. **DeepSEED's 4/12 and PACE's ~10% are not the same object** and must never
   be set against each other as rival hit rates. One is a per-candidate success
   rate; the other is a population fraction after selection. Saying so is the
   teaching point.
4. **PACE supplies no denominator.** There is no "we built N and k worked" in
   Esvelt. Do not construct one.
5. **The staircase is not a flaw in PACE.** It is what specifying a selection
   actually involves, and the 2015 result shows a higher mutation rate removes
   the need for it.
6. **Stop 3 stays fused with the session-23 correction.** Splitting them
   teaches the error threshold twice.
7. **The load here is molecular biology, not mathematics.** Cuts come out of
   neither the frames nor the drawn objects.
8. **Every number keeps the modifier the source gives it, and the text layer
   of these PDFs destroys exactly those characters.** Found 25 November while
   generating `NUMBERS.md`. In Ravikumar the tilde of "~100,000-fold" and
   "~1 × 10⁻⁵" extracts as a control byte, so the value reads exact when the
   paper says approximate. In the Nature Communications papers "<" extracts as
   the letter "o" and ">" as "4", so "<10 h" reads "o10 h"; and superscripts
   flatten, so Esvelt's 10¹⁶⁷ reads "10167" and his ~10⁸ reads "108". Three of
   the four papers are affected. `numbers.py` flags every value sitting beside
   a corrupted character and settles the flattened exponents by arithmetic
   (555 population doublings is 10¹⁶⁷ to half a decade; the 60 + 48 + 84 h
   schedule sums to the stated 8 days). **Never take a number for this session
   from a text extraction alone.**

---

## 9 · What the build needs, in order

1. `NUMBERS.md` — every student-facing number beside the sentence in the PDF
   that supports it, with page and figure, and each number's **kind** recorded
   in its name: measured, predicted, model output, population fraction.
2. Crop the twelve paper figures into `private/paper-figures/`; add the keys to
   `decks/paper_figures.yaml` with `used_in: ["s27"]`.
3. Confirm nothing is lifted from Badran & Liu — it contributes numbers, not
   figures. Its MP1–MP6 cassette maps are an appendix candidate only.
4. Build the deck against this file. Gate chain in order, then the gauntlet as
   a **separate session with a cold agent** — pass 0 source fidelity first and
   alone, then the segment critics, both cohort readers as separate passes,
   voice, visual, front-to-back — then fix, then **review the fix**.
5. Home guide and answer sheet. Final-exam-shaped worked items, not a summary;
   it is the only practice instrument these two techniques get. Check the
   lecture/guide and guide/final pairs, which are the live axes here — no
   problem set covers this session.

---

## 10 · Decisions Adam has already made, so they are not reopened

- **The full directed-evolution arm is in**, 25 November, over an
  arithmetic-only arm or retiring the session-23 pointer.
- **PACE is the arm**; OrthoRep gets its own stop carrying the ninety
  replicates and the landscape.
- **The session-23 recipe is corrected explicitly**, in front of the room.
- **The subtitle carries the spread**, not the single ratio.
- **Badran & Liu 2015 is in, cited for its numbers with no setup**, which is
  what makes the staircase point sourced rather than plausible.
- **PS9 does not constrain this session.** Adam, 25 November: *"It is ok to do
  what we need to without regard to PS9."* Recorded consequence, so a later
  pass does not treat it as an error: PS9 Question 1 is session 23's
  mutation–selection arithmetic read forward, worth 6 autograded points and due
  Thursday 3 December; stop 3's release is that arithmetic, taught Tuesday
  1 December, and the home guide publishes worked answers the same day.

## 11 · Open for Adam

1. **The retrieval opener.** Two questions from session 26 and one from about
   three back is the standing shape. The natural third is session 23's
   cost-versus-mutation-rate comparison, which primes stop 3 — and is PS9
   Question 1. Covered by the decision above, but worth his eye once.
2. **Nothing else.** Both readings Adam named are on disk and read; the design
   is settled unless he changes it.
