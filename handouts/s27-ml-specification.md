<!--
title: Session 27 — Write it or grow it
subtitle: A home guide, worked after class. Item 1 is a hit rate under three specifications and what it costs you in builds; item 2 is choosing between designing a part and evolving one, with the numbers to decide on; item 3 turns the hour's inequality into a design calculation; item 4 is what a panel can and cannot establish. Answers come on a separate sheet.
session: 27
-->

# How to use this

Work it after class, on paper. The answers are on a separate sheet — read them
**after** you have written something down, not instead of writing something
down.

**There is no problem set behind this session.** Nothing is due after the last
class, so sessions 27 and 28 carry no set, and this guide is the only practice
these techniques get before the final. The items are built to the shape the
final asks: a calculation you do by hand, and an argument you make in a
paragraph. None of it needs a computer. Items 1 and 4 want the Zhang paper
open; item 2 wants nothing but the lecture; item 3 is self-contained.

**Two things to have straight before you start.**

A *hit rate* is the fraction of things you BUILT that met a specification you
wrote down. It is not the accuracy of a model, and it is not the fraction of
things a model proposed — a scoring step sits in between, and it decides which
few get made.

A *selection* is not a screen. A screen measures each candidate separately and
you choose. A selection couples the property you want to survival and lets
every candidate in the vessel be measured at once, by whether it is still
there. The two give you different objects at the end, and item 2 is about
which object you need.

---

## 1. One experiment, several specifications

The lecture read the twelve three-site designs: nine beat the template on
induced activity, six on fold-change, four on both. Start instead from the
second set in the same paper, the eighteen combination promoters built from
flanking sequences that had already worked:

| specification | designs that met it |
|---|---|
| higher induced activity than the 7-tetO template | 14 of 18 |
| higher fold-change than the template | 15 of 18 |
| higher on both | 13 of 18 |

**(a)** Compute the hit rate under each specification, and the number of
designs you would have to build to expect one success under each. Three
significant figures.

**(b)** You need **three** parts that beat the template on both properties.
Using the eighteen-design rate, how many do you build? Now do it again using
the twelve-design rate from the lecture. Then do it a third time using the
bottom of the 95% interval on four of twelve, which runs from about 10% to
65%. Report all three numbers in one line, and say which of them you would put
in a budget.

**(c)** The eighteen-design campaign has the higher hit rate and the smaller
improvements: an average gain of 1.13-fold on induced activity, 1.23-fold at
best, against a best of 2.46-fold in the twelve-design set. Explain what is
different about the two campaigns that produces both effects at once. Then say
which campaign you would run if you need *any* improvement over your current
part, and which if you need a *two-fold* improvement.

**(d)** Write down a fourth specification, stricter than "higher on both".
Without any new data, say which way the hit rate must move, and why that
follows from the definition rather than from anything about the model. Then
say which of the three specifications in the table already constrains the
uninduced level, and how.

---

## 2. Write it or grow it, with the numbers in front of you

You need a variant of an enzyme that acts on a substrate the wild-type enzyme
ignores. Two routes are open.

**Design.** You have a trained model that writes candidate sequences and a
predictor that scores them, both built on a public dataset of this enzyme
family's **expression level**. There is no dataset of this family's substrate
specificity. Synthesis and assay cost about a week and four hundred
dollars per candidate.

**Evolution.** The activity you want can be linked to the expression of an
essential phage gene, and you have a continuous-evolution rig. A run is eight
days of unattended operation, and a second run costs the same as the first.

**(a)** Say which route you take, and make the deciding sentence a statement
about data rather than about cost. Then say what would have to change for the
other route to win.

**(b)** For each route, name what gets measured and what does the measuring.
Then name one property each route would **move without being asked to** — say
which way it moves, and through what mechanism.

