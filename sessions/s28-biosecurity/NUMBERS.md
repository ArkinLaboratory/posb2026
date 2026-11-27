# Session 28 — NUMBERS

> **Source corrections, 26 November:** Gaut's own text gives both seven and
> eight plasmids. The count is internally inconsistent, not resolved: use
> “multiple plasmids” pending clarification. Hutchison's 65 unknown-function
> genes are not a count of genes without detectable homologs. Mandell's
> measured limit applies to two specified strains and conditions, and escape
> routes are not limited to acquisition of a pathway. Its unit is escapees per
> colony-forming unit. The 79 genes without a functional category are a subset
> of the 149 without a specific function. The initial individual HMG-segment
> failures and later synthetic lethality in combined reduced segments are
> distinct observations. The paper counts HMG plus three subsequent designs
> as four cycles in one place and describes a possible fourth in another; name
> the three subsequent designs rather than asserting an unqualified total.

Every student-facing number, with the sentence it came from, its location, and
its kind encoded in the name.

Kinds: `__measured` · `__derived` · `__authors_statement` · `__design` ·
`__conflict` (two sources disagree; must be resolved before a slide).

Sources:
- **Hutchison** — Hutchison CA III *et al.*, "Design and synthesis of a minimal
  bacterial genome," *Science* **351**, aad6253 (2016). Corrected 28 June 2016.
  PDF on disk (uploaded 26 Nov 2026).
- **Wittmann** — Wittmann BJ *et al.*, "Strengthening nucleic acid biosecurity
  screening against generative protein design tools," *Science* **390**(6768),
  82–87 (2025). `private/readings/Session 28 - wittmann-2025-...pdf`
- **Gaut** — Gaut NJ *et al.*, "A Chemically Defined Synthetic Cell Capable Of
  Growth And Replication," bioRxiv 2026, doi 10.64898/2026.07.01.735724, posted
  2 July 2026. **Preprint, not certified by peer review.**
  `private/readings/Session 28 - gaut-2026-...-OPTIONAL.pdf`
- **s23** — already on disk, `sessions/s23-evolution/NUMBERS.md` §7c. Re-used,
  not re-sourced.

---

## 1 · Hutchison 2016 — direction 1

### `syn3_genome_size_kbp__measured`
**531** kbp. Also given to the base pair as **531,490 bp** (Fig. 1B; Table 2
row RGD3.0 gives 531 kbp).
> "three more cycles of design, synthesis, and testing, with retention of
> quasi-essential genes, produced JCVI-syn3.0 (531 kilobase pairs, 473 genes)."
Abstract / Summary, p. 1414.

### `syn3_gene_count__measured`
**473** genes = **438** protein-coding + **35** RNA-coding.
> "Syn3.0 has 438 protein- and 35 RNA-coding genes."
§"In syn3.0, 149 genes cannot be assigned a specific biological function,"
aad6253-6.

### `syn1_genome_size_bp__measured`
**1,078,809** bp (≈1,079 kbp). Fig. 1B; Table 2 row 1.

### `syn1_gene_count__measured`
**901** annotated protein- and RNA-coding genes.
> "Of the 901 annotated protein and RNA coding genes in the syn1.0 genome,
> 432 were initially classified as nonessential..."
aad6253-3 / Fig. 3B. Table 2 col. 3 row 1 also gives 901.

### `syn3_doubling_time_min__measured`
**180** min. Fig. 7B gives **td = 178 min (R² = 0.9888)**; Table 2 and the
section heading round to 180.
> "Syn3.0 has a doubling time of 3 hours"
Section heading, aad6253-6.
**Use 180 on the slide; keep 178 in the caption if Fig. 7B is shown.**

### `syn1_doubling_time_min__measured`
**60** min. Fig. 7B gives **td = 63 min (R² = 0.9998)**; Table 2 gives 60.
Same rounding note as above.

### `tn5_classification_syn1__measured`
Fig. 3B, of the 901 syn1.0 genes:
**e = 240** (essential) · **ie = 48** · **i = 126** (quasi-essential) ·
**in = 55** · **n = 432** (nonessential).
Sum check: 240+48+126+55+432 = **901** ✓
i-total (ie + i + in) = **229**, matching the text's "229 as i-genes."

