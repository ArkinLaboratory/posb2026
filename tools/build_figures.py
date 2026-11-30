#!/usr/bin/env python3
"""Generate every course figure from posb.

Figures are committed so decks and READMEs can embed them without running
anything -- but they are BUILD ARTIFACTS. Edit the script, not the PNG.

("Committed" was aspirational until it was checked: a bare `build/` in
.gitignore matched figures/build/ as well as the repository root, so none of
these were tracked and every figure link in the session READMEs was broken on
GitHub. The rule is now /build/.)

The point of generating them rather than drawing them: the plot on the lecture
slide is produced by the same functions students call in the notebook, so a
figure can never drift from the code it claims to illustrate.

The figures are committed, which creates the other half of the same problem the
decks have: a generator can be edited and the PNG beside it left alone, and the
stale PNG is what everything downstream embeds. So each build records which
generator produced which file, and

    python tools/build_figures.py --verify

says whether any committed figure is older than the code that claims to make
it. Unlike the deck check this one is meaningful in CI, because figures/build/
is tracked -- so "you edited the plotting code and forgot to rebuild" fails the
pull request instead of reaching a lecture.

Usage:
    python tools/build_figures.py          # all
    python tools/build_figures.py s09      # one session
    python tools/build_figures.py --verify # build nothing; is any committed
                                           # figure older than its generator?
    python tools/build_figures.py --deep   # re-render everything into a
                                           # scratch dir and compare PIXELS.
                                           # Slower, and the only check that
                                           # catches a committed figure that
                                           # is simply the wrong picture.
"""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import manifest                                  # noqa: E402

BUILD = ROOT / "figures" / "build"
# figures/style.py is a dependency of every figure: change a colour there and
# every PNG in the repository is out of date, which is exactly the kind of
# wide, quiet staleness nobody checks by eye.
COMMON = ["figures/style.py"]

MODULES = ["figures.s01_specification", "figures.s02_substrate",
           "figures.s03_modeling_i", "figures.s04_modeling_ii",
           "figures.s05_expression", "figures.s06_promoter_occupancy",
           "figures.s07_autoregulation", "figures.s08_phase_plane",
           "figures.s09_bistability",
           "figures.s10_feedforward", "figures.s11_oscillators",
           "figures.s12_noise", "figures.s13_digital",
           "figures.s14_review", "figures.s16_logic",
           "figures.s17_parts",
           "figures.s18_protein", "figures.s19_resources",
           "figures.s20_metabolic", "figures.s21_retroactivity",
           "figures.s22_control", "figures.s23_evolution",
           "figures.s24_communities", "figures.s25_populations",
           "figures.s26_therapeutics", "figures.s27_ml_specification"]

# Slow to render (video encoding), so not built unless asked for by name.
SLOW = ["figures.s02_movie", "figures.s14_movie", "figures.s18_movie"]


def unregistered():
    """Every figures/sNN_*.py must be named in MODULES or SLOW.

    figures/s22_control.py sat in the tree for five days unlisted. Nothing
    reported an error: the no-arg build simply never ran it, manifest.write
    was never called for anything it draws, and all six of its figures then
    reported NO MANIFEST -- which reads as "nobody has checked this" rather
    than "this generator is not wired in". The same defect in
    build_problem_sets.PROBLEM_SETS silently skipped ps07.

    Returns the unregistered generator stems.
    """
    known = {m.split(".", 1)[1] for m in MODULES + SLOW}
    found = {p.stem for p in (ROOT / "figures").glob("s[0-9][0-9]_*.py")}
    missing = sorted(found - known)
    if missing:
        print("UNREGISTERED GENERATORS -- never built, and nothing they draw "
              "can carry a manifest:")
        for m in missing:
            print(f'  figures/{m}.py   add "figures.{m}" to MODULES')
        print()
    return missing


def verify():
    """Is any committed figure older than the code that generates it?

    Builds nothing. Returns the number of figures that cannot be trusted.
    """
    print("Checking committed figures against their generators.\n")
    bad = len(unregistered())
    for f in sorted(BUILD.iterdir()):
        if f.suffix == manifest.SUFFIX or f.name.endswith(".deps.json"):
            continue
        if f.is_file():
            bad += manifest.report(f.name, f)
    if bad:
        print(f"\n{bad} figure(s) do not match their source. Rebuild:\n"
              f"    python tools/build_figures.py")
    else:
        print("\nEvery committed figure matches the code that made it.")
    return bad