**(c)** The design route ends with a number of the form "k of N worked". The
evolution route does not produce that number. Say why not — what is missing is
structural, not a reporting failure — and say what you would be able to claim
at the end of a successful run that you could not claim at the end of a
successful design campaign, and the other way round.

**(d)** A colleague puts two numbers side by side: four of twelve designs beat
their template on both properties, and with a high-rate mutagenesis plasmid
T3-active variants reached "nearly 10% of both populations after only 10 h".
They conclude that design is three times better. Say why those two numbers are
not comparable, naming what each is a fraction *of*. Then describe the
measurement that would let you compare the two routes honestly, and say what
it would cost.

---

## 3. The inequality as a design rule

The hour's one derivation: a replicating unit of length $L$ bases, copied with
per-base error rate $\mu$, makes $U = \mu L$ errors per copy, and the
functional version of it can be maintained against mutation only while
$U \lesssim 1$, that is

$$\mu \lesssim \frac{1}{L}.$$

**(a)** Compute the largest per-base mutation rate the rule allows for each
of: a 1-kilobase gene; a 22-kilobase cargo (the orthogonal plasmid of the
lecture is reported to carry at least that much); the 4.6-megabase *E. coli*
genome; the 12-megabase yeast genome. One significant figure each.

**(b)** That orthogonal plasmid runs at about $1 \times 10^{-5}$ substitutions
per base. For which of the four lengths in (a) is that rate sustainable? Then
compute the longest sequence you could put on it at that rate, and say what
that implies about the size of gene you can evolve this way.

**(c)** The yeast strains in the lecture that remained viable sat at
$1.64$ to $5.24 \times 10^{-7}$ per base. Compute $U$ for those strains on a
12-megabase genome. The numbers you get are larger than 1. Give two reasons
the rule is not thereby refuted — one about the constant on the right-hand
side, one about the condition the strains were actually observed in.

**(d)** The other system in the lecture does not protect its host at all: its
mutagenesis plasmid raises the mutation rate in cells that are flowing out of
the vessel faster than they divide. Explain, in terms of $L$ and $U$, why that
arrangement is not a violation of the rule — be specific about which
replicating unit the rule is being applied to, and which one it is not.

**(e)** A colleague proposes evolving a 3-kilobase gene on the yeast
chromosome by raising the genomic mutation rate a thousand-fold, to
$10^{-7}$ per base. Say what the rule predicts for the cell. Then say what the
lecture's second piece of evidence predicts will happen to that mutation rate
over eighty generations even in the cells that survive, and why.

---

## 4. What a panel establishes, and what it only suggests

**(a)** The two lagoons in the continuous-evolution experiment are plotted in
adjacent panels with different vertical axes: one runs to 2,000 and the other
to 800, both in the same units. A review article reproduces the two panels
side by side, rescaled to a common axis, with no note. Say what a reader gains
and what a reader loses. Then say which of the lecture's two claims about
those panels — that the evolved enzymes exceeded the wild type, and that the
two lagoons diverged — is affected by the rescaling and which is not.

**(b)** Purified evolved enzymes were up to 89-fold better than the starting
enzyme in a tube. The same variants were better still in cells. From the gap,
the authors infer that the enzymes also improved in "expression level,
polymerase folding or stability that are specific to the context of the
cytoplasm". Say exactly what was measured in each case, and whether that
inference is itself a measurement. Then propose one experiment that would test
it directly, and say what result would refute it.

**(c)** In the bacterial part of the design paper, twenty-five backbone
sequences were taken, and for each one the predictor scored a pool of
candidates and *three* were chosen for synthesis — the three "that were
predicted to have high activity". Seventy-five were built. Suppose all
seventy-five had worked. Say what hit rate you would be entitled to quote, and
for *what*. Then name the quantity that cannot be recovered from this
experiment at any sample size, and say what they would have had to build at
the time to recover it.

**(d)** One sentence each, and it is the hour: name what each of the three
systems **moved without being asked to**, say which way, and say whether that
was measured or inferred.