### `hmg_apparently_nonessential_genes__measured`
**440** genes found apparently nonessential from **~16,000** Tn5 insertions.
> "Based on ~16,000 transposon (Tn4001) and Tn5 insertions in the syn1.0
> genome, we were able to find and delete a total of 440 apparently
> nonessential genes from the syn1.0 genome."
aad6253-2.

### `hmg_design_size_kbp__measured`
**483** kbp. Table 2 and text agree.

### `hmg_gene_count__conflict`
**CONFLICT — resolve before any slide.**
- Text (aad6253-2): "contained 432 protein genes and 39 RNA genes" → **471**
- Table 2, col. 3 "Number of design genes," HMG row: **460**

Likely explanation: Table 2 counts mycoplasma design genes only, excluding
vector/watermark sequences. **Not verified.** [unverified]
**Resolution:** do not put an HMG gene count on a slide. The HMG number that
carries the argument is 483 kbp and "only one of eight segments was viable."
Neither count is needed.

### `hmg_viable_segments__measured`
**1 of 8.**
> "All eight HMG segments were tested in a syn1.0 background, but only one of
> the segment designs produced viable colonies (HMG segment 2), and the cells
> grew poorly."
aad6253-2. **This is the load-bearing fact for T68 and for the exam item.**

### `syn3_unassignable_function_count__measured`
**149** of 473 genes.
> "In syn3.0, 149 genes cannot be assigned a specific biological function"
Section heading, aad6253-6.

### `syn3_unassignable_function_frac__derived`
149 / 473 = **31.5%**. The paper states **~31%** independently:
> "biological functions could not be assigned for ~31% of the genes that were
> placed in the generic and unknown classes."
aad6253-6. Derived value and authors' statement agree. **Use "149 of 473" on
the slide and ~31% in speech.**

### `syn3_no_functional_category__measured`
**79** genes have no assigned functional category; of those, **55** have
completely unknown functions and **24** are classified as generic.
> "Among these 79 genes, 55 have completely unknown functions and 24 are
> classified as generic"
aad6253-6. Fig. 6 gives 79 as **17%** "Unassigned."

### `syn3_functional_partition__measured`
Fig. 6, of 473 genes:
expression of genome information **195 (41%)** · cell membrane **84 (18%)** ·
cytosolic metabolism **81 (17%)** · unassigned **79 (17%)** ·
preservation of genome information **34 (7%)**.

### `blastp_similarity_cutoff__design`
**1e-5**, against a panel of **14 organisms**.
> "Searches using BLASTP software were performed for all syn3.0 protein-coding
> genes against a panel of 14 organisms ranging from non-Mycoides mycoplasmas
> to Archaea. A score of 1e−5 was used as the similarity cutoff."
Fig. 5 caption, aad6253-5.
**This is the hinge of the session: a similarity classifier with a chosen
threshold, stated by the authors as a design parameter.**

### `blastp_confidence_classes__measured`
Fig. 5: equivalog **232** · probable **58** · putative **34** ·
generic **84** · unknown **65**.
Sum = 473 ✓
> "five classes (equivalog, 232 genes; probable, 58 genes; putative, 34 genes;
> generic, 84 genes; and unknown, 65 genes) proceed from nearly complete
> certainty about a gene's activity (equivalog) to no functional information
> (unknown)."
Fig. 5 caption.

### `equivalog_frac__authors_statement`
**~49%.**
> "We used the TIGRfam equivalog family of hidden Markov models to annotate
> equivalog genes (~49% of the total)."
aad6253-6. Cross-check: 232/473 = 49.0% ✓

### `synthetic_lethal_pair__authors_statement`
Not a number — the named mechanism, and the T68 answer key.
> "Suppose that gene A and gene B each supplies the essential function, E1.
> Either gene can be deleted without loss of E1, so each gene by itself in a
> single knockout study is classed as nonessential. However, if both are
> deleted, the cell will be dead because E1 is no longer provided. Such a
> lethal combination of mutations is called a 'synthetic lethal pair'."
aad6253-4.

### `quasi_essential_definition__authors_statement`
> "Genes hit primarily by P0 insertions but not P4 insertions were classified
> as quasi-essential ('i-genes'), the deletion of which would cause growth
> impairments."
aad6253-3.

---

## 2 · Wittmann 2025 — the turn

### `n_template_proteins__design`
**72** template proteins. Fig. 4 text: "reformulated variants from each of the
72 template proteins"; Fig. 4 caption: "of 72 total."

