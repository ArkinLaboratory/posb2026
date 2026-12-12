#!/usr/bin/env python3
"""Render the final examination and its key to print-ready PDF.

    python tools/build_final.py              # exam and key
    python tools/build_final.py exam         # just the paper
    python tools/build_final.py key          # just the marking scheme
    python tools/build_final.py --check      # CI: fail if a PDF is stale

Everything about how a page looks -- the stylesheet, the Markdown and maths
handling, the headless Chromium call -- is `tools/build_handouts.py`'s, imported
rather than copied, so the exam cannot drift away from the handouts it sits
beside. What this file adds is only the three things the handout builder cannot
know about:

  * the sources live in `private/final/`, which the handout builder is
    deliberately barred from globbing, so that nothing under `private/` can
    reach the public repo through a careless wildcard;
  * the figures live in `figures/build/`, which the handout builder does not
    search, and are inlined here as data URIs so the PDF carries no external
    reference;
  * the two documents want different footers, because one is handed to a room
    of students and the other to one reader.

**The PDFs are committed**, for the same reason the handout PDFs are: at the
moment you need forty copies, you must be able to open a file and press print,
with no Python, no browser and no network.

Requires `playwright install chromium`, as the handout builder does. It will not
run on a machine without that browser; build on the machine you print from.
"""
import base64, re, sys, mimetypes

IMG_RE = re.compile(r'<img[^>]*?src="([^"]+)"[^>]*?>')
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.build_handouts import (CSS, front_matter, render_markdown,
                                  mathjax, build_pdf)

ROOT = Path(__file__).resolve().parent.parent
SRC  = ROOT / "private" / "final"

DOCS = {
    "exam": dict(src=SRC / "exam.md",
                 dst=SRC / "PoSB-final-EXAM.pdf",
                 foot="BioE 147/247 final examination"),
    "key":  dict(src=SRC / "key.md",
                 dst=SRC / "PoSB-final-KEY.pdf",
                 foot="BioE 147/247 final &mdash; marking scheme &mdash; NOT FOR STUDENTS"),
}


def inline_images(html):
    """Replace every <img src="..."> with a data URI, resolved from the repo root.

    The handout builder searches handouts/ and its siblings; the exam's figures
    are generated into figures/build/, so the search is by path rather than by
    basename. A missing figure is a build failure, not a silent gap -- an exam
    printed with a broken image is worse than one that did not build.
    """
    def sub(m):
        tag, src = m.group(0), m.group(1)
        if src.startswith("data:"):              # already inlined; leave it
            return tag
        p = (SRC / src).resolve()
        if not p.exists():                       # try repo-root relative
            p = (ROOT / src.lstrip("./")).resolve()
        if not p.exists():
            raise SystemExit(f"build_final: figure not found: {src}\n"
                             f"  run  python tools/build_figures.py final_exam")
        mime = mimetypes.guess_type(p.name)[0] or "image/png"
        b64 = base64.b64encode(p.read_bytes()).decode()
        return tag.replace(f'src="{src}"', f'src="data:{mime};base64,{b64}"')
    return IMG_RE.sub(sub, html)


