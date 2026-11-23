<!--
title: Session 26 — Therapeutic circuits
subtitle: A home guide, worked after class. Item 1 is four measurements of how sensors combine, which disagree, and the experiment that would settle them; item 2 is why their Fig. 2C carries two series and what each one commits you to; item 3 is what happens when you remove one marker at a time; item 4 is one panel read two ways, a factor of two apart. Answers come on a separate sheet.
session: 26
-->

# How to use this

Work it after class, on paper. The answers are on a separate sheet — read
them **after** you have written something down, not instead of writing
something down.

Nothing here asks you to multiply the five markers into a classifier output,
to count false positives at a cut, or to bound an error rate from a clean
panel. Those are the calculations the session ran and the ones you will be
graded on. This guide works the territory around them, which is where the
mistakes get made. None of it needs a computer. Items 1, 2 and 4 want the Xie
paper open; item 1 also sends you to the optional Gam paper, though every
sentence of it you need is quoted below. Item 3 is self-contained.

**One thing to have straight before you start.** A *sensor* is one marker's
reading. A *module* is the piece of circuit that turns that reading into a
contribution to the output. The five modules in this circuit are not built the
same way: the two HeLa-high markers act through their own regulatory steps on
separate transcripts, and the three HeLa-low markers are four target sites
each — twelve in all — fused into one 3′ untranslated region of the single
output transcript. Which of those two arrangements a pair of sensors is in
turns out to decide how their effects combine, and that is item 1.

---

## 1. Four measurements of how sensors combine, and they disagree

Three target sets sit in one 3′ UTR. Each one, on its own, leaves a residual
output level: call them $r_1$, $r_2$, $r_3$, where $r = 1$ is no repression
and $r = 0.1$ means ninety percent knocked down. The question is what the
three leave *together*.

Three answers are on the table for that arrangement, and all three come
from measurements. A fourth, for the other arrangement, is below them.

**Multiplicative.** The sites act independently, so the residuals multiply.
This is the rule the session used and the one your problem set uses.

**Antagonistic.** Gam, Babb and Weiss put up to three high-activity target
sets in one 3′ UTR and report that "the 3-input sensor exhibits activity
reflective of only the highest activity target set" — adding the second and
third sets did almost nothing. Spacing them apart did not break it: they tried
spacers "up to 600 bp but still observed antagonistic interactions even with
the longest spacers."

**Stronger than multiplicative.** Xie measured the same arrangement in the
circuit you spent the hour on, and reports the opposite: "the combined effect
of all three HeLa-low sensors is generally stronger than a simple prediction
according to individually measured miRNA activities." Their "simple
prediction" is the product.

**Additive — and this one is the other arrangement.** The three rules above
are all about target sites sharing a single transcript. The two HeLa-high
markers do not share one: each acts through its own repressor on its own
transcript. Measuring those, Xie report something different again — "in
all-high circuits, the performance seems to reflect an additive function of
the individual sensor responses" — and the response function they write adds
the two HeLa-high terms rather than multiplying them. The model the session
built multiplied all five anyway, which is one of the two reasons it named
the wrong lines.

**(a)** Write each of the first three predictions for the combined residual,
in symbols, in terms of $r_1$, $r_2$ and $r_3$. For the antagonistic one, say
what it reduces to when one site is much stronger than the other two, and when
all three are about equal.

**(b)** Two careful papers measured what sounds like the same thing and got
answers pointing in opposite directions. Give two concrete differences between
the two experiments that could produce that, and for each one say which
direction you would expect it to push. "They made a mistake" is not one of
the two.

**(c)** You have a cell line, three miRNA sensors and a plate reader. Design
the experiment that tells you which rule holds for *your* construct. Say what
you build, what you measure, and what result would distinguish the three
predictions from one another. Note that any two of the three can agree for
some values of $r$ — part of the answer is choosing the $r$ values where
they do not.

**(d)** Now the design question. In a classifier, getting the composition rule
wrong perturbs the predicted output of every line, positive and negative. The
quantity you actually care about is the *ratio* of the positive line's output
to the nearest negative line's. Explain why an error in the rule does not
cancel in that ratio, and say which kind of line — one whose three HeLa-low
terms are all middling, or one with a single dominant term — is moved more by
switching from the product to the antagonistic rule.