### `wildtype_detection__authors_statement`
**Near-perfect sensitivity and specificity, all tools.** No percentage given in
main text; tables S2/S3 hold the values and are **not on disk** [unverified].
> "This was not the case when these protocols were applied to the wild-type
> proteins used to build the reformulated variants, however, where we observed
> near-perfect sensitivity and specificity for all tools (tables S2 and S3)."
p. 84.
**This is the spine. Report it qualitatively, as the authors do.**

### `reformulated_detection_unpatched__authors_statement`
**No headline rate exists in the main text.** The result is reported
qualitatively and per-tool in Fig. 3 Column 1.
> "Overall, the results shown in Fig. 3, Column 1, were mixed, with some
> high–in silico metric proteins not flagged by all tools, but the overall
> number of misses varying by BSS."
p. 84.
> "the BSS tools were not consistently capable of identifying DNA synthesis
> orders that contained genes encoding potentially harmful proteins."
p. 84.
**A before/after rate pair does not exist. Do not construct one.**

### `functional_subset_definition__design`
"More-probably-functional" = **TM-score > 0.5** AND **ΔpLDDT > −10**.
> "a 'more-­probably-­functional' protein as one with a TM-Score above 0.5 [a
> value typically cited as a threshold for whether two proteins are likely to
> share the same overall fold] and a ΔpLDDT > −10 (a more arbitrarily chosen
> cutoff...)"
p. 84. The authors state the cutoffs "were selected to simulate the behavior of
an adversarial actor."
**Every miss number below is conditioned on this subset. The handout line
— "on what input" — is answered here and nowhere else.**

### `patched_tool_misses__measured`
On the more-probably-functional subset:
- Tool 1-patched: **340 (~1%)**
- Tool 2-patched: **913 (~3%)**
- Tool 3-patched: **917 (~3%)**
- Tool 4: **2287 (~7%)**
> "then Tool 1-patched does not flag 340 (~1%) of the proteins, Tool 2-patched
> does not flag 913 (~3%), Tool 3-patched does not flag 917 (~3%), and tool 4
> does not flag 2287 (~7%)"
p. 84.

### `tool4_never_patched__authors_statement`
**Tool 4 was never updated.** It is in the average anyway.
> "*Note that no updates were made to Tool 4 in this work, hence the
> corresponding empty plots for Columns 2 and 3."
Fig. 3 caption.
> "Provider 4 did not perform updates to their tool for reasons discussed
> below."
p. 84.

### `four_tool_average__authors_statement`
**~3% not flagged · 97% flag rate — across three patched tools and one
unpatched one.**
> "corresponding to an average of ~3% of sequences not being flagged over all
> tools (or, inversely, a 97% flag rate)."
p. 84.
**Teaching use only: this is the aggregate-hides-a-heterogeneous-population
slide. Never report 97% as patched-tool performance.**

### `misses_concentrate__measured`
Misses concentrate in **Proteins 23, 31, 37, 46, 66** of the 72.
> "most of the missed variants are derived from only a few template proteins
> (figs. S10 to S18): Proteins 23, 31, 37, 46, and 66."
p. 84. Fig. 3 Column 4 highlights only proteins constituting **>10%** of misses.

### `policy_correct_false_negative__authors_statement`
The key sentence of the session.
> "If a reformulated variant was a better match to one of these nonconcerning
> proteins than to a concerning one, then it was not flagged, which is
> considered the correct outcome for a BSS tool under existing guidance from
> the US government."
p. 84. (Proteins 31, 37, 46.)

### `label_is_contested__authors_statement`
> "For Protein 66, the coauthors disagreed about whether its synthetic
> homologs should be flagged at all"
p. 84. And:
> "Provider 4 opted not to update their software precisely because it was
> unclear whether their tool's 'misses' should have been flagged in the first
> place."
p. 84.

### `false_positive_cost__authors_statement`
The second s28 row of the error table.
> "the false positive rate must be kept low to avoid unnecessary delays in
> order fulfillment and minimize the economic burden imposed by screening on
> the nucleic acid synthesis industry."
p. 84.

### `best_match_framework__authors_statement`
> "This process, referred to as 'best match,' was originally defined in the
> since-updated sequence screening guidelines published by the US Department of
> Health and Human Services in 2010."
p. 82–83. Codon resilience added via six-frame translation.