def deep_verify(want=None):
    """Re-run every generator and compare PIXELS with what is committed.

    `verify()` above asks whether the recorded hashes still hold. It cannot
    answer the question that actually bit us: is the committed PNG the one this
    generator produces? On 26 September the committed s10_iffl_adaptation.png
    was the ANNOTATED variant -- peak, final and the adaptation error printed on
    a surface three slides before those numbers are defined, and the same three
    numbers a handout item and a hidden autograder test ask students to
    produce. The generator was correct throughout. Only the artifact was wrong,
    and it carried a manifest written from its own bad bytes, so `--verify`
    called it clean.

    The only check that catches that is to build the figure again and look at
    it. This renders into a scratch directory, so nothing committed is touched.
    """
    import shutil
    import tempfile
    from PIL import Image  # noqa: F401  (manifest.image_digest needs it)

    mods = [m for m in MODULES if not want or any(w in m for w in want)]
    print("Re-rendering "
          + ("every figure" if not want else ", ".join(mods))
          + " and comparing pixels with what is committed.\n")
    scratch = Path(tempfile.mkdtemp(prefix="posb-figcheck-"))
    real = BUILD
    bad = 0
    try:
        globals()["BUILD"] = scratch
        import figures as _figpkg  # noqa: F401
        for name in mods:
            mod = importlib.import_module(name)
            mod.OUT = str(scratch)
            for fn in mod.FIGURES:
                fn()
        for f in sorted(scratch.iterdir()):
            if not f.is_file() or f.suffix == ".json":
                continue
            committed = real / f.name
            if not committed.is_file():
                print(f"  {f.name:<34} MISSING from figures/build/")
                bad += 1
                continue
            if manifest.image_digest(f) != manifest.image_digest(committed):
                print(f"  {f.name:<34} DIFFERENT PICTURE from its generator")
                bad += 1
    finally:
        globals()["BUILD"] = real
        shutil.rmtree(scratch, ignore_errors=True)

    if bad:
        print(f"\n{bad} committed figure(s) are not what their code draws. "
              f"Rebuild:\n    python tools/build_figures.py")
    else:
        print("\nEvery committed figure is the picture its generator draws.")
    return bad


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    if "--deep" in sys.argv:
        sys.exit(1 if deep_verify([a for a in sys.argv[1:]
                                   if not a.startswith("--")]) else 0)
    if "--verify" in sys.argv:
        sys.exit(1 if verify() else 0)

    if not [a for a in sys.argv[1:] if not a.startswith("--")]:
        unregistered()      # a full build is where a missing one surfaces

    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    mods = [m for m in MODULES if not want or any(w in m for w in want)]
    mods += [m for m in SLOW if want and any(w in m for w in want)]
    if not mods:
        sys.exit(f"no figure module matches {want}. "
                 f"available: {MODULES}, and (by name only) {SLOW}")

    total = 0
    for name in mods:
        mod = importlib.import_module(name)
        src = [ROOT / (name.replace(".", "/") + ".py")] + [ROOT / c for c in COMMON]
        print(f"\n{name}")
        for fn in mod.FIGURES:
            # Which files did this function write? Rather than ask it to
            # declare them -- a list that would drift -- watch the directory.
            before = {f: f.stat().st_mtime_ns for f in BUILD.iterdir()
                      if f.is_file()}
            fn()
            written = [f for f in BUILD.iterdir()
                       if f.is_file() and f.suffix != ".json"
                       and before.get(f) != f.stat().st_mtime_ns]
            for f in written:
                manifest.write(f, src, extra={"generator": f"{name}.{fn.__name__}"})
            # Every figure function is supposed to document itself in one
            # line, and the build prints that line. A function without one
            # used to raise AttributeError on None HERE -- after fn() had
            # run and after manifest.write() had recorded it -- so the build
            # died having actually succeeded. Report the gap, do not crash.
            doc = (fn.__doc__ or "").strip()
            summary = doc.splitlines()[0] if doc else "** NO DOCSTRING **"
            print(f"  {fn.__name__:<20} {summary}"
                  f"   [{', '.join(f.name for f in sorted(written))}]")
            total += 1
    print(f"\n{total} figure(s) written to figures/build/")

    # Report the modules still rendering below the content floor. They are not
    # a build failure -- they are taught, or not yet re-checked at 20pt -- but
    # an unreported exemption becomes a permanent one. The list only shrinks.
    from figures.style import LEGACY_SCALE
    stale = sorted(m.split(".")[-1] for m in mods
                   if m.split(".")[-1] in LEGACY_SCALE)
    if stale:
        print(f"\n{len(stale)} module(s) still on the pre-20pt figure scale "
              f"(figures.style.LEGACY_SCALE):")
        for m in stale:
            print(f"  {m}")
        print("  Their axis labels, ticks and legends sit at 14-16, under the "
              "20pt content floor.\n  Re-author one at a time: drop "
              "legacy=True, rebuild, and look at the pixels.")

    # LEGACY_SCALE governs the rcParam DEFAULTS only. An explicit
    # fontsize=TYPE["caption"] in a figure bypasses it, and so does a figure
    # whose saved height exceeds the placement band -- image_centered then
    # scales the whole thing down and 20pt authored lands under the floor.
    # Neither is visible to slide_fit, which cannot see inside a PNG.
    from tools import figure_fit
    rows = []
    for m in mods:
        stem = m.split(".")[-1]
        if stem in LEGACY_SCALE or stem.endswith("_movie"):
            continue
        try:
            res = figure_fit.audit_module(stem)
        except Exception as exc:
            print(f"\n  figure_fit could not audit {stem}: {exc}")
            continue
        n_bad = sum(len(pr) for _, _, pr in res)
        if n_bad:
            # A SCALE CAN BE None, AND THIS LINE USED TO ASSUME IT COULD NOT.
            # figure_fit returns scale=None for a figure whose placement it
            # cannot read out of the deck source, and reports the unreadable
            # placement as a problem in its own right -- so n_bad is nonzero
            # and every scale in res is None for exactly the modules that
            # most need the summary. min() over Nones then raised TypeError
            # here, AFTER every figure had been written and recorded: the
            # build died having succeeded, which is the failure mode the
            # docstring check twenty lines up was written to stop. s17 and
            # s24 both hit it, and preflight's remedy for a stale figure is
            # to run this script, so a stale figure could not be cleared.
            scales = [sc for _, sc, _ in res if sc is not None]
            rows.append((stem, min(scales) if scales else None, n_bad))
    if rows:
        print("\nFIGURE LEGIBILITY (tools/figure_fit.py) -- inside the PNGs, "
              "where slide_fit cannot look:")
        for stem, scale, n_bad in rows:
            where = f"placed at {scale:.3f}" if scale is not None else \
                    "no placement readable"
            print(f"  {stem:24s} {where}   {n_bad} problem(s)")
        print("  Detail:  python tools/figure_fit.py <module>")


if __name__ == "__main__":
    main()
