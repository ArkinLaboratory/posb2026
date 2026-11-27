<!--
title: Session 28 — Biosecurity and course review
subtitle: Home review guide. Worked examples, then questions to try. Answers are on a separate sheet.
session: 28
-->

# Review at home

These six questions revisit S21, S24, S25 and S28. They cover selected
late-course techniques, not every final-exam topic. S27 has its own guide.

Each worked example precedes a different question. Try it on paper before
opening the answer sheet. Numbers are illustrative unless a paper is named;
a calculator is fine. Keep enough digits to distinguish the two sides of a
comparison.

---

## 1. Does a fast driver insulate?

*S21: insulation by separating timescales.*

A driver relays an upstream signal to an output protein. Downstream binding
sites can change the free output's response. Better **insulation** means that
adding this load changes the response less. Relaxation time measures how
quickly the driver adjusts.

### Worked example

Suppose the upstream signal varies over **60 minutes**, and two possible
drivers relax in **1 minute** and **30 minutes** under the binding load.
Dividing the signal's variation time by the loaded driver's relaxation time gives

$$60/1=60,\qquad 60/30=2.$$

The one-minute driver has stronger separation. To test insulation, give
otherwise matched systems the same upstream input, with and without load.
Compare free-output time courses and final levels for each driver. Smaller
changes caused by the load support better insulation; the time ratio alone
does not measure those changes.

### Your turn

Now the upstream signal varies over **80 minutes**. Under the binding load,
driver A relaxes in **4 minutes** and driver B in **20 minutes**.

**(a)** For each driver, divide the signal's variation time by the driver's
relaxation time. Which
driver separates the timescales more strongly?

**(b)** How would you compare loaded and unloaded responses to test
insulation? Say what you would hold the same and what features of the
response you would measure.

**(c)** A designer hypothesizes that the faster driver will better insulate
the output from the load. How could the matched data test that hypothesis,
and why does the time ratio alone not establish it?

<div class="pagebreak"></div>

## 2. A pathway in one strain or two

*S24: Tsoi et al.'s model of metabolic division of labor.*

A two-step pathway turns a substrate into an intermediate and then a product.
One strain can carry both steps; in the split, two strains carry one step each
and the intermediate passes between them. The strains use distinct resources
and do not compete for them in this model. All values are illustrative and
use consistent normalized biomass and time units.

The model predicts greater total steady-state product yield for the split if

$$\frac{v_1v_2}{v^2+\epsilon_T v}>\theta_I,\qquad
\epsilon_T=\frac{\delta_{me}}{\eta}.$$

Here $v$ is the single-strain steady-state biomass; $v_1$ and $v_2$ are the
upstream and downstream biomasses in the split; $\eta$ is intermediate
exchange rate; $\delta_{me}$ is loss outside cells; and $\theta_I$ is the
model's productivity threshold. The comparison includes intermediate loss
in both configurations. The model also assumes passive exchange, well-mixed
conditions, excess substrate and steady-state enzyme levels; each split
population has half the single population's capacity. Biomasses and thresholds
are supplied here, so the task is to apply and interpret the criterion.

### Worked examples: two exchange conditions

For both A and B, use $v=0.324$, $v_1=v_2=0.378$ and $\eta=1$.

| Case | Outside loss $\delta_{me}$ | Supplied threshold $\theta_I$ |
|---|---:|---:|
| A | 0.001 | 1.166 |
| B | 0.5 | 1.041 |

For A, $\epsilon_T=0.001/1=0.001$, so

$$\frac{0.378^2}{0.324^2+0.001(0.324)}\approx1.357>1.166.$$

The model favors splitting. For B, $\epsilon_T=0.5/1=0.5$, so

$$\frac{0.378^2}{0.324^2+0.5(0.324)}\approx0.5352<1.041.$$

The model favors one strain. The threshold also changes between A and B;
transport and loss enter it separately. The verdict concerns predicted yield
under these assumptions. Measurements of growth, exchange and persistence
would test whether those assumptions describe a particular system.

<div class="pagebreak"></div>

### Your turn: case C

Use the same model with these different supplied biomasses and conditions:

| Quantity | Value |
|---|---|
| Single-strain biomass $v$ | 0.275 |
| Upstream and downstream biomasses $v_1$, $v_2$ | 0.371875 each |
| Intermediate exchange rate $\eta$ | 1 |
| Intermediate loss rate outside cells $\delta_{me}$ | 0.1 |
| Model threshold $\theta_I$ | 1.204, rounded |

The criterion is repeated here for the calculation:

$$\frac{v_1v_2}{v^2+\epsilon_T v}>\theta_I,\qquad
\epsilon_T=\frac{\delta_{me}}{\eta}.$$

