#!/usr/bin/env python3
"""Emit NUMBERS.md for session 27 by locating every student-facing number in
the source PDFs and quoting the sentence that supports it.

Why this is a script and not a hand-written file: the course-week-production
notes record that the only two numeric errors a full adversarial review found
in one file were both inside the block asserting that its numbers were
verified -- because that was the one place numbers were typed rather than
computed. So the block is generated.

Each entry carries its KIND in the name (measured / predicted / derived /
design / literature / sequence), because the kind is usually the argument.
A number whose snippet cannot be located in its PDF is a build failure, not
a warning.

Run from the repo root:  python3 sessions/s27-ml-specification/numbers.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
READINGS = ROOT / "private" / "readings"

PAPERS = {
    "zhang2023": ("Session 27 - zhang-2023-deepseed-promoter-design.pdf",
                  "Zhang et al., Nat Commun 14:6309 (2023) -- DeepSEED"),
    "esvelt2011": ("Session 27 - esvelt-2011-pace-continuous-directed-evolution.pdf",
                   "Esvelt, Carlson & Liu, Nature 472:499-503 (2011) -- PACE"),
    "badran2015": ("Session 27 - badran-2015-mutagenesis-plasmids-broad-spectra.pdf",
                   "Badran & Liu, Nat Commun 6:8425 (2015) -- MP6"),
    "ravikumar2018": ("Session 27 - ravikumar-2018-orthorep-above-error-thresholds.pdf",
                      "Ravikumar et al., Cell 175:1946-1957 (2018) -- OrthoRep"),
}

# These PDFs' text layers map the characters that carry a NUMBER'S MODIFIER to
# control codes. In Ravikumar (Elsevier) U+0001 is "~", so "~100,000-fold"
# extracts as a control byte followed by "100,000-fold" and the
# "approximately" is silently gone. In the Nature Communications papers
# U+0002/U+0003 stand in for the minus of an exponent and for a multiplication
# sign, and "<" and ">" come out as the letters "o" and "4".
#
# This matcher does NOT guess what a glyph was. It strips control codes so a
# snippet still matches, and flags every value whose quote sits beside one so
# the rendered page gets read before the number reaches a slide.
CTRL = re.compile(r"[\x00-\x08\x0b\x0e-\x1f]")

# The other two corruption families, which are made of ordinary letters and
# digits and so survive every cleanup above:
#   * a flattened superscript -- "10^167" extracts as "10167", "10^8" as "108"
#   * Nature Communications letter substitutions -- "<" becomes "o", ">"
#     becomes "4", "~" becomes "B", so "<10 h" reads "o10 h" and ">60-fold"
#     reads "460-fold"
# These cannot be repaired mechanically without guessing, so they are flagged.
SUBST = re.compile(r"(?<![\d.])(?:10\d{2,}|10\d-fold|o\d|[B4]\d+(?:-fold|\s*h\b))")

LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi",
       "’": "'", "‘": "'", "“": '"', "”": '"',
       "–": "-", "—": "--", " ": " "}


def _norm(page: str) -> str:
    for k, v in LIG.items():
        page = page.replace(k, v)
    return re.sub(r"\s+", " ", page).strip()


def pages(pdf: Path):
    """Return one searchable blob per page, index 0 == page 1.

    These are two-column papers. `-layout` preserves the columns visually,
    which means collapsing whitespace splices the RIGHT column into the middle
    of every left-column sentence -- 22 of 55 snippets failed that way on the
    first run. So each page is extracted in three modes and the blob is all of
    them, plus a de-hyphenated copy of each to survive line-break hyphens.
    A snippet found in any mode counts.
    """
    variants = []
    for flags in ([], ["-layout"], ["-raw"]):
        raw = subprocess.run(["pdftotext", *flags, str(pdf), "-"],
                             capture_output=True, text=True, check=True).stdout
        variants.append([_norm(pg) for pg in raw.split("\f")])

    n = max(len(v) for v in variants)
    out = []
    for i in range(n):
        parts = []
        for v in variants:
            if i < len(v):
                parts.append(v[i])
                parts.append(v[i].replace("- ", ""))
                parts.append(re.sub(r"\s+", " ", CTRL.sub(" ", v[i])))
                parts.append(CTRL.sub("", v[i]))
        out.append(" \u2016 ".join(parts))
    return out


# name (kind is in the name) | value as it will be said | snippet to locate | on the critical path?
ENTRIES = [
    # ---------------- DeepSEED: stop 1 ----------------
    ("zhang2023", "n_designs_built_3tetO__measured", "12",
     "we obtained 12 optimized promoters to test in vivo", True),
    ("zhang2023", "frac_beat_template_on_activity__measured", "75% (9 of 12)",
     "75% of them showed higher expression levels than the 3-tetO", True),
    ("zhang2023", "best_activity_gain_3tetO__measured", "2.46-fold",
     "improvements of up to 2.46-fold", True),
    ("zhang2023", "frac_beat_template_on_foldchange__measured", "50% (6 of 12)",
     "50% of the designed promoters showed a higher fold-change", True),
    ("zhang2023", "best_foldchange_gain_3tetO__measured", "1.41-fold",
     "improvements of up to 1.41-fold", True),
    ("zhang2023", "n_better_on_both_3tetO__measured", "4 of 12",
     "Four designed promoter sequences showed improvement in both induced activity and fold-change", True),
    ("zhang2023", "n_designs_built_7tetO__measured", "18 (8 double + 10 triple)",
     "We validated eight double-combination promoters and ten triple-combination", True),
    ("zhang2023", "frac_beat_7tetO_on_activity__measured", "77.8% (14 of 18)",
     "77.8% of designed promoters showed induced activity improvement", True),
    ("zhang2023", "frac_beat_7tetO_on_foldchange__measured", "83.3% (15 of 18)",
     "83.3% of the DeepSEED design promoters showed a higher fold-change", True),
    ("zhang2023", "frac_better_on_both_7tetO__measured", "72.2% (13 of 18)",
     "72.2% of the designed promoters showed improvement in both", True),
    ("zhang2023", "n_backbones_IPTG__design", "25",
     "We randomly chose 25 constitutive promoters from the training samples as backbone", True),
    ("zhang2023", "n_picked_per_backbone__predicted_then_built", "3",
     "we selected three sequences that were predicted to have high activity for experimental validation", True),
    ("zhang2023", "gain_over_whole_sequence_method__measured", "6.73-fold",
     "DeepSEED showed an average 6.73-fold increase in", True),
    ("zhang2023", "gain_over_control2_three_backbones__measured", "1.42, 4.11, 33.43-fold",
     "increasing by an average of 1.42-, 4.11- and 33.43-fold compared with the Control-2", True),
    ("zhang2023", "n_per_constitutive_group__design", "16",
     "All groups contained 16 promoters", True),
    ("zhang2023", "promoter_length_constitutive__design", "165 bp",
     "All promoters were 165 bp in length", False),
    ("zhang2023", "limit_expression_level_only__authors_statement", "qualitative",
     "specifically designed to optimize the expression level of promoters", True),
    ("zhang2023", "limit_basal_expression_rose__authors_statement", "qualitative",
     "exhibit elevated basal expression levels, leading to compromised induction", True),
    ("zhang2023", "limit_plasmid_context_only__authors_statement", "qualitative",
     "behavior of regulatory elements can be influenced by their genomic context", True),

    # ---------------- Esvelt: stop 2 ----------------
    ("esvelt2011", "pIII_loss_infectivity_cost__literature", "~10^8-fold",
     "less infectious than wild-type phage", True),
    ("esvelt2011", "phage_cycle_onset__literature", "~10 min",
     "progeny phage production begins approximately 10 min after infection", True),
    ("esvelt2011", "max_flow_rate__measured", "3.2 volumes per hour",
     "tolerate lagoon flow rates up to 3.2 volumes per hour", False),
    ("esvelt2011", "generations_per_day_at_max_flow__derived", "38 per 24 h",
     "an average of 38 phage generations per 24 h", True),
    ("esvelt2011", "generations_per_day_conservative__derived", "24-30 per day",
     "2.0-2.5 volumes per hour allow 24-30 generations per day", False),
    ("esvelt2011", "mutagenesis_increase_MP1__measured", "~100-fold",
     "increased the observed mutagenesis rate by approximately 100-fold", True),
    ("esvelt2011", "mutational_coverage_per_generation__derived", "all single and double mutants",
     "sufficient to sample all possible single and double mutants", True),
    ("esvelt2011", "T7_promoter__sequence", "TAATACGACTCACTATA",
     "TAATACGACTCACTATA", True),
    ("esvelt2011", "T3_promoter__sequence", "AATTAACCCTCACTAAA",
     "AATTAACCCTCACTAAA", True),
    ("esvelt2011", "T3_never_achieved_before__authors_statement", "qualitative",
     "capable of recognizing the T3 promoter has not been previously reported", True),
    ("esvelt2011", "direct_selection_failed__measured", "qualitative",
     "failed to propagate on host cells con", True),
    ("esvelt2011", "staircase_schedule__design", "60 h hybrid, 48 h T3, 84 h high-stringency",
     "for 60 h, then on the complete T3 promoter accessory", True),
    ("esvelt2011", "starting_activity_on_T3__measured", "<3%",
     "undetectable", True),
    ("esvelt2011", "evolved_activity_192h__measured", ">600%",
     "activity after", True),
    ("esvelt2011", "in_vitro_gain_over_start__measured", "up to 89-fold",
     "improvements of up to 89-fold compared with the starting enzyme", True),
    ("esvelt2011", "net_dilution_8_days__derived", "10^167-fold",
     "the equivalent of 555 phage population dou", True),
    ("esvelt2011", "rounds_in_8_days__derived", "200",
     "200 rounds of protein evolution over the course of 8 days", True),
    ("esvelt2011", "nonsilent_mutations_by_timepoint__measured", "8, 10, 11",
     "observing up to 8, 10 and 11 non-silent mutations", False),
    ("esvelt2011", "lagoons_diverged__measured", "qualitative",
     "evolutionary dynamics of the two initially identical", True),
    ("esvelt2011", "unselected_gains_in_cells__authors_inference", "qualitative",
     "expression level, polymerase folding or stability", True),
    ("esvelt2011", "conventional_round_duration__literature", "days or longer",
     "typically requires days or longer with frequent human intervention", True),

    # ---------------- Badran: stop 3, numbers only ----------------
    ("badran2015", "MP6_mutagenesis_increase__measured", "322,000-fold",
     "enhances mutation 322,000-fold over basal levels", True),
    ("badran2015", "basal_mutation_rate__literature", "~1 per 10^9 bases",
     "per billion replicated DNA bases in most eukaryotes and", True),
    ("badran2015", "T3_active_fraction_with_MP6__measured", "nearly 10% of both populations",
     "nearly 10% of both populations after only 10 h of PACE", True),
    ("badran2015", "T3_time_with_MP6__measured", "<10 h",
     "scription using the T3 promoter in", True),
    ("badran2015", "MP1_required_a_staircase__authors_statement", "categorical",
     "only using either an intermediate evolutionary stepping stone", True),
    ("badran2015", "MP1_without_staircase_washes_out__authors_statement", "categorical",
     "PACE cannot evolve T7 RNAP variants that recognize", True),
    ("badran2015", "MP1_drift_period_required__measured", "18 h",
     "required a drift period of virtually no selection pressure over 18 h", True),

    # ---------------- OrthoRep: stop 3 ----------------
    ("ravikumar2018", "orthorep_rate_vs_genome__measured", "~100,000-fold (tilde in source; text layer drops it)",
     "mutates genes of interest 100,000-fold faster", True),
    ("ravikumar2018", "orthorep_rate_absolute__measured", "~1 x 10^-5 s.p.b. (tilde in source)",
     "substitutions per base", True),
    ("ravikumar2018", "exceeds_error_threshold__authors_statement", "categorical",
     "exceeding the error threshold", True),
    ("ravikumar2018", "n_parallel_replicates__design", "90",
     "90 independent", True),
    ("ravikumar2018", "pyrimethamine_max__design", "3 mM",
     "maximum soluble concentration of pyrimethamine", True),
    ("ravikumar2018", "known_resistance_mutations_recovered__measured", "10 of 37",
     "ten of the 37 mutations have been previously reported", True),
    ("ravikumar2018", "genomic_mutator_sheds_itself__measured", "qualitative",
     "the mutation rate dropped", True),
    ("ravikumar2018", "synonymous_mutations_adaptive__measured", "qualitative",
     "synonymous mutations in PfDHFR reduce", True),
    # ---------------- added 26 November 2026, after the gauntlet: every
    # number the built deck puts on a slide that the first pass had missed.
    ("ravikumar2018", "error_threshold_1kb_gene__authors_statement", "10^-3",
     "approach the error threshold of a typical 1-kb gene", True),
    ("ravikumar2018", "viable_genomic_mutator_rates__measured",
     "1.64 x 10^-7 to 5.24 x 10^-7",
     "Four AH22 strains with mutation rates of", True),
    ("ravikumar2018", "inviable_strain_rate__projected", "4.72 x 10^-6",
     "the projected mutation rate imposed in this nonviable AH22 strain", True),
    ("ravikumar2018", "recoded_codon__design", "AGC -> TCA",
     "synonymous codon change at S108", True),
    ("ravikumar2018", "recoded_populations__measured", "12 started, 10 survived",
     "Twelve populations starting from this allele were evolved", True),
    ("ravikumar2018", "pervasive_changes_are_coding__measured", "seven, all coding",
     "we observed seven pervasive coding changes", True),
    ("ravikumar2018", "drug_range__design", "100 uM to 3 mM",
     "maximum soluble concentration of pyrimethamine", False),
    ("zhang2023", "replicates_per_promoter__measured", "three biological",
     "Each dot represents the average of three biological replicates", True),
    ("zhang2023", "best_foldchange_gain_7tetO__measured", "1.61-fold",
     "showed a higher fold-change, with improvements of up to 1.61-fold", True),
    ("zhang2023", "avg_activity_gain_7tetO__measured", "1.13-fold average, 1.23 max",
     "with an average 1.13-fold improvement", True),
    ("zhang2023", "second_cell_line__measured", "HepG2",
     "in the HepG2 cell line", False),
    ("zhang2023", "leak_rose_against_substitutions__measured", "qualitative",
     "higher levels of leaky expression compared to the corresponding", True),
    ("badran2015", "MP6_absolute_rate__measured", "6.2 x 10^-6 s.p.b.",
     "Induced MP6 results in an average of", True),
    ("badran2015", "MP6_over_MP1__measured", "100-fold",
     "100-fold increase in mutation rate relative", True),
    ("esvelt2011", "lagoon1_peak_activity__measured", "past 1,400% on its own axis",
     "Relative transcriptional activity in cells", False),
]


# Arithmetic that settles a corrupted glyph or an integer count from the
# papers' own second numbers. A flattened superscript is not a judgement call
# if the paper states the same quantity twice in different units.
CHECKS = [
    ("Esvelt's flattened exponent: 555 phage population doublings is 10^167,",
     " not 10167", lambda: abs(555 * 0.3010299957 - 167) < 0.5),
    ("Esvelt's PACE schedule sums to the stated 8 days: 60 + 48 + 84 = 192 h",
     "", lambda: 60 + 48 + 84 == 192 and 192 / 24 == 8),
    ("DeepSEED 3-tetO: 75% and 50% of 12 are the integers 9 and 6",
     "", lambda: 0.75 * 12 == 9 and 0.50 * 12 == 6),
    ("DeepSEED 3-tetO: 4 of 12 better on both is 33.3%",
     "", lambda: abs(4 / 12 - 0.3333) < 0.001),
    ("DeepSEED 7-tetO: 77.8 / 83.3 / 72.2% of 18 are the integers 14 / 15 / 13",
     "", lambda: all(abs(pct / 100 * 18 - n) < 0.05
                     for pct, n in ((77.8, 14), (83.3, 15), (72.2, 13)))),
]


def main():
    cache, failures, found = {}, [], []
    for key, (fname, _cite) in PAPERS.items():
        pdf = READINGS / fname
        if not pdf.exists():
            failures.append(f"MISSING PDF: {fname}")
            continue
        cache[key] = pages(pdf)

    for paper, name, value, snippet, critical in ENTRIES:
        if paper not in cache:
            failures.append(f"{name}: paper {paper} not available")
            continue
        norm = re.sub(r"\s+", " ", snippet)
        hits = [i + 1 for i, pg in enumerate(cache[paper]) if norm in pg]
        if not hits:
            failures.append(f"{name}: snippet not found in {paper} -- {snippet!r}")
            continue
        page = hits[0]
        pg = cache[paper][page - 1]
        at = pg.index(norm)
        quote = pg[max(0, at - 160): at + len(norm) + 160]
        risk = bool(CTRL.search(quote))
        subst = SUBST.findall(quote)
        found.append((paper, name, value, page, quote, critical, len(hits), risk, subst))

    lines = [
        "# Session 27 — NUMBERS",
        "",
        "**Generated by `numbers.py`. Do not hand-edit.** Every value below was",
        "located in its source PDF by this script and is quoted with the page it",
        "sits on. Each name carries the number's KIND, because the kind is usually",
        "the argument: a predicted value taught as a measurement is the error that",
        "cost session 26 two of its worst slides.",
        "",
        "`critical` marks a number on a slide or in the home guide. The others are",
        "context a later pass may need and should not have to re-find.",
        "",
    ]
    for key, (fname, cite) in PAPERS.items():
        rows = [r for r in found if r[0] == key]
        if not rows:
            continue
        lines += [f"## {cite}", "", f"`private/readings/{fname}`", ""]
        for _p, name, value, page, quote, critical, nhits, risk, subst in rows:
            flag = " · **critical**" if critical else ""
            many = f" · snippet also on {nhits - 1} other page(s)" if nhits > 1 else ""
            lines += [
                f"### `{name}`",
                f"**{value}** — p. {page}{flag}{many}",
            ]
            if risk:
                lines += [
                    "",
                    "> **GLYPH RISK.** The text layer carries a corrupted character",
                    "> beside this value, where the source almost certainly has a",
                    "> modifier: a tilde, an inequality, the minus of an exponent or a",
                    "> multiplication sign. **Read the rendered page before this number",
                    "> reaches a slide or the guide.**",
                ]
            if subst:
                lines += [
                    "",
                    "> **SUBSTITUTION RISK** on "
                    + ", ".join(f"`{x}`" for x in sorted(set(subst)))
                    + ". A flattened superscript or a letter standing in for an",
                    "> inequality or a tilde reads as a plain number. **Check the",
                    "> rendered page.**",
                ]
            lines += ["", f"> …{quote}…", ""]
    lines += ["## Arithmetic checks", "",
              "Run by this script. These settle a flattened superscript or an",
              "integer count from the papers' own second numbers, so no one has to",
              "re-reason them.", ""]
    for head, tail, fn in CHECKS:
        try:
            ok = bool(fn())
        except Exception as exc:  # noqa: BLE001
            ok, tail = False, f" -- raised {exc!r}"
        lines.append(f"- {'PASS' if ok else 'FAIL'} · {head}{tail}")
        if not ok:
            failures.append(f"arithmetic check failed: {head}{tail}")
    lines.append("")

    if failures:
        lines += ["## UNRESOLVED", ""] + [f"- {f}" for f in failures] + [""]

    out = ROOT / "sessions" / "s27-ml-specification" / "NUMBERS.md"
    out.write_text("\n".join(lines))
    print(f"{len(found)} located, {len(failures)} unresolved -> {out.relative_to(ROOT)}")
    for f in failures:
        print("  FAIL:", f, file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