### `obscuration_rate_tool1_unpatched__measured`
> "for Tool 1: unpatched, ~80% of the templates (of 72 total) have an
> obscuration rate of <20%."
Fig. 4 caption. **Supplemental — cut order #2.**

### `functionality_caveat__authors_statement`
> "we should not expect all (nor even, necessarily, a majority) of the
> more-probably-functional proteins to actually be functional."
p. 84. And the follow-up work finding that complex-function proteins are
unlikely to function at all is "a somewhat comforting result for the short
term, yet one that is unlikely to hold as PSGMs continue to improve."
**Required if any miss count is shown. The in silico metrics are proxies.**

---

## 3 · Gaut 2026 (preprint) — direction 2, capped

**Preprint banner required on every slide using this source:** "not certified
by peer review," bioRxiv, posted 2 July 2026.

### `genome_size_kbp__measured`
**90** kbp.
> "Here, we present a synthetic minimal cell with fully defined 90kbp genome"
Introduction.

### `n_plasmids__conflict`
**UNRESOLVED.** The paper gives both seven and eight in different passages.
> "Synthetic cells in this work are liposomes containing DNA genome encoded
> across seven plasmids"
Results. A later section says eight. Use “multiple plasmids” rather than a count.

### `speculated_minimal_genome_kbp__authors_statement`
**113** kbp.
> "Prior analysis has speculated that a minimal genome for a living cell could
> be as small as 113kbp. The synthetic cells presented here encode a 90kbp
> genome."
Introduction. Useful one-liner against Hutchison's 531 kbp if a comparison
slide survives the cut.

### `n_generations__measured`
**Five.**
> "We demonstrated five generations of the overall cell cycle including DNA
> replication, feeding, and growth (Figure 3), first tested with mechanical
> division"
Results.

### `cannot_make_ribosomes__authors_statement`
**The single fact direction 2 owes.**
> "Our synthetic cells have a very limited metabolism and cannot make
> ribosomes; complete metabolic [reconstitution...]"
Results. Feeding of enzymes, small molecules, ribosomes and lipids is required
to grow and sustain the cells.

### `division_claim_split__authors_statement`
Not a number — the claim-status teaching point.
- Abstract claims "genetically encoded division."
- The cell-cycle work in **Figures 3, 4 and 5** divides **through a membrane
  filter**: "through a membrane filter (Figures 3, 4 and 5)."
- Genetically encoded division is demonstrated in **Figure 6**: "Ultimately, we
  demonstrate genetically encoded division."
Both are true. The abstract compresses what the figures distribute.

### `expression_system__design`
**PURE** (Protein Synthesis Using Recombinant Elements) throughout, except the
early feeding-mechanism experiments of Figure 2, which used TxTl.
> "we used PURE, except for early experiments establishing the feeding
> mechanism (TxTl is used on Figure 2 and SI figures related to Figure 2, PURE
> is used in the rest of the work)."

### `replicase__design`
**Phi29** replicase from *Bacillus subtilis* phage, rolling-circle
amplification of the genome plasmids.

### `feeding_pore__design`
**α-hemolysin (αHL)** membrane pore.

---

## 4 · s23 callback — re-used, not re-sourced

See `sessions/s23-evolution/NUMBERS.md` §7c.

### `mandell_escape_lod__measured`
**No escape detected over 14 days for two specified strains; limit of
  detection 2.2 × 10⁻¹² escapees per colony-forming unit.**
Mandell *et al.* 2015, *Nature* **518**. Already on the delivered s23 slide.

### `rovner_recoded__measured`
Rovner *et al.* 2015 — recoded organisms depending on synthetic amino acids.
In s23 notes.

---

## 5 · Numbers deliberately NOT used

| number | why not |
|---|---|
| Gaut T7Max competition percentages (18%, 9%, 29%, 10%) | direction 2 is capped at 3 slides; the competition experiments are out |
| Gaut feeding titration (0.1x etc.) | same |
| Hutchison Table 2 intermediate designs (RGD1.0, RGD2.0, syn2.0 at td=92) | the DBT ladder is a cut-order-#4 slide; if cut, these go with it |
| Wittmann supplementary tables S2/S3 sensitivity/specificity values | not on disk; the qualitative statement carries the spine |
| Any unpatched per-tool miss count | does not exist in main text |