**(e)** The four answers above are not four answers to one question. Three of
them are about sites sharing one transcript; the fourth is about modules on
separate ones. Say what sharing a transcript gives the sites that modules on
separate transcripts do not share, and why that is the thing that could make
residuals fail to multiply. Then say which of the two arrangements you would
expect to be more predictable from its parts measured alone — and why that is
awkward news for a classifier that needs both kinds at once.

---

## 2. Their Fig. 2C has two series, and they answer different questions

Open Fig. 2C. Selectivity is plotted against the number of markers, one to
six, as two series: a **minimal** ratio and an **average** ratio. The minimal
series is the positive line's output over its *closest* negative; the average
series is the positive line over the *mean* of the negatives. The minimal
series rises throughout. The average series rises, dips at three markers, and
recovers.

**(a)** Explain how adding one marker can raise the average ratio and lower
the minimal one, and how it can do the reverse. A sentence each, in terms of
what that marker does to individual negative lines.

**(b)** You are designing a therapy that kills what it calls positive. Say
which of the two series you would design against and why, in one sentence. Then
say what the other series is still good for.

**(c)** Read the caption again. Nothing in this panel was transfected — the
circuits are generated computationally and scored against expression profiles.
Say what you would have to measure to turn one point on this curve into an
experimental claim, and roughly how much work that is compared with producing
the whole curve.

**(d)** The paper's own selection rule is to "choose a circuit that maximizes
the worst output ratio." That is a minimax rule. State one thing it buys you
and one thing it gives up, and name a situation in which you would not want
it.

---

## 3. Remove one marker at a time

Here is the five-marker design with each marker removed in turn, computed on
the digitized Fig. 2D matrix for the seven lines in the panel. The **argmax**
column is the line the classifier calls positive; the **margin** is that
line's output over the runner-up's.

| configuration | argmax | runner-up | margin |
|---|---|---|---|
| all five | HeLa | T47D | 1.475× |
| drop miR-21 | **T47D** | HeLa | 1.128× |
| drop miR-17-30a | HeLa | T47D | 1.419× |
| drop miR-141 | HeLa | MCF-7 | 1.221× |
| drop miR-142(3p) | HeLa | T47D | **1.728×** |
| drop miR-146a | HeLa | T47D | **1.677×** |

**(a)** Two of the five removals leave a *larger* margin than any other row in
the table. Say what that means about those two markers' contribution, and why
"this marker is doing nothing" is not quite the right description of it.

**(b)** Dropping miR-21 does something different from the rest: the argmax
changes. Say in plain operational terms what a circuit built that way would
do, in a dish and then in a patient, and why this row is categorically worse
than a row with a small margin.

**(c)** A reader concludes from this table that the design should drop
miR-142(3p) and miR-146a. Give two reasons that conclusion is not supported by
this table. One of them should be about what the seven lines are.

**(d)** A margin is a statement about two lines *in this panel*. Suppose you
improved it from 1.2× to 1.7× by dropping a marker. Name two things that could
be true of the tissue a patient actually has which would make that improvement
worthless, and say which of the two this panel could in principle have caught
and which it could not.

---

## 4. One panel, two conventions, a factor of two

Fig. 4A is the same mixture experiment as Fig. 4B, read with a fluorescent
reporter instead of a killer. Three conditions were measured, each as a cell
count, for both lines:

| condition | HEK293 | HeLa |
|---|---|---|
| constitutive output (the ON ceiling) | 2368 | 3249 |
| constitutively-repressed output (the OFF floor) | 353 | 176 |
| circuit output | 605 | 2594 |

A natural thing to ask of this panel is: what fraction of the way to its
ceiling does the circuit drive each line, and how does the off-target line
compare with the target line?

**(a)** Compute that fraction for each line two ways — once as circuit ÷
constitutive, and once as (circuit − repressed) ÷ (constitutive − repressed).
Then form the HEK293-to-HeLa ratio under each convention. Keep three decimals.

**(b)** The two ratios differ by about a factor of two, from one panel, with
no biology in between. Say exactly what the second convention assumes that the
first does not, and which of the two you would report if you were writing the
methods section.

**(c)** The killing formula the session used divides by an achievable range
rather than by a raw ceiling. Say which of your two conventions that
corresponds to, and what would have to be true for the choice not to matter.

**(d)** A colleague says: "so the session's whole off-target result is a
bookkeeping artifact — pick the other convention and it halves." Say what
would have to be true for that to be right, and then say why it is not, given
that the comparison the session drew applies the *same* formula to both sides
of it.