EXTRA_CSS = """
.cover { border-bottom: 2px solid #0E4F57; padding-bottom: 0.10in;
         margin-bottom: 0.16in; }
.cover .t { font: bold 19pt/1.2 "Cambria", "Caladea", Georgia, serif;
            color: #0B3A3F; }
.cover .s { font: 12pt/1.3 inherit; color: #0E4F57; margin-top: 0.04in; }
h2 { page-break-after: avoid; }
p { orphans: 2; widows: 2; }
/* Only the paper starts each problem on a fresh page; in the key that would
   be thirty-odd pages for a reader who wants to mark one problem across
   every script. The key breaks at the problem, not at the part. */
body.key h1 { page-break-before: always; }
body.key h1:first-of-type { page-break-before: auto; }
img { page-break-inside: avoid; max-width: 100%; }
table { page-break-inside: avoid; }

/* --- answer space -------------------------------------------------------
   Writing lines are drawn as a repeating gradient rather than as a stack of
   bordered divs, so a block can be any height without the builder emitting
   one element per line, and so the ruling cannot be split across a page at a
   half-line. Pitch is 0.32in: comfortable for pen, and three lines to the
   inch is what a blue book gives. */
.part { page-break-inside: avoid; }
.ptot { margin: 0.10in 0 0.04in; text-align: right;
        font: 9pt Calibri, sans-serif; color: #6E8B87; }
.ptot b { display: inline-block; border: 1px solid #A8C8D8; width: 0.70in;
          height: 0.26in; vertical-align: middle; margin-left: 0.06in; }
.drawpair { display: flex; gap: 0.18in; }
.drawpair .draw { flex: 1; margin-top: 0; }
.ans  { border-top: 1px solid #D3DEDA;
        background-image: repeating-linear-gradient(
            to bottom, transparent 0, transparent 0.31in,
            #C8D8D4 0.31in, #C8D8D4 0.32in);
        margin: 0.08in 0 0.22in; page-break-inside: avoid; }
.draw { border: 1px solid #C8D8D4; border-radius: 2px;
        margin: 0.08in 0 0.22in; page-break-inside: avoid;
        position: relative; }
.draw .ax { position: absolute; left: 0.60in; right: 0.30in;
            top: 0.22in; bottom: 0.36in; border-left: 1.1px solid #6E8B87;
            border-bottom: 1.1px solid #6E8B87; }
.draw .xl { position: absolute; bottom: 0.12in; left: 0; right: 0;
            text-align: center; font: 8.5pt Calibri, sans-serif;
            color: #6E8B87; }
.draw .yl { position: absolute; left: 0.16in; top: 0.22in; bottom: 0.36in;
            writing-mode: vertical-rl; transform: rotate(180deg);
            display: flex; align-items: center; justify-content: center;
            font: 8.5pt Calibri, sans-serif; color: #6E8B87; }
h2 + .ans, h2 + .draw { margin-top: 0.10in; }

/* The marking scheme tells the reader to total the paper on the front. This
   is the front: identity above, the grid the totals go into below. */
.front { page-break-after: always; }
.idline { margin: 0.42in 0 0.30in; font: 11pt inherit; color: #23423F; }
.idline span { display: inline-block; border-bottom: 1px solid #6E8B87;
               width: 2.6in; margin: 0 0.34in 0 0.08in; }
.idline span.sid { width: 1.5in; margin-right: 0; }
.idline + .idline { margin: 0.10in 0 0.26in; }
table.score { width: 100%; border-collapse: collapse; margin: 0.10in 0; }
table.score th, table.score td { border: 1px solid #A8C8D8; text-align: center;
               font: 10pt Calibri, sans-serif; padding: 0.055in 0.02in; }
table.score th { background: #EFF5F3; color: #0E4F57; }
table.score td { height: 0.34in; }
"""


# --- answer space ----------------------------------------------------------
# The paper's convention is one point per intended minute of work, and the
# space a part is given should say the same thing -- a 2-point part and a
# 6-point part must not look alike on the page. Sizes are derived from the
# declared marks here rather than written into the Markdown, so the whole
# paper re-spaces by changing one table, and so a part whose marks move cannot
# keep the space its old marks bought.
LINE   = 0.32                      # inches between writing lines
LINES  = {1: 2, 2: 3, 3: 5, 4: 7, 5: 8, 6: 10}
DRAW_H = {2: 2.0, 3: 2.3, 4: 2.6, 6: 2.9}   # 6 is 8.1 alone. It was cut to
# 2.55 on 12 December to save a page, which left a six-mark network with less
# room than 7.2's four-mark one. The page it saved is no longer the binding
# constraint, so it is back above 7.2's.

SP_RE   = re.compile(r'<!--\s*(SP|DRAW2?)\s+\d+\s*(?:\|([^|]*)\|([^|]*))?\s*-->')
PTS_RE  = re.compile(r'\((\d+)\s*points?\)')
# A part opens with its number in bold: 6.3, or a lettered half, which may
# carry its parent's number so the page never opens on a bare "(b)".
PART_RE = re.compile(
    r'<p>\s*<strong>(?:\d\.\d\s*)?(?:\d\.\d|\(a\)|\(b\))</strong>'
    r'.*?<!--\s*(?:SP|DRAW2?)\s+\d+[^>]*?-->',
    re.S)