**(a)** Calculate $\epsilon_T$ and the left side. Compare it with the supplied
threshold. Which design has the greater predicted product yield?

**(b)** Name one model assumption and one measurement that would test it.
Why does the predicted winner not settle the decision in a real system?

<div class="pagebreak"></div>

### Optional worked supplement: the supplied values for case C

This calculation explains the inputs to case C. There is no additional
exercise. Each enzyme has effective burden **1.25 per enzyme**. A single
strain carries both, so its total burden is $B=2.5$; each split strain carries
$B=1.25$.

Here $\mu$ is growth rate, $\mu_{\max}$ is growth without burden, $\delta_v$
is population loss rate, and $\rho$ is limiting biomass without that loss.
The assumed growth law and resilience give

$$\mu=\frac{\mu_{\max}}{1+B^2},\qquad
\frac{\mu_{\max}}{\delta_v}=10,\qquad
\frac{\delta_v}{\mu}=\frac{1+B^2}{10}.$$

Biomass is $\rho(1-\delta_v/\mu)$ when $\mu>\delta_v$, and zero otherwise.
The single capacity is $\rho=1$; each split capacity is $1/2$.
For the single strain,

$$\frac{\delta_v}{\mu}=\frac{1+2.5^2}{10}=0.725,\qquad
v=1(1-0.725)=0.275.$$

For each split strain,

$$\frac{\delta_v}{\mu}=\frac{1+1.25^2}{10}=0.25625,\qquad
v_1=v_2=\tfrac12(1-0.25625)=0.371875.$$

Both ratios are below one, so all three populations persist in this model.
For the threshold, the downstream processing term is $\alpha_2e_2=1$.
Case C uses exchange $\eta=1$ and outside loss $\delta_{me}=0.1$. Thus

$$\theta_I=\frac{\delta_{me}+\delta_{me}\eta/(\alpha_2e_2)+\eta v_2}
{\delta_{me}+\delta_{me}\eta/(\alpha_2e_2)+\eta v}$$

$$=\frac{0.1+0.1+0.371875}{0.1+0.1+0.275}
=\frac{0.571875}{0.475}\approx1.204.$$

These are the supplied biomasses and threshold. This calculation checks the
model's inputs; it does not validate its growth law or capacity assumptions
against a real culture.

<div class="pagebreak"></div>

## 3. Invasion and containment

*S25: inheritance bias, fitness and the limits of a local invasion test.*

An **allele** is a version of a gene at a locus. A model carrier has one drive
allele D and one wild-type allele W. Its reproductive cells are called gametes.
Assume every eligible W allele in a carrier is cut, then repaired as a D copy
with probability $h$ or as a resistant allele R with probability $1-h$.
Assume a mostly wild-type population with no pre-existing R.

Half the gametes inherit the original D. The other half inherit the repaired
copy: fraction $h$ of that half is D, and the rest is R. Thus

$$P(D)=\frac12+\frac h2=\frac{1+h}{2},\qquad
P(R)=\frac{1-h}{2}.$$

There are no W gametes under the complete-cutting assumption. Let $f$ be the
carrier's fitness relative to wild type, whose fitness is 1. The drive's
transmission from a rare carrier is favored when

$$f\frac{1+h}{2}>\frac12,\qquad\text{or}\qquad f(1+h)>1.$$

The comparison is with ordinary one-half inheritance, after allowing for
reduced reproduction. This is a local invasion condition, not a test of
where a population can spread.

### Worked example

At $f=0.9$ and $h=0.5$, the gamete fractions are $P(D)=0.75$ and $P(R)=0.25$.
After the fitness cost, $0.9(0.75)=0.675>0.5$, or equivalently
$f(1+h)=0.9(1.5)=1.35>1$. Invasion is favored in this model. Containment is
still an open question: the calculation contains no geography or migration.

### Your turn

Use the same assumptions with **$f=0.8$ and $h=0.4$**.

**(a)** Calculate both gamete fractions and the invasion multiplier. Is
invasion favored under this model?

**(b)** Does that result establish whether the drive remains within the
intended area? Name a quantity or observation needed to assess containment.

**(c)** Suppose some carriers do not cut their wild-type allele. Which gamete
outcome omitted by the model could now appear? Why would the two fractions
above no longer describe every carrier?

<div class="pagebreak"></div>

## 4. What can be removed together?

*S28: essentiality depends on the genetic background and conditions.*

### Worked example

Suppose genes A and B are known to supply the same essential function.
Deleting A leaves B to supply it; deleting B leaves A. Deleting both removes
the function. Each single deletion can be viable while the pair is not.
This is a synthetic-lethal pair. The known redundant function explains this
example; a colony-growth table alone would not identify that mechanism.

A viable deletion may also grow more slowly. “Can form a colony” and “grows
as well as the starting cell” are different outcomes.

