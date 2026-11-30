#!/usr/bin/env python3
"""Regenerate session 27's paper-figure crops from the three source PDFs.

WHY THIS EXISTS. Every figure in session 27 comes from a paper -- nothing is
drawn by us -- and the crops must be regenerable rather than hand-made, which
is the untracked artifact the manifest exists to avoid. Boxes are FRACTIONS of
the rendered page, so they survive a change of DPI.

The images are gitignored and must stay so: this repository is public and
CC BY, and these figures are copyrighted. Showing them in a lecture is
ordinary educational use; redistributing them under CC BY is not.

Two composites are assembled here rather than declared as crops in
`decks/paper_figures.yaml`, because no single rectangle isolates them:
Zhang Fig. 3c,d (c is top-right, d is bottom-left) and Esvelt Fig. 3b,c
(b top-right, c bottom-left). Esvelt's two panels carry DIFFERENT y-axis
maxima -- 2,000 for lagoon 1 and 800 for lagoon 2 -- so they are stacked,
never placed side by side as if comparable, and the slide says so.

Run:  python tools/extract_s27_panels.py
"""
import pathlib
import subprocess

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
READINGS = ROOT / "private" / "readings"
OUT = ROOT / "private" / "paper-figures"
CACHE = OUT / "_pages"
DPI = 300

PDFS = {
    "zhang": "Session 27 - zhang-2023-deepseed-promoter-design.pdf",
    "esvelt": "Session 27 - esvelt-2011-pace-continuous-directed-evolution.pdf",
    "ravikumar": "Session 27 - ravikumar-2018-orthorep-above-error-thresholds.pdf",
}

# key -> (paper, 1-based page, (x0, y0, x1, y1) as fractions of the page)
BOX = {
 "zhang2023_fig1":   ("zhang", 3, (0.075,0.055,0.965,0.490)),
 "zhang2023_fig1a":  ("zhang", 3, (0.082,0.057,0.665,0.262)),
 # Fig. 1b and 1c, added 29 Nov 2026: the deck was explaining how the model is
 # trained and how the search works in prose, while the authors had drawn both.
 "zhang2023_fig1b":  ("zhang", 3, (0.085,0.254,0.500,0.488)),
 "zhang2023_fig1b_gen": ("zhang", 3, (0.085,0.254,0.330,0.488)),
 "zhang2023_fig1b_pred": ("zhang", 3, (0.310,0.256,0.500,0.435)),
 "zhang2023_fig1c":  ("zhang", 3, (0.668,0.055,0.968,0.258)),
 "zhang2023_fig3a_seed": ("zhang", 5, (0.082,0.055,0.330,0.195)),
 "zhang2023_fig3a":  ("zhang", 5, (0.082,0.055,0.985,0.195)),
 "zhang2023_fig5ab": ("zhang", 8, (0.082,0.055,0.900,0.320)),
 "zhang2023_fig3c":  ("zhang", 5, (0.344,0.188,0.985,0.345)),
 "zhang2023_fig3d":  ("zhang", 5, (0.070,0.345,0.277,0.525)),
 "zhang2023_fig4c":  ("zhang", 6, (0.315,0.193,0.930,0.360)),
 "zhang2023_fig5c":  ("zhang", 8, (0.075,0.325,0.502,0.525)),
 "zhang2023_fig5d":  ("zhang", 8, (0.502,0.325,0.955,0.525)),
 "esvelt2011_fig1":  ("esvelt", 2, (0.185,0.062,0.805,0.345)),
 "esvelt2011_fig3a": ("esvelt", 3, (0.063,0.372,0.500,0.605)),
 "esvelt2011_fig3b": ("esvelt", 3, (0.494,0.372,0.985,0.618)),
 "esvelt2011_fig3c": ("esvelt", 3, (0.075,0.615,0.480,0.858)),
 "esvelt2011_fig3d": ("esvelt", 3, (0.492,0.605,0.995,0.888)),
 "ravikumar2018_fig1a": ("ravikumar", 3, (0.080,0.122,0.505,0.335)),
 "ravikumar2018_fig1c": ("ravikumar", 3, (0.080,0.585,0.492,0.845)),
 "ravikumar2018_fig2a": ("ravikumar", 6, (0.090,0.118,0.640,0.455)),
 "ravikumar2018_fig2b": ("ravikumar", 6, (0.160,0.465,0.640,0.760)),
 "ravikumar2018_fig3a": ("ravikumar", 7, (0.080,0.122,0.405,0.345)),
 "ravikumar2018_fig3b": ("ravikumar", 7, (0.415,0.122,0.925,0.745)),
 # Fig. 4A, added 29 Nov 2026: the hour was asserting that the ORDER of
 # mutations mattered while showing nothing of the landscape that makes it so.
 # All 32 alleles were built and their MIC measured, which is the evidence.
 "ravikumar2018_fig4a": ("ravikumar", 8, (0.093,0.120,0.932,0.403)),
 "ravikumar2018_fig5b": ("ravikumar", 9, (0.262,0.122,0.492,0.292)),
}

# composite key -> (list of component keys, stacked vertically, centred)
STACKS = {
    "zhang2023_fig3cd": ["zhang2023_fig3d", "zhang2023_fig3c"],
    "esvelt2011_fig3bc": ["esvelt2011_fig3b", "esvelt2011_fig3c"],
}
PAD = 24


def page(paper, n):
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / f"s27-{paper}-{n:02d}.png"
    if not p.exists():
        subprocess.run(
            ["pdftoppm", "-r", str(DPI), "-png", "-f", str(n), "-l", str(n),
             "-singlefile", str(READINGS / PDFS[paper]), str(p.with_suffix(""))],
            check=True)
    return Image.open(p)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for key, (paper, n, (x0, y0, x1, y1)) in BOX.items():
        im = page(paper, n)
        w, h = im.size
        crop = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
        crop.save(OUT / f"{key}.png")
        print(f"{key:24s} {crop.size[0]}x{crop.size[1]}")
    for key, parts in STACKS.items():
        ims = [Image.open(OUT / f"{p}.png").convert("RGB") for p in parts]
        w = max(i.width for i in ims)
        h = sum(i.height for i in ims) + PAD * (len(ims) - 1)
        sheet = Image.new("RGB", (w, h), "white")
        y = 0
        for i in ims:
            sheet.paste(i, ((w - i.width) // 2, y))
            y += i.height + PAD
        sheet.save(OUT / f"{key}.png")
        print(f"{key:24s} {w}x{h}  (stacked: {', '.join(parts)})")


if __name__ == "__main__":
    main()