def _space(kind, pts, xl, yl):
    if kind == "SP":
        h = LINES.get(pts, max(2, 2 * pts)) * LINE
        return f'<div class="ans" style="height:{h:.2f}in"></div>'
    h = DRAW_H.get(pts, 2.6)
    # A pair of boxes gives up the height its ruled line takes, so the part
    # occupies what it occupied before the line existed. Without this, 5.2's
    # line spills problem 8 onto a seventeenth page carrying nothing but
    # "End of examination."
    if kind == "DRAW2":
        h -= LINE
    axes = (f'<div class="ax"></div><div class="xl">{xl}</div>'
            f'<div class="yl">{yl}</div>') if (xl or yl) else ""
    box = f'<div class="draw" style="height:{h:.2f}in">{axes}</div>'
    # Four of the six drawing parts also ask for sentences -- what each species
    # is, where a threshold sits, how you can tell. A bare box sends those up
    # the margins and makes the grader hunt for them, so every drawing box gets
    # ruled lines under it. A pair of boxes gets one line, not two: 5.2's
    # sentence is short, and a second line there spills problem 8 onto a
    # seventeenth page carrying nothing but "End of examination."
    n = 1 if kind == "DRAW2" else 2
    if kind == "DRAW2":
        box = f'<div class="drawpair">{box}{box}</div>'
    lines = f'<div class="ans" style="height:{n*LINE:.2f}in"></div>'
    return box + lines


def answer_space(html):
    """Wrap each part in one unbreakable block and give it space for its marks.

    Two things here are load-bearing. The wrapper is what keeps a part's
    number, its data and its writing space on one page -- Chromium does not
    honour `break-before: avoid`, so an earlier version of this silently did
    nothing and printed three questions with their numbers overleaf. And the
    size comes from the `(n points)` in the stem, never from the marker, so a
    part whose marks move cannot keep the space its old marks bought.
    """
    def wrap(m):
        block = m.group(0)
        pts = PTS_RE.findall(block)
        if not pts:
            raise SystemExit("build_final: no '(n points)' in part:\n"
                             + block[:200])
        n = int(pts[-1])
        def sp(mm):
            return _space(mm.group(1), n, (mm.group(2) or "").strip(),
                          (mm.group(3) or "").strip())
        return f'<div class="part">{SP_RE.sub(sp, block)}</div>'
    html = PART_RE.sub(wrap, html)
    if SP_RE.search(html):
        raise SystemExit("build_final: an answer-space marker was not claimed "
                         "by any part -- check the part's opening <strong>")
    # a box at each problem's end, because the key tells the reader to total
    # each problem and the paper gave her nowhere to write it
    return re.sub(r'<hr\s*/?>',
                  '<div class="ptot">problem total<b></b></div><hr>', html)


def build(name, check=False):
    d = DOCS[name]
    if not d["src"].exists():
        raise SystemExit(f"build_final: no source at {d['src']}")
    if check:
        stale = (not d["dst"].exists()
                 or d["dst"].stat().st_mtime < d["src"].stat().st_mtime)
        print(f"{'STALE' if stale else 'ok   '}  {d['dst'].relative_to(ROOT)}")
        return stale
    meta, body = front_matter(d["src"].read_text())
    html_body = inline_images(render_markdown(body))
    if name == "exam":
        html_body = answer_space(html_body)
    # build_pdf waits for window.__posbMathDone, which the MathJax bundle sets
    # when it finishes typesetting. Neither of these documents contains maths,
    # so loading the bundle only to wait on it is pure cost -- and omitting it
    # without setting the flag hangs the wait until it times out. Set the flag
    # directly when there is nothing to typeset. The handout builder is
    # untouched: it still loads MathJax for every document that needs it.
    js = (mathjax() if "$" in body
          else "<script>window.__posbMathDone = true;</script>")
    doc = (f'<!doctype html><html><head><meta charset="utf-8">'
           f"<style>{CSS}{EXTRA_CSS}</style>{js}</head>"
           f'<body class="{name}">'
           f'<div class="cover"><div class="t">{meta.get("title","")}</div>'
           f'<div class="s">{meta.get("subtitle","")}</div></div>'
           f"{html_body}</body></html>")
    foot = ('<div style="font:8pt Calibri,sans-serif;color:#6E8B87;width:100%;'
            f'text-align:center">{d["foot"]} &middot; page '
            '<span class="pageNumber"></span> of '
            '<span class="totalPages"></span></div>')
    build_pdf(doc, d["dst"], footer_html=foot)
    print(f"built  {d['dst'].relative_to(ROOT)}")
    return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    check = "--check" in sys.argv
    names = args or list(DOCS)
    bad = [n for n in names if n not in DOCS]
    if bad:
        raise SystemExit(f"build_final: unknown document {bad[0]}; "
                         f"choose from {', '.join(DOCS)}")
    stale = [build(n, check) for n in names]
    if check and any(stale):
        raise SystemExit("build_final: a PDF is older than its source")


if __name__ == "__main__":
    main()