### Your turn

In this hypothetical example, researchers test deletions of three genes, P, Q
and R, in one specified growth condition. The table reports colony formation
and, when colonies are found, doubling time. A dash means no doubling time was
obtained. Because the assay has finite sensitivity, a viable population can
go undetected; the absence of detected colonies does not prove that no viable
cell remains.

| Cell | Colony formation | Doubling time |
|---|---|---|
| No deletion | Yes | 40 min |
| P deleted | Yes | 50 min |
| Q deleted | Yes | 60 min |
| R deleted | Yes | 80 min |
| P and Q deleted | None detected | — |
| P and R deleted | Yes | 120 min |
| Q and R deleted | Not tested | — |

Select **all** statements justified by these observations. Give one
short reason for each selection or rejection.

1. No colonies were detected for the P-and-Q pair in this assay.
2. The P-and-R result shows colony formation, with slower growth than the R-only deletion.
3. The Q-and-R pair is known to be viable in this condition.
4. The P-and-Q observation establishes that P and Q supply the same function.
5. No detected P-and-Q colonies proves that no viable P-and-Q cell exists in any condition.

What further evidence would help distinguish surviving P-and-Q cells below
the assay's detection limit from a complete loss of viability?

<div class="pagebreak"></div>

## 5. A classifier on two input sets

*S28: error rates are conditional on the inputs and comparison labels.*

A DNA synthesis order asks a provider to make DNA. A screen compares its
encoded protein sequence with stored **references**, categorized as ordinary
or of concern. A **match** means sequence resemblance, not necessarily
identity. The rule returns **flag** or **no flag**; a flag routes the order
for review.

An **evaluation label** separately states whether the case warrants review.
Comparing the flag with that label gives an error category. A **miss** (false
negative) is no flag for a review-labeled case. A sequence match is evidence about resemblance. An error category also
needs a label someone assigned.

### Worked match and decision — a harmless analogy

In this harmless invented example, **review** means starch breakdown observed;
**no review** means not detected under the same assay condition.
Reference-family resemblance predicts the screen's output; the independent
activity measurement supplies the label.

| Step | What happens in this example |
|---|---|
| Input | An enzyme candidate is presented to the screen. |
| Reference comparison | Its closest family is not associated with starch breakdown. |
| Rule and output | The illustrative rule returns **no flag** for that comparison. |
| Separate assay and label | Starch breakdown was observed: **review**. |
| Evaluation | No flag + review label = **false negative under that label**. |

Similar patterns can accompany different activities; different sequences can
have related activities. This analogy teaches the bookkeeping. Biosecurity
review also requires context; these are invented observations, not results
from Wittmann.

### What does an adversarial evaluation ask?

An **adversarial evaluation** deliberately seeks difficult cases to expose
failures and inform repairs. Finding a failure in this stress set does not
establish its frequency among ordinary orders. Estimating that frequency
needs a sample representing a stated routine-use population.

Wittmann et al. (2025) compared original proteins, called **templates**, with
designed variants of them. They recorded software flags and used computation
to predict protein structure;
they did not build or test the generated proteins in a wet laboratory.
Predicted structure is a different quantity from the screen's sequence match,
and neither directly measures the protein's activity.

*Source: Wittmann et al., Science (2025), pp. 82–85. The worked case and the
counts that follow are invented teaching examples.*

<div class="pagebreak"></div>

### Calculating errors on two input sets

Each case below has a supplied comparison label: **review** or **no review**.
These are invented counts for an abstract classifier.

Sensitivity is flagged review cases divided by all cases labeled review.
The false-negative rate is unflagged review cases divided by all cases labeled
review. The false-positive rate is flagged no-review cases divided by all
cases labeled no review.

**Worked example.** In a different invented set, 10 cases are labeled review
and 8 of those are flagged; 20 are labeled no review and 3 of those are
flagged. Sensitivity is $8/10=80\%$; the false-negative rate is
$(10-8)/10=20\%$; and the false-positive rate is $3/20=15\%$. Each rate
uses the group named in its definition as the denominator.

**Now you.** Use the separate R and S sets below.

| Input set | Labeled review | Of those, flagged | Labeled no review | Of those, flagged |
|---|---:|---:|---:|---:|
| R | 20 | 18 | 80 | 8 |
| S | 40 | 20 | 20 | 2 |

**(a)** For each set, calculate sensitivity and the false-negative rate.
State the denominator in each calculation. Also calculate the false-positive
rate for each set.

**(b)** Would the R result alone establish performance on S? What does the
comparison of the two sets establish about a third set that has not been tested?

**(c)** The labels themselves may be disputed. How would that affect the
meaning of an error rate? Describe how you would evaluate a new input set and
state one limitation of that evaluation.

**(d)** Does a similarity score directly measure the relevant function of an
input? What additional evidence would be needed to make a functional claim?


<div class="pagebreak"></div>

## 6. What did building it establish?

*S28: construction, functional understanding and ongoing renewal.*

Here **autonomous renewal and division** means making new cellular machinery
and dividing without supplied machinery or physical division assistance.
Ordinary nutrient supply does not, by itself, defeat that definition.

### Worked comparison — a hypothetical culture

A culture starts from a living cell. Measurements show that its descendants
make new ribosomes and divide without physical assistance, in a supplied
nutrient medium. One retained gene has no assigned function.

The starting machinery was **inherited**. The measurements support **ribosome renewal
and division in that medium**, although they do not demonstrate construction
of the initial cell from nonliving components. **Functional understanding is
incomplete**, because the gene's role remains unassigned. These are three
different conclusions; needing nutrients does not make them contradictory.

### Your turn

Use each observation below to distinguish **what was initially inherited or
supplied**, **ongoing renewal and division**, and **functional understanding**.
If an observation does not answer one of those questions, say what is missing.

| Case | Observation |
|---|---|
| Cell reboot — Gibson et al. (2010) | A synthetic genome controlled a continuously self-replicating cell after introduction into an existing recipient cell. |
| Minimal cell — Hutchison et al. (2016) | A reduced genome supported growth in tested culture conditions. Of 473 genes, 149 lacked a specific assigned function. |
| Gaut et al. (2026), preprint | The reported five-generation experiment used supplied components, including ribosomes, and mechanically assisted division. |

**(a)** Compare the three cases using the distinctions above. Which claim
does each observation support, and which needs further evidence?

**(b)** A colleague says, “The cell is minimal, so it is contained.” Does
anything in the table establish that conclusion? What would containment
evidence have to address?

**(c)** A classifier agrees with its chosen labels on a test set. Does that
settle who should choose the labels or who bears the cost of a missed case?
Name one technical question and one governance question that remain.

*Sources: Gibson et al., Science (2010); Hutchison et al., Science (2016);
Gaut et al., bioRxiv (2026), not certified by peer review.*

<div class="pagebreak"></div>

## Reference: reading actual protein sequences

*This is the lecture's real GFP example. It adds no exercise to the six above.*

Andersen et al. (1998) studied variants of **GFP**, green fluorescent protein.
The two below have a common fluorescent-protein body and different extensions
at its end. Each letter is one amino acid, a building block in the protein
chain. The displayed sequences are the complete **13-amino-acid extensions**,
not the whole proteins.

| Reporter | Published extension at the protein's end |
|---|---|
| GFP(AAV) | `RPAANDENYAAAV` |
| GFP(ASV) | `RPAANDENYAASV` |

Comparing either fragment with itself gives **13/13 identical positions**.
Comparing AAV with ASV gives **12/13**: position 12 is A in the first and S in
the second. This counts matching letters in the displayed fragment. It is
not a screening score, a threshold or a statement about an entire DNA order.

The sequence relationship is easy to recognize. What does it tell us about
the reporter's behavior? The paper supplies a separate measurement. In its
**E. coli** experiment, fluorescence was followed while new protein production
was negligible. The reported apparent mature-GFP half-lives were about
**60 minutes for AAV** and **110 minutes for ASV**. A half-life is the time for
the signal to fall by half under the fitted decay model. These estimates use
the reported 10–80 minute fit interval; they are not a new fit to the whole
plotted series.

The extension is a handle that protein-degrading machinery recognizes, and
changes in its last three residues change how fast it is recognized. The paper
also reports two further variants on the same body, GFP(LAA) and GFP(LVA),
both at about 40 minutes, and the untagged parent GFPmut3*, which is stable
for weeks.

Those four numbers are the reason a similarity rule is hard to set. AAV and
ASV differ at one position and their lifetimes differ about twofold. LAA and
LVA also differ at one position and behave the same. So no similarity
threshold separates the pairs that behave differently from the pairs that do
not. And since three residues in roughly 250 carry the behavior, a protein
sharing only those three would behave the same while matching almost nothing
else — which whole-sequence comparison cannot see.

The measured persistence depends on the experimental context; it is not a fixed
lifetime that can be read from the sequence alone. An exact short-fragment
match also does not establish the identity or function of the whole protein.

These are actual sequences and measurements from Andersen. No biosecurity
screening flags were measured for them in this example. The invented starch
example supplies a separate activity standard to teach error counting;
Wittmann supplies the lecture's actual biosecurity-screening results.

*Source: [Andersen et al., Applied and Environmental Microbiology (1998),
pp. 2243–2245 and Fig. 3A](https://doi.org/10.1128/AEM.64.6.2240-2246.1998).
The lecture displays the original fluorescence plot.*
