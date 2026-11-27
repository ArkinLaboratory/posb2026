"""Deck theme and layout helpers, keyed to the course logo.

Why python-pptx and not pptxgenjs: this repository is a Python toolchain and
the instructor is a Python programmer. A deck you can read and modify beats a
deck someone else can generate, and macOS does not ship Node.

Every deck is a Python module that calls these helpers. The helpers enforce the
things that are actually load-bearing -- consistent signalling, dark slides as
mode boundaries, extracted terms rather than prose -- so a new deck is short and
cannot drift from the house style. See docs/lecture-design.md for why the
structure is what it is.
"""
import math
import re
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent.parent

# --- palette, sampled from the course logo ---------------------------------
TEAL = RGBColor(0x0E, 0x4F, 0x57)
GREEN = RGBColor(0x1A, 0x4D, 0x33)
MINT = RGBColor(0xA5, 0xD6, 0xA7)
CYAN = RGBColor(0x4F, 0xD1, 0xC5)
SILVER = RGBColor(0xA8, 0xC8, 0xD8)
INK = RGBColor(0x0B, 0x3A, 0x3F)
BODY = RGBColor(0x23, 0x42, 0x3F)
MUTED = RGBColor(0x6E, 0x8B, 0x87)
AMBER = RGBColor(0xD9, 0x8E, 0x32)
RED = RGBColor(0xB3, 0x26, 0x1E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CARD = RGBColor(0xFF, 0xFF, 0xFF)
RULE = RGBColor(0xD3, 0xDE, 0xDA)
WASH = RGBColor(0xE8, 0xF4, 0xF0)

HEAD, TEXT = "Cambria", "Calibri"
W, H, M = 13.333, 7.5, 0.7          # slide size and margin, inches

sys.path.insert(0, str(ROOT))
from tools.schedule import readings_spec, sessions  # noqa: E402

PAPER_FIGURES = ROOT / "private" / "paper-figures"
PAPER_MOVIES = ROOT / "private" / "paper-movies"
MANIFEST = ROOT / "decks" / "paper_figures.yaml"


def _resolve_paper_figure(key):
    """Path to `private/paper-figures/<key>.png`, deriving it if it is a crop.

    A multi-panel journal figure dropped whole onto a slide is unreadable from
    the back of the room. The fix is to show one panel -- but a hand-cropped PNG
    is an untracked artifact that nobody can regenerate. So crops are declared
    in the manifest:

        gardner2000_fig5a:
          derived_from: gardner2000_fig5
          crop: [40, 10, 1460, 820]        # left, top, right, bottom in px

    and cut here, from the parent, on demand. The cropped file is written next
    to the parent (also gitignored) and reused until the parent changes.
    """
    img = PAPER_FIGURES / f"{key}.png"
    if img.exists():
        return img

    if not MANIFEST.exists():
        return img
    import yaml
    spec = (yaml.safe_load(MANIFEST.read_text()) or {}).get(key) or {}
    parent_key, box = spec.get("derived_from"), spec.get("crop")
    if not (parent_key and box):
        return img
    parent = PAPER_FIGURES / f"{parent_key}.png"
    if not parent.exists():
        return img

    from PIL import Image as _Image
    with _Image.open(parent) as im:
        im.crop(tuple(box)).save(img)
    return img


def _extract_poster(video, dst):
    """A still from `video`, cached at `dst`, for the slide to show at rest.

    Without one, python-pptx gives the video a generic loudspeaker icon: a deck
    full of grey speaker glyphs, which looks broken and tells the room nothing
    if the clip never gets played. A frame from ~40% through is almost always
    more representative than frame zero, which is often black or a title card.

    Silently returns the missing path if ffmpeg is absent -- the deck still
    builds, it just gets the icon.
    """
    import shutil
    import subprocess
    if not shutil.which("ffmpeg"):
        return dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    dur = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(video)],
        capture_output=True, text=True).stdout.strip()
    seek = f"{float(dur) * 0.4:.2f}" if dur else "1"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", seek,
                    "-i", str(video), "-frames:v", "1", str(dst)],
                   capture_output=True)
    return dst


def short_cite(r):
    """What goes on a slide: 'Basu et al., PNAS 2004'.

    Not the full citation. A projected reference the room reads for two seconds
    needs to be identifiable, not complete -- the complete one is in
    docs/readings.md and on bCourses, and putting it on the slide costs two
    lines of wrap and buys nothing.
    """
    if r.get("short"):
        return r["short"]
    cite = r.get("cite", "")
    author = cite.split(",")[0].strip() or r.get("key", "?")
    year = re.search(r"\((?:19|20)\d{2}\)", cite)
    journal = re.search(r"(Nature Reviews [A-Z][a-z]+|Nature [A-Z][a-z]+|"
                        r"Nature|Science|Cell|PNAS|eLife|Mol\. Syst\. Biol\.)", cite)
    bits = [author + (" et al." if "et al" in cite or cite.count(",") > 3 else "")]
    if journal:
        bits.append(journal.group(0))
    if year:
        bits.append(year.group(0).strip("()"))
    return " ".join(bits[:1]) + (", " + " ".join(bits[1:]) if len(bits) > 1 else "")


def first_sentence(txt, limit=105):
    """The first sentence of `focus`, for the slide. The rest is in the docs."""
    s = " ".join((txt or "").split())
    if not s:
        return ""
    head = re.split(r"(?<=[.!?])\s", s)[0]
    return head if len(head) <= limit else head[:limit - 1].rstrip() + "\u2026"


# -- subscript / superscript markup ------------------------------------------
#
# Calibri and Cambria have NO glyphs for the Unicode subscript-letter block
# (U+2090-U+209C: the small a, e, o, x, h, k, l, m, n, p, s, t). Subscript
# DIGITS exist; subscript LETTERS do not. So "K" + U+2098 rendered as an empty
# box on the projector, and every K_M, E_tot and V_max in session 4 was a hole.
# LibreOffice's PDF export drops them silently, which is why the built deck
# looked fine in PowerPoint on one machine and blank on another.
#
# The fix is to write real PowerPoint baseline runs instead of borrowing
# characters. Markup, in any string passed to Deck.text():
#
#     "K_{M}"        -> K with a subscript M
#     "x^{n}"        -> x with a superscript n
#     "E_{tot} << K_{M} + S_{0}"
#
# Braces are required, so a bare underscore in prose is still a bare
# underscore. Subscript DIGITS (U+2080-2089) used to be left alone here, on
# the grounds that Calibri and Cambria both carry them. They do -- but the
# teaching machine has NEITHER font installed, so LibreOffice and PowerPoint
# substitute the metric clones, and Caladea (the Cambria stand-in, which is
# what titles and row keys are set in) carries no subscript digits at all.
# R(sub 0) came out as a baseline "o": session 25's defining slide read
# "Ro is a count". Carlito (for Calibri) does carry them, which is why body
# text and feet looked fine and the bug hid in the serif face only.
# So they are in MISSING_GLYPHS below and the markup is used instead, which
# writes real baseline runs and does not care what fonts exist. Speaker
# notes are exempt: notes() writes raw text with no markup pass, so the
# Unicode characters stay there and _check_glyphs never sees them.

_SUB, _SUP = "-25000", "30000"

# ---------------------------------------------------------------------------
# THE TYPE SCALE
# ---------------------------------------------------------------------------
# Adam has raised the type on these decks BY HAND three times: the foot from
# 11.5 to 13 on 12 September, from 13 to 16 on 13 September, and on
# 26 September a pass over the whole of session 10 that moved 116 shapes --
# every body run between 13 and 17 pt to 20, emphasis to 24, the segment
# header to 24, the title-slide display type to 32.
#
# Three times, because there was nothing to change but the call sites, and
# there are several hundred of those across eleven decks. So: one scale, named
# by the job the text does, and every helper below asks for a role rather than
# a number. Change a value here and every deck in the course moves.
#
# Dwinelle 219 is a wide room with the projector at the back; these are floors
# for legibility from row 8, not preferences (posb-slide-legibility).
TYPE = {
    "micro":    12,   # the slide number, and nothing else
    "badge":    14,   # the time badge -- the run sheet, not the lecture
    "caption":  16,   # figure refs, source lines, the foot, derivation asides
    "body":     20,   # ANYTHING THAT CARRIES CONTENT. The important one.
    "emphasis": 24,   # the one line per slide that has to land
    "header":   24,   # the segment label
    "title":    32,   # the slide title
    "display":  32,   # title-slide subtitle, the big glyphs
}


def scale(pt):
    """Map a legacy literal point size onto the scale.

    Deck modules pass numbers (``size=14``). Rather than rewrite several
    hundred call sites -- and get one wrong -- they are mapped here, using the
    bands Adam's own pass established. Anything already 20 or above he left
    alone, so it passes through untouched; 26 was the one exception and he
    took it to 32.
    """
    if pt is None:
        return None
    if pt <= 12.5:
        return TYPE["caption"]
    if pt < 18:
        return TYPE["body"]
    if pt < 20:
        return TYPE["emphasis"]
    if pt == 26:
        return TYPE["display"]
    return pt



# -- how tall is a string? ------------------------------------------------
# One model, used twice: here, so a helper can size the box it is about to
# draw, and in tools/slide_fit.py, so a built deck can be audited against the
# same arithmetic the builder used. Two copies of this would drift, and the
# drift would show up as an overlap on the wall.
#
# ADVANCE = 0.5 em is the average advance of proportional Latin text,
# calibrated against PowerPoint's own autofit heights in Adam's hand-raised
# session 10 (318 boxes, mean error -0.10 in -- so the estimate is slightly
# conservative and a box it calls full really is full). LINE is line height.
ADVANCE = 0.5
LINE = 1.21


def text_height(txt, w, size):
    """Inches of height this string needs at `size` pt in a `w` inch box."""
    cw = size / 72.0 * ADVANCE
    per = max(1, int(w / cw))
    h = 0.0
    for line in str(txt).split("\n"):
        shown = _MARKUP.sub(lambda m: m.group(2), line) if "{" in line else line
        h += max(1, math.ceil(len(shown) / per)) * size / 72.0 * LINE
    return h


def line_cap(w, size):
    """How many characters fit on one line of a `w` inch box at `size` pt."""
    return max(1, int(w / (size / 72.0 * ADVANCE)))


_MARKUP = re.compile(r"([_^])\{([^{}]*)\}")


def _runs(line):
    """Split a line into (text, baseline) pairs. baseline is None for normal."""
    out, i = [], 0
    for m in _MARKUP.finditer(line):
        if m.start() > i:
            out.append((line[i:m.start()], None))
        out.append((m.group(2), _SUB if m.group(1) == "_" else _SUP))
        i = m.end()
    if i < len(line):
        out.append((line[i:], None))
    return out or [(line, None)]


# Codepoints that Calibri and Cambria do not carry. A missing glyph does not
# raise anything: PowerPoint substitutes a fallback font if it can find one and
# draws an empty box if it cannot, and LibreOffice's PDF export tends to draw
# nothing at all. So the deck builds clean, the check passes, and the hole is
# found by the room. Anything added here is caught at build time instead.
MISSING_GLYPHS = {
    # Unicode subscript DIGITS, U+2080-2089. Present in Calibri and Cambria,
    # absent from Caladea, which is what the serif face becomes on a machine
    # without Cambria -- i.e. the teaching machine. Use _{...} markup.
    "\u2080": "_{0}", "\u2081": "_{1}", "\u2082": "_{2}", "\u2083": "_{3}",
    "\u2084": "_{4}", "\u2085": "_{5}", "\u2086": "_{6}", "\u2087": "_{7}",
    "\u2088": "_{8}", "\u2089": "_{9}",
    # Unicode subscript letters, U+2090-U+209C. Use _{...} markup instead.
    "\u2090": "_{a}", "\u2091": "_{e}", "\u2092": "_{o}", "\u2093": "_{x}",
    "\u2095": "_{h}", "\u2096": "_{k}", "\u2097": "_{l}", "\u2098": "_{m}",
    "\u2099": "_{n}", "\u209a": "_{p}", "\u209b": "_{s}", "\u209c": "_{t}",
    # Superscript letters that are also absent or unreliable.
    "\u207f": "^{n}", "\u2071": "^{i}", "\u1d40": "^{T}",
    "\u2c7c": "_{j}", "\u1d62": "_{i}",
    # Calibri has \u2264 and \u2265 but NOT \u226a / \u226b. Session 4 slide 7
    # was the only slide in the course using them, and it was the one Adam saw
    # blank. Write << and >> instead.
    "\u226a": "<<", "\u226b": ">>",
    # Long arrows: present in some symbol fonts, absent in Calibri.
    "\u27f9": "=>", "\u27f8": "<=", "\u27fa": "<=>",
    # Equilibrium harpoons. U+21CC went onto a session 21 derivation step and
    # came out of the PDF as a question mark -- the first glyph to reach a
    # rendered deck since this table was written, because it was not in it.
    # matplotlib draws it fine (DejaVu has it), so it is safe inside a FIGURE
    # and not in deck text.
    "\u21cc": "<=>", "\u21cb": "<=>", "\u21c4": "<=>", "\u21c6": "<=>",
}


def _check_glyphs(deck, line):
    for ch in line:
        if ch in MISSING_GLYPHS:
            deck.bad_glyphs.append((ch, MISSING_GLYPHS[ch], line[:60]))
    for m in _UNBRACED.finditer(line):
        deck.loose_subscripts.append((m.group(0),
                                      "%s_{%s}" % (m.group(1), m.group(2)),
                                      line[:60]))


# A symbol, an underscore, and a short run of letters or digits, NOT already
# inside _{...}. This is how p_tot, X_T, X_ss, t_un and K_d reached projected
# slides as literal underscores -- the markup only fires on braces, and an
# unbraced subscript fails silently and looks almost right in the source.
# Notes are not checked: there the bare form is what the lecturer wants to read.
_UNBRACED = re.compile(r"(?<![\w{])([A-Za-z])_(?!\{)([A-Za-z0-9]{1,4})\b")



class Deck:
    """A lecture deck. Every method returns self or a slide, so decks read
    top to bottom like the lecture does."""

    def __init__(self, title, session=None, subtitle="", meta=""):
        self.prs = Presentation()
        self.prs.slide_width = Inches(W)
        self.prs.slide_height = Inches(H)
        self.title_text = title
        self.subtitle = subtitle
        self.meta = meta
        self.session = session
        self.missing_figures = []
        self.loose_slots = []
        self.doubled_notes = []     # slides that got notes() called twice
        self.dropped_captions = []  # paper_figure captions written, not shown
        self.crowded_runs = []      # runs too tight to show asides throughout
        self.unclassified = []
        self.assignment_rendered = False
        self.assignment_overflow = None
        self.unattributed_figures = []
        self.segments = []
        self.bad_glyphs = []
        self.loose_subscripts = []
        self.step_slides = 0
        # badges of slides marked hidden; reported by the build so a
        # hidden slide cannot be forgotten about.
        self.hidden = []
        self._in_step_run = False
        # badge -> number of steps, for the minutes-per-STEP check
        self.step_runs = {}
        self.missing_movies = []
        # Printed time ranges, on/off. The badge is structural -- `pacing()`
        # uses it to tell one segment from the next, and an empty badge would
        # merge every segment into one -- so this suppresses the DRAWING only
        # and leaves the record intact. Set False on a deck whose running
        # order is still moving, so nothing on screen claims a schedule the
        # deck cannot keep. Adam, 11 October 2026, on the session 14 rebuild:
        # two adjacent slides were printing 67-73 and 66-71.
        self.show_badges = True
        # THE ASIDE STANDARD, opt-in. Adam's call, 8 November: adopt it going
        # forward, leave the taught decks alone -- "They are fine and posted."
        #
        # The two derivation methods disagreed about the same element.
        # `derivation` sets a step aside at 20pt (its `size=` goes through
        # `scale()`, which maps everything from 12.6 to 17.9 up to body) and
        # keeps completed asides when the pitch allows. `derivation_fig` set
        # them at 16pt -- below the floor Adam hand-raised in September -- and
        # showed only the LIVE one, so the finished page of a run, which is
        # the page a student who missed the class reads, carried none of the
        # earlier asides at all. An aside carries the equation its step came
        # from, which is content.
        #
        # Default FALSE on purpose. Flipping the default would change every
        # step run in twelve decks on the next build, and nine of those are
        # already posted to bCourses -- the repo would stop matching what
        # students hold. A deck opts in with `d.aside_standard = True`.
        self.aside_standard = False
        # Every file this deck actually read while building. Not a guess from
        # the source: the build records what it touched, so tools/manifest.py
        # can later tell whether the .pptx on the teaching machine is older
        # than any of them. See tools/manifest.py for why this is not mtimes.
        self.assets = []

    # -- the calendar, from course.yaml rather than from a typed string ------
    @property
    def date_line(self):
        """'BioE 147 / 247 · Thursday 24 September 2026 · Dwinelle 219'.

        Typed by hand this is a date that will be wrong the first time the
        calendar moves and right-looking enough that nobody checks it.
        """
        from tools.schedule import course, session_date
        c = course()
        d = session_date(self.session)
        day = d.strftime("%A %d %B %Y").replace(" 0", " ")
        return f"BioE 147 / 247  ·  {day}  ·  {c['room']}"

    def _used(self, path):
        """Record a file the build read. Idempotent; order does not matter."""
        p = Path(path)
        if not p.is_absolute():
            p = ROOT / p
        if p.exists() and p not in self.assets:
            self.assets.append(p)
        return p

    # -- slide construction --------------------------------------------------
    # 31 October 2026. A build tree without these two PNGs produced a whole
    # deck with no backgrounds -- dark slides came out WHITE, with white and
    # pale text on them -- and said nothing at all. Every other check in this
    # file reports; a missing background is the one that silently shipped.
    _bg_missing_reported = set()

    def _slide(self, dark):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])   # blank
        bg = ROOT / "decks" / ("bg_dark.png" if dark else "bg_light.png")
        if not bg.exists() and bg.name not in Deck._bg_missing_reported:
            Deck._bg_missing_reported.add(bg.name)
            print(f"  !! {bg.name} is missing, so every "
                  f"{'dark' if dark else 'light'} slide in this deck has NO "
                  f"background. Dark slides will render white with white "
                  f"text. Do not ship this build.")
        if bg.exists():
            self._used(bg)
            pic = s.shapes.add_picture(str(bg), 0, 0,
                                       width=Inches(W), height=Inches(H))
            s.shapes._spTree.remove(pic._element)
            s.shapes._spTree.insert(2, pic._element)
        s._posb_dark = dark
        return s

    def dark(self):
        return self._slide(True)

    def light(self):
        return self._slide(False)

    def hide(self, s):
        """Mark a slide hidden: in the file, out of the running order.

        PowerPoint skips a hidden slide in presentation mode and greys it in
        the sorter, but it is still there -- still exported to the PDF, still
        carrying its speaker notes, still one keystroke from coming back.
        That is what you want for a slide that is good and surplus. Cutting
        one means rewriting it later from memory; a deck that is long on the
        day is better trimmed by hiding.

        Adam, 18 October, on five slides of session 16: "Don't cut. Hide
        for now."
        """
        s._element.set("show", "0")
        self.hidden.append(getattr(self, "_last_badge", "?"))
        return s

    # -- text ----------------------------------------------------------------
    def text(self, s, txt, x, y, w, h, size=14, font=None, bold=False,
             italic=False, color=None, align="l", valign=None, spacing=None,
             space_pt=0, role=None):
        # `role` names the scale (see TYPE above) and is what this module's own
        # helpers use. A bare `size=` is a legacy call from a deck module and
        # is mapped up. If both are given, role wins.
        size = TYPE[role] if role else scale(size)
        # A TEXT BOX IS NEVER SMALLER THAN ITS TEXT. PowerPoint does not clip an
        # overfull box -- it renders the extra lines outside it -- so a box
        # declared shorter than its contents is a box that lies about where its
        # ink is, and every downstream check reads the lie. Growing it downward
        # moves nothing on the wall (these are top-anchored) and turns the whole
        # class of "overflow" defects into the one that actually matters: does
        # this ink land on somebody else's? 57 of the 133 problems in session 11
        # were this, and each of them was also generating a phantom-free
        # collision somewhere below it.
        # `spacing` is a line-height multiplier, so it multiplies the need.
        # Leaving it out made every generously-led block under-measure: the
        # forward-link slide of session 11 was set at 1.4 and came out
        # 0.8in taller than the box the check thought it had.
        h = max(h, text_height(txt, w, size) * (spacing or 1.0))
        box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        if valign:
            tf.vertical_anchor = {"m": MSO_ANCHOR.MIDDLE,
                                  "t": MSO_ANCHOR.TOP}[valign]
        for i, line in enumerate(str(txt).split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER,
                           "r": PP_ALIGN.RIGHT}[align]
            if spacing:
                p.line_spacing = spacing
            if space_pt:
                p.space_after = Pt(space_pt)
            _check_glyphs(self, line)
            for chunk, base in _runs(line):
                r = p.add_run()
                r.text = chunk
                f = r.font
                f.name = font or TEXT
                f.size = Pt(size)
                f.bold = bold
                f.italic = italic
                f.color.rgb = color or BODY
                if base:
                    r.font._rPr.set("baseline", base)
        return box

    def rows(self, s, items, top=2.10, bottom=6.58, label_w=3.0,
             side=True, gap=0.10, bar=0.14, indent=0.32, pad=0.0,
             label_role="body", body_role="body", label_color=None,
             left=None, right=None, numbered=False):
        """A stack of label/body rows, pitched by what the text actually needs.

        WHY THIS EXISTS (26 September 2026). Every slide of this kind was
        written as

            for i, (k, v) in enumerate(...):
                y = 2.10 + i * 1.16
                d.text(s, k, M, y, 3.0, 0.74, ...)
                d.text(s, v, M + 3.4, y, 8.2, 1.06, ...)

        -- a base and a pitch, measured by eye against the sizes of the day and
        then frozen in the source. The day the type scale moved from 13.5pt to
        20, every one of those pitches was wrong by about a line, and session
        11 came out of the build with 76 overlapping pairs across 23 slides.
        Adam found them by reading the PDF. No pitch written down by hand
        survives a change to the type scale, so this writes none down: it asks
        each row how tall it is, stacks what it is told, and says so when the
        answer does not fit the band.

        `items` is a list of (label, body) or (label, body, colour). With
        `side` the label sits in its own left column beside the body; without
        it the label sits above the body, full width. A colour draws the
        rounded bar at the left edge, the full height of its row.

        Returns the y the stack ended at, so a caller can put something under
        it, and prints the shortfall rather than overlapping when the text
        given will not fit the band it was given.
        """
        dark = s._posb_dark
        lab_pt, body_pt = TYPE[label_role], TYPE[body_role]
        x1 = M if left is None else left
        x0 = x1 + (0.50 if numbered else
                   (bar + 0.06 if any(len(it) > 2 and it[2] for it in items)
                    else 0.0))
        body_x = x0 + (label_w + 0.20 if side else 0.0)
        edge = right if right is not None else W - M
        body_w = edge - body_x
        lab_w = label_w if side else edge - x0

        plan = []
        for it in items:
            k, v = it[0], it[1]
            lh = text_height(k, lab_w, lab_pt) if k else 0.0
            vh = text_height(v, body_w, body_pt) if v else 0.0
            plan.append((it, lh, vh, max(lh, vh) if side else lh + vh + pad))
        need = sum(r[3] for r in plan) + gap * max(len(plan) - 1, 0)
        band = bottom - top
        if need > band + 0.02:
            over = need - band
            print(f"  !! row stack needs {need:.2f}in in a {band:.2f}in band "
                  f"-- {over:.2f}in too tall. Cut about "
                  f"{int(over / (body_pt / 72.0 * LINE) * line_cap(body_w, body_pt))} "
                  f"characters of body text, or lose a row: "
                  f"{[str(r[0][0])[:26] for r in plan]}")
        # Spread whatever is left over as extra breathing room between rows,
        # up to a limit -- a four-row slide in a five-inch band should not have
        # its rows welded together at the top with two inches of white below.
        slack = max(0.0, band - need) / max(len(plan), 1)
        step = gap + min(slack, 0.34)
        y = top
        for n, (it, lh, vh, rh) in enumerate(plan, 1):
            col = it[2] if len(it) > 2 else None
            if numbered:
                self.shape(s, MSO_SHAPE.OVAL, x1, y + 0.04, 0.34, 0.34,
                           fill=col or (CYAN if dark else TEAL), line=None)
                self.text(s, str(n), x1, y + 0.05, 0.34, 0.32, size=14,
                          bold=True, color=INK if dark else WHITE, align="c")
            elif col:
                self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x1, y, bar, rh,
                           fill=col, line=None)
            self.text(s, it[0], x0, y, lab_w, lh, role=label_role, font=HEAD,
                      bold=True,
                      color=label_color or (WHITE if dark else INK))
            if it[1]:
                self.text(s, it[1], body_x, y + (0.0 if side else lh + pad),
                          body_w, vh, role=body_role,
                          color=SILVER if dark else BODY)
            y += rh + step
        return y - step

    def shape(self, s, kind, x, y, w, h, fill=None, line=None, lw=1.5):
        shp = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill is None:
            shp.fill.background()
        else:
            shp.fill.solid()
            shp.fill.fore_color.rgb = fill
        if line is None:
            shp.line.fill.background()
        else:
            shp.line.color.rgb = line
            shp.line.width = Pt(lw)
        shp.shadow.inherit = False
        if shp.has_text_frame:
            shp.text_frame.text = ""
        return shp

    def image(self, s, path, x, y, w=None, h=None):
        """Place an image, **preserving its aspect ratio**.

        Passing both width and height to python-pptx stretches the image to fill
        them. So when both are given we treat them as a bounding box: scale to
        fit inside, then centre. A distorted figure from a published paper is
        both ugly and a misrepresentation of someone else's data.

        Returns the rectangle the image actually occupies, `(x, y, w, h)`, which
        is not the box you asked for whenever the aspect ratios differ. Callers
        that put a caption underneath need the real rectangle, or the caption
        floats in the empty part of the box.
        """
        p = self._used(path)
        if w is not None and h is not None:
            from PIL import Image as _Image
            iw, ih = _Image.open(p).size
            scale = min(w / iw, h / ih)
            dw, dh = iw * scale, ih * scale
            x += (w - dw) / 2
            y += (h - dh) / 2
            w, h = dw, dh
        pic = s.shapes.add_picture(str(p), Inches(x), Inches(y),
                                   Inches(w) if w else None,
                                   Inches(h) if h else None)
        return (pic.left / 914400, pic.top / 914400,
                pic.width / 914400, pic.height / 914400)

    def image_centered(self, s, path, top=1.72, band=4.60, max_w=10.2):
        """Place a figure centred in the content band, sized from its own aspect.

        Callers used to pass a hand-picked x and width for every figure, which
        is a guess about the PNG's shape made in a different file. When the
        guess is wrong the figure sits off-centre with a gutter beside it, or
        comes out smaller than the slide can hold. Both were true of every
        image slide in session 21 before this existed: six figures, all pushed
        left, all about an inch narrower than they could be.

        The aspect is a property of the file, so it is read from the file. The
        figure fills the band's height unless that would take it past `max_w`,
        and it is centred in the band both ways.
        """
        from PIL import Image as _Image
        iw, ih = _Image.open(self._used(path)).size
        aspect = iw / ih
        w = min(max_w, band * aspect)
        h = w / aspect
        return self.image(s, path, (W - w) / 2, top + (band - h) / 2, w=w)

    # -- repeating layout elements ------------------------------------------
    # Words in a segment label that mean the students are working, not
    # watching. During those minutes the slide is deliberately static, so they
    # are excluded from the pacing check below.
    # "pose" and "paper" are the vocabulary of the single in-class rhythm
    # introduced in docs/lecture-design.md 5c -- pose on a slide, work on paper,
    # silent vote, argue. Without them a segment where the room is working in
    # silence is scored as exposition and reported as improvising.
    ACTIVITY_WORDS = ("group", "vote", "argue", "diagnostic", "laptops",
                      "worked set", "retrieval", "notes closed", "pause",
                      "i will not say", "in writing", "handout",
                      "pose", "paper", "on your own", "your own notes")

    # Board work is a third category, not a kind of exposition and not a kind
    # of student activity. During a derivation at the board the slide is static
    # for the same reason it is static during a vote -- it is not the medium --
    # so counting those minutes against the slide count flags a session that is
    # doing exactly the right thing.
    #
    # This is an obvious loophole, so it is a narrow and VISIBLE one: the
    # segment label has to say "board", which is a declaration in the deck
    # source, and pacing() reports board minutes as their own line rather than
    # folding them into student time. A deck that claims 40 minutes at the
    # board is making a claim you can read and disbelieve.
    BOARD_WORDS = ("board",)

    def header(self, s, badge, label):
        self._last_badge = badge
        """Time badge + segment label. Same look every time: this is signalling,
        and signalling is one of the few interventions that helps novices and
        experts equally.

        The badge is also the only machine-readable record of how long each
        segment lasts, so it is what `pacing()` measures.
        """
        self.segments.append((badge, label, self._in_step_run))
        dark = s._posb_dark
        # If this segment IS board work, say so on the slide. The label
        # already declares it for pacing(); this makes the same declaration
        # visible to the person who has to act on it.
        board = any(w in label.lower() for w in self.BOARD_WORDS)
        if board:
            self.board_glyph(s, M, 0.44)
        self.text(s, label.upper(), M + (0.5 if board else 0), 0.38,
                  9.5 - (0.5 if board else 0), 0.44, role="header", bold=True,
                  color=MINT if dark else MUTED)
        # The run sheet, small and out of the reading path. Nobody in row 8
        # needs to know the segment is four minutes long -- and when the
        # running order is still moving, printing a range is worse than
        # printing nothing, because it is read as a commitment.
        if self.show_badges:
            self.text(s, badge, W - M - 2.4, 0.44, 2.4, 0.34, role="badge",
                      color=MINT if dark else MUTED, align="r")
        self.text(s, str(len(self.prs.slides._sldIdLst)),
                  W - M - 0.6, H - 0.40, 0.6, 0.28, role="micro",
                  color=MINT if dark else MUTED, align="r")

    # -- derivations ---------------------------------------------------------
    def derivation(self, s_unused, badge, label, title, steps, closing=None,
                   note=None, dark=False, board=None, label_steps=False):
        """A derivation as a run of step slides, one line revealed at a time.

        WHY THIS EXISTS (7 September 2026). Sessions 3 and 4 put 37 and 32
        minutes of derivation on the blackboard. `docs/lecture-design.md` never
        sanctioned that -- it crept in -- and it has a cost the pacing numbers
        hide: the derivation of the QSSA validity condition, which PS1 Q3a
        assesses, existed only on an erased blackboard and in a board-notes file
        written in the instructor's stage directions. A student who missed class
        could not read it anywhere. The coverage-matrix contract ("nothing is
        assessed that was not demonstrated") was being satisfied only for people
        who were present and taking good notes under time pressure -- which is
        exactly the filter the bimodal-cohort design was meant to remove.

        The naive fix -- put the finished derivation on one slide -- is worse
        than the board, because a completed derivation shows the endpoint before
        the room has processed step one. What makes chalk work is the RATE, not
        the medium.

        So: one slide per step, each identical to the last plus one line. In the
        room it advances at the speed of the instructor's clicker; in the
        exported PDF each page is a step and the last page carries the whole
        argument. The deck is generated, so the near-duplicate slides cost
        nothing to author and one edit to `steps` propagates through all of them.

        `steps` is a list of (lhs, rhs, aside) triples. `aside` may be None.
        The final slide adds `closing`, which is the line the next slide
        inherits. `note` goes on the LAST step slide only -- speaker notes on
        the intermediate ones would be read out mid-derivation.
        """
        made = []
        for i in range(1, len(steps) + 1):
            s = self.dark() if dark else self.light()
            self._in_step_run = (i != len(steps))
            # Adam struck the segment label from all fifteen step slides of
            # session 6 before teaching it, 12 September. The label is the same
            # on every slide of a run -- it tells the room nothing it did not
            # know one click ago, and it competes with the title. The time
            # badge still prints, because that is the run sheet, and pacing()
            # reads the label from the header CALL rather than the rendering,
            # so nothing downstream notices. Pass label_steps=True to put it
            # back on every slide of a run.
            #
            # A STEP COUNTER is not that label and is not what he struck. The
            # objection to the label was that it is identical on every
            # slide, so it tells the room nothing it did not know one click
            # ago. "step 3 of 5" changes every click: it says where in the run
            # you are, which is the one thing five identically-titled slides
            # cannot otherwise tell anybody. It also restores the grey band,
            # so a step run stops looking like a different deck. Added
            # 25 October.
            self.header(s, badge,
                        label if label_steps else f"step {i} of {len(steps)}")
            self._in_step_run = False
            self.title(s, title)
            # Geometry adapts to the step count and to whether a closing box
            # has to be reserved: with five steps and a closing line the old
            # fixed 0.92 pitch ran the last aside underneath the box.
            # The title block ends at 1.49in, so the old fixed top of 1.62
            # left 0.13in -- eleven pixels on the wall -- between the
            # descender of the title and the cap of the first step. Every
            # other slide type uses rows(top=2.10) and gets 0.61in. Found by
            # measuring the rendered pages of session 23, where it affected
            # five consecutive slides; it was never specific to that session.
            #
            # But top is not free: it comes out of the pitch, and a pitch
            # under 0.86 suppresses the asides on every step but the live
            # one. Three runs in the course sit close enough to that line
            # that paying 0.48in for the gap would cost them their asides --
            # silently teaching less, which is the worse of the two defects.
            # So take the proper gap wherever the run can afford it, and
            # leave the tight runs exactly as they were.
            bottom = 5.52 if closing else 6.60
            n_steps = max(len(steps), 1)
            top = 2.10 if (bottom - 2.10) / n_steps >= 0.86 else 1.62
            pitch = (bottom - top) / n_steps
            # An aside is placed at y + max(0.40, eq_h) and is at least 0.44in
            # tall, so it reaches y + 0.84 at the very least. Admitting asides
            # at pitch 0.70 therefore guaranteed that any run whose pitch
            # landed in [0.70, 0.84) overlapped itself -- s19's five-step run
            # with a closing box sat at 0.78 and the build reported ten
            # overlapping pairs that the rendered page did not obviously show.
            # 0.86 is 0.84 plus a hair. Raised 25 October.
            asides = pitch >= 0.86
            if not asides and i == 1 and any(a for _l, _r, a in steps):
                # Suppressing asides stops the overlap but it also holds back
                # lines that were written to be read. The live step keeps its
                # aside (see the guard below); the earlier ones do not. Say so,
                # because silently teaching less is the worse failure of the
                # two and the fix is usually to drop the closing box.
                self.crowded_runs.append((title, round(pitch, 2), len(steps)))
            # A step label longer than the 3.9in column wraps to two lines, and
            # on a long run the pitch is smaller than two lines are tall -- so
            # row j runs into row j+1. Found in session 7's eight-step runs on
            # 12 September by rendering the PDF and looking at it. The fix is to
            # shorten the label, so say so at build time rather than silently
            # producing an overlap nobody sees until it is on the wall.
            if i == 1:
                # The cap is the column, measured, not a hand-set number: the
                # 44/58 written here were set when a step label rendered at
                # 16pt and became 25% too generous the day the scale moved to
                # 20. A label past the cap now gets the height it needs (see
                # below) -- this says it will cost a line.
                cap = line_cap(3.9, TYPE["body"])
                for lhs, _r, _a in steps:
                    if len(lhs) > cap:
                        print(f"  !! step label wraps onto a second line "
                              f"({len(lhs)} chars, cap {cap} at "
                              f"{TYPE['body']}pt): {lhs!r}")
                # Same failure on the right: the equation column is 7.9in at
                # 20pt, so a line past ~62 RENDERED characters wraps onto its
                # own aside. Count rendered, not source: _{NS} is five source
                # characters and two narrow glyphs, and counting the markup
                # flagged four session-6 equations that fit on the wall
                # perfectly well. Checked against the rendered PDF, 13 Sept.
                # ONLY WHEN THERE IS AN ASIDE TO COLLIDE WITH. The warning
                # names the failure exactly -- an equation wrapping onto ITS
                # OWN ASIDE -- but it fired on length alone, so a step with no
                # aside got flagged for a collision that cannot happen. The
                # design ledger's four steps carry no asides and tripped it
                # four times on every build while slide_fit reported the deck
                # clean. Four standing false alarms is how a gate stops being
                # read.
                eqcap = line_cap(7.9, TYPE["body"])
                for _l, rhs, _a in steps:
                    if not _a:
                        continue
                    shown = _MARKUP.sub(lambda m: m.group(2), rhs)
                    if len(shown) > eqcap:
                        print(f"  !! step equation wraps onto its aside "
                              f"({len(shown)} rendered chars, cap {eqcap} at "
                              f"{TYPE['body']}pt): {rhs!r}")
            for j, (lhs, rhs, aside) in enumerate(steps[:i]):
                y = top + j * pitch
                live = (j == i - 1)
                bar = (CYAN if dark else TEAL) if live else (
                    MUTED if dark else RULE)
                self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, M, y, 0.11,
                           min(pitch - 0.16, 0.62), fill=bar, line=None)
                # Both boxes get the height their text needs. They used to
                # get 0.52 and 0.42, which is one line at 16pt and one at
                # 20 -- fine until the scale moved and a wrapped label
                # started landing on the row below it.
                lab_h = max(0.52, text_height(lhs, 3.9, TYPE["body"]))
                eq_h = max(0.42, text_height(rhs, 7.9, TYPE["body"]))
                self.text(s, lhs, M + 0.34, y - 0.02, 3.9, lab_h, size=16,
                          font=HEAD, bold=True,
                          color=(WHITE if dark else INK) if live
                                else (MINT if dark else MUTED))
                self.text(s, rhs, M + 4.5, y - 0.02, 7.9, eq_h, size=20,
                          font=TEXT, bold=True,
                          color=(WHITE if dark else INK) if live
                                else (MINT if dark else MUTED))
                # On a crowded run the asides survive only on the live step;
                # on the earlier ones they are history and cost the room
                # nothing to lose.
                # ...and never running under the closing box. The first
                # version of this guard DROPPED such an aside, which silently
                # cost session 6 two lines it had been taught with -- including
                # "p cancels, and with it N_NS", which is the session's
                # punchline. So clamp it into the band above the box instead of
                # deleting it: one tight line at 13pt, which is what fits.
                if aside and (asides or live):
                    # MEASURE AT THE SIZE IT RENDERS AT. `size=` is the legacy
                    # path through `scale()`, and `scale()` maps EVERYTHING
                    # from 12.6 to 17.9 onto TYPE["body"] -- so the 14 and the
                    # 13 below are fictions: both set the aside at 20pt. This
                    # block measured the box at TYPE["caption"] (16) and then
                    # filled it at 20, under-measuring every aside by about
                    # 25%. A one-line aside survived on slack; any aside that
                    # WRAPPED overflowed its box and no gate said so, because
                    # nothing in this repo compares a measured box against a
                    # rendered one. Found 8 November by an agent reading this
                    # method against its own render.
                    #
                    # `derivation_fig` does NOT have this bug: it passes
                    # role="caption", which resolves straight off TYPE and so
                    # measures and renders at the same 16. Which leaves a real
                    # discrepancy, flagged rather than fixed here: the same
                    # element is 20pt in this method and 16pt in that one.
                    # Adam has taught with both and the choice is a legibility
                    # call, not a bug -- see docs/lecture-design.md.
                    ASIDE_PT = scale(14)            # == TYPE["body"] == 20
                    ay = y + max(0.40, eq_h)
                    ah = max(0.44, text_height(aside, 7.9, ASIDE_PT))
                    asz = 14
                    ceiling = 5.66 if closing else 7.00
                    if ay + ah > ceiling:
                        # Clamp to a line that actually exists at the size
                        # this will be set in, and SAY SO when the aside
                        # needed more than one -- the old 0.22 was one line
                        # at a point size the scale does not have.
                        ah = text_height("X", 7.9, ASIDE_PT)
                        ay = ceiling - ah - 0.02
                        if text_height(aside, 7.9, ASIDE_PT) > ah * 1.05:
                            print(f"  !! aside wraps but only one line fits "
                                  f"above the closing box "
                                  f"({len(aside)} chars): {aside!r}")
                    if ay > y + 0.30:          # never on top of the equation
                        self.text(s, aside, M + 4.5, ay, 7.9, ah, size=asz,
                                  italic=True, color=MINT if dark else MUTED)
            if i == len(steps) and closing:
                self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, M, 5.66,
                           W - 2 * M, 0.92,
                           fill=None if dark else WASH,
                           line=CYAN if dark else TEAL, lw=2)
                ch = text_height(closing, W - 2 * M - 0.6, TYPE["body"])
                if ch > 0.62:
                    print(f"  !! closing line needs {ch:.2f}in in a 0.62in "
                          f"box ({len(closing)} chars, cap "
                          f"{2 * line_cap(W - 2 * M - 0.6, TYPE['body'])}): "
                          f"{closing!r}")
                self.text(s, closing, M + 0.3, 5.84, W - 2 * M - 0.6,
                          max(0.62, ch), size=20, bold=True,
                          color=WHITE if dark else INK)
            # The board cue belongs on the LAST step only: the instruction is
            # "now that this is derived, put it on the wing", and showing it
            # earlier tells him to write a line that is not on screen yet.
            if i == len(steps) and board:
                self.to_board(s, board, y=6.68, size=14)
            if i == len(steps) and note:
                self.notes(s, note)
            made.append(s)
        # Only the last slide of a run counts toward the slide-rate check; the
        # others are the same slide at an earlier moment. Without this a
        # six-step derivation reads as six slides in four minutes and the
        # checker calls a carefully paced segment "rushed".
        self.step_slides += len(steps) - 1
        self.step_runs[badge] = self.step_runs.get(badge, 0) + len(steps)
        return made[-1]

    def derivation_fig(self, badge, label, title, steps, figs, closing=None,
                       note=None, board=None, label_steps=False):
        """A derivation with a picture that advances alongside the algebra.

        WHY THIS EXISTS (18 September 2026). Adam: the proofs on the slides are
        not clear enough, so he spends the time at the board explaining -- and
        that is where about ten minutes per class goes. Session 8 was the
        sharpest case: twenty-five slides of symbols about a plane that was
        never drawn, in a room where 5 of 21 had seen a phase portrait. He was
        the graphics engine, live, four times a period.

        `derivation()` has no room for a picture: its equation column runs to
        x = 13.1. So this is the same reveal -- one slide per step, each the
        last plus one line -- on a split slide. LEFT, 5.4in: one figure per
        step, so the drawing grows as the algebra does. RIGHT, 6.6in: the step
        stack, with the label ABOVE its equation instead of beside it, which is
        what pays for the picture.

        `figs` is a list the length of `steps`: a path per step, or None to
        keep the previous step's picture. The closing line, when given, sits
        under the algebra column rather than across the slide, so the figure
        keeps its full height.

        The narrower column costs about ten characters: 52 rendered characters
        at 20pt against derivation()'s 62. That is a feature, not a limit -- a
        line that does not fit is a step doing more than one move.
        """
        FX, FW = M, 5.4                       # figure column
        CX, CW = 6.4, W - M - 6.4             # algebra column, 6.6in
        TW = CW - 0.34                        # text column, inside the bar
        if len(figs) != len(steps):
            raise ValueError(f"derivation_fig: {len(steps)} steps but "
                             f"{len(figs)} figures for {title!r}")
        # A wrapped line is no longer an overlap -- the stack below measures
        # what it draws -- but it still costs column and reads as two moves,
        # so say so. The cap is derived from the type scale rather than
        # written down: the hand-set 52 and 58 were set when body text was
        # 16pt and were silently 25% too generous once it went to 20.
        cap = line_cap(TW, TYPE["body"])
        for lhs, rhs, _a in steps:
            # Rendered, not source: _{NS} is five source characters and two
            # narrow glyphs, and counting the markup flagged labels that sit
            # on one line perfectly well.
            for what, txt in (("equation", rhs), ("step label", lhs)):
                # MEASURE EACH LINE, not the whole string. A step that
                # deliberately carries two lines -- session 24 puts the
                # predator's and the prey's equations one above the other --
                # was measured as a single 63-character line and reported as
                # wrapping when nothing wrapped. `text_height` already splits
                # on "\n"; this check did not, so it cried wolf on exactly
                # the slides where two lines are the point, and a real wrap
                # would have been lost among its false alarms.
                longest = max(
                    (_MARKUP.sub(lambda m: m.group(2), line)
                     for line in str(txt).split("\n")),
                    key=len, default="")
                shown = longest
                if len(shown) > cap:
                    print(f"  !! split-slide {what} wraps ({len(shown)} "
                          f"rendered chars, cap {cap} at {TYPE['body']}pt): "
                          f"{txt!r}")
        if closing and text_height(closing, CW - 0.44, TYPE["body"]) > 0.85:
            print(f"  !! closing line overflows its box ({len(closing)} chars, "
                  f"cap {2 * line_cap(CW - 0.44, TYPE['body'])}): {closing!r}")

        made, current = [], None
        for i in range(1, len(steps) + 1):
            s = self.light()
            self._in_step_run = (i != len(steps))
            # THE STEP COUNTER, same as `derivation`. It was added there on
            # 25 October for the reason spelled out in that method -- five
            # identically-titled slides cannot otherwise tell the room where in
            # a run it is, and the counter also restores the grey band so a
            # step run stops looking like a different deck -- and it was never
            # carried across to here. So every `derivation_fig` run in the
            # course shipped with an EMPTY header band: on a deck with
            # show_badges off, four identically-titled slides with nothing at
            # all in the eyebrow. Found 8 November by a critic reading
            # session 25's pages one after another; no gate looks at the
            # header band.
            #
            # ON `label` BEING DISCARDED HERE. It is, and so is `derivation`'s
            # -- that is the 25 October decision, not a second bug: in a step
            # run the counter REPLACES the label, because the label is already
            # the same on every slide of the run and the counter is not. A
            # critic reading session 24 on 8 November flagged the five dead
            # labels this deck passes ("build - the length scale, derived",
            # and four more) as a separate defect. They are dead, but the
            # repair is for the CALLER to stop passing them or to set
            # `label_steps`; changing the eyebrow to carry both would restyle
            # every step run in twelve decks, nine of them already taught.
            self.header(s, badge,
                        label if label_steps else f"step {i} of {len(steps)}")
            self._in_step_run = False
            self.title(s, title)
            # The picture. Full height of the body whether or not there is a
            # closing line, because the closing line lives in the other column.
            current = figs[i - 1] or current
            if current:
                self.image(s, current, FX, 1.66, FW, 4.95)
            # THE STACK IS SIZE-AWARE, and it has to be. At the old sizes a
            # seven-step run overflowed its column and every line collided
            # with the next -- 40 overlapping pairs across s11-s17 of session
            # 10, which is the defect tools/slide_fit.py was written to find.
            #
            # Completed steps are the RECORD; the live step is the WORK. So
            # they are typeset differently: a finished line keeps its label and
            # its equation at caption size, and only the live step gets body
            # size plus its aside. Seven steps fit where uniform sizing fits
            # four, and the eye lands on the line being derived.
            top, bottom = 1.62, (5.40 if closing else 6.62)
            # EVERY BOX IS MEASURED, not guessed from a line count. The
            # previous version multiplied the point size by a fixed 1.35 and
            # assumed one line per label and one per equation; a 46-character
            # label in a 5.9in column at 20pt is two lines, so the equation
            # under it landed on top of it and the next step landed on both.
            # That was 12 of the 76 overlapping pairs in this session.
            asz = TYPE["body"] if self.aside_standard else TYPE["caption"]

            def _geo(lhs, rhs, aside, live, with_rhs, keep_asides=True):
                sz = TYPE["body"] if live else TYPE["caption"]
                lh = text_height(lhs, TW, sz)
                rh = text_height(rhs, TW, sz) if (live or with_rhs) else 0.0
                show_aside = bool(aside) and (
                    live or (self.aside_standard and keep_asides))
                ah = text_height(aside, TW, asz) if show_aside else 0.0
                return lh + rh + ah, lh, rh, ah
            # Fit the stack; if it will not fit, drop the finished equations
            # and fit again. Completed steps are the RECORD and the live step
            # is the WORK, so the record is what gives way first.
            # Give way in this order: completed ASIDES first, then completed
            # EQUATIONS. An aside is the step's provenance and an equation is
            # the step itself, so the equation is worth more column.
            for keep_asides, with_rhs in ((True, True), (False, True),
                                          (False, False)):
                geo = [_geo(l, r, a, j == i - 1, with_rhs, keep_asides)
                       for j, (l, r, a) in enumerate(steps[:i])]
                need = sum(g[0] for g in geo)
                if need + 0.05 * i <= bottom - top:
                    break
            gap = max(0.04, min(0.22, (bottom - top - need) / max(i, 1)))
            if i == len(steps) and need > bottom - top + 0.05:
                print(f"  !! step stack overruns its column by "
                      f"{need - (bottom - top):.2f}in -- shorten a label, an "
                      f"equation or an aside in {title!r}")
            y = top
            for j, (lhs, rhs, aside) in enumerate(steps[:i]):
                live = (j == i - 1)
                col = INK if live else MUTED
                block, lab, eqh, ash = geo[j]
                role = "body" if live else "caption"
                self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, CX, y + 0.02, 0.11,
                           max(block - 0.12, 0.18), fill=TEAL if live else RULE,
                           line=None)
                self.text(s, lhs, CX + 0.34, y, TW, lab, role=role,
                          font=HEAD, bold=True, color=col)
                if eqh:
                    self.text(s, rhs, CX + 0.34, y + lab, TW, eqh, role=role,
                              font=TEXT, bold=True, color=col)
                if ash:
                    # Measured with `asz`, so rendered with `asz`. Measuring
                    # at one size and filling at another is the bug that sat
                    # in `derivation` until 8 November, where a wrapped aside
                    # overflowed its box by ~25% with no gate reporting it.
                    self.text(s, aside, CX + 0.34, y + lab + eqh, TW, ash,
                              role=("body" if self.aside_standard
                                    else "caption"),
                              italic=True, color=MUTED)
                y += block + gap
            if i == len(steps) and closing:
                self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, CX, 5.58, CW, 1.05,
                           fill=WASH, line=TEAL, lw=2)
                self.text(s, closing, CX + 0.22, 5.70, CW - 0.44, 0.85,
                          size=20, bold=True, color=INK)
            if i == len(steps) and board:
                self.to_board(s, board, y=6.68, size=14)
            if i == len(steps) and note:
                self.notes(s, note)
            made.append(s)
        self.step_slides += len(steps) - 1
        self.step_runs[badge] = self.step_runs.get(badge, 0) + len(steps)
        return made[-1]

    # -- "go to the board" --------------------------------------------------
    def board_glyph(self, s, x, y, w=0.34, h=0.26):
        """A small chalkboard, drawn from shapes rather than a font glyph.

        Adam, 7 September 2026: he needs to know from the SLIDE, not from the
        notes, when he is meant to leave the screen and write. Drawn rather than
        typed because an emoji or a dingbat depends on a font being present, and
        this deck has already lost a session's worth of subscripts to exactly
        that (see MISSING_GLYPHS).
        """
        dark = s._posb_dark
        ink = CYAN if dark else TEAL
        self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
                   fill=ink, line=None)
        # two chalk strokes
        self.shape(s, MSO_SHAPE.RECTANGLE, x + 0.06, y + 0.08, w - 0.16, 0.022,
                   fill=WHITE if not dark else INK, line=None)
        self.shape(s, MSO_SHAPE.RECTANGLE, x + 0.06, y + 0.145, w - 0.24, 0.022,
                   fill=WHITE if not dark else INK, line=None)
        # the ledge
        self.shape(s, MSO_SHAPE.RECTANGLE, x - 0.03, y + h, w + 0.06, 0.035,
                   fill=MUTED if not dark else SILVER, line=None)

    def to_board(self, s, text, y=6.42, size=14):
        """An explicit cue: leave the screen and write this.

        Used inside slide-resident sessions, where the derivation is projected
        but two or three results still have to go on the wing and stay there.
        The header cue (see `header`) covers whole board SEGMENTS; this covers
        a single instruction in the middle of one.
        """
        dark = s._posb_dark
        self.board_glyph(s, M, y - 0.02)
        self.text(s, text, M + 0.5, y, W - 2 * M - 0.5, 0.32, size=size,
                  bold=True, color=CYAN if dark else TEAL)

    def title(self, s, txt, y=0.95, size=32):
        # The box gets the height the title needs, not a flat 0.95. The text is
        # top-anchored, so this moves nothing on the wall -- but a 0.95in box
        # holding one 0.54in line reads to the fit check as 0.4in of occupied
        # space that is not occupied, and reported a collision against the
        # derivation stack on every step slide of this course. Measured, a
        # one-line title clears the stack and a two-line one really does
        # collide with it, which is the thing worth being told.
        self.text(s, txt, M, y, W - 2 * M,
                  max(0.54, text_height(txt, W - 2 * M, scale(size))),
                  size=size, font=HEAD, bold=True,
                  color=WHITE if s._posb_dark else INK)

    def foot(self, s, txt, y=6.75):
        """The italic line at the bottom of a slide.

        SIZE AND PLACE ARE ADAM'S, twice over. 12 September he took it from
        11.5 to 13 by hand; 13 September, from 13 to 16, and moved every one he
        touched down to roughly 6.75 -- the foot belongs against the bottom
        edge, not floating above it, and at 13pt it was not readable from row
        8. Callers that pass y explicitly are honoured; the default is where he
        put them.
        """
        # Stops short of the slide number, which lives in the bottom-right
        # corner -- at 16pt a full-width foot collides with it on every slide.
        wid = W - 2 * M - 0.72
        # A long foot wraps, and the box grows UPWARD from the bottom edge so
        # that it never runs off the slide. Growing upward is honest rather
        # than safe: it puts the foot into whatever sits above it, and the
        # fit check then reports the collision. Past two lines the foot is not
        # a foot any more, so say so here, where it can be cut.
        need = text_height(txt, wid, TYPE["caption"])
        two = 2 * TYPE["caption"] / 72.0 * LINE
        if need > two + 0.02:
            print(f"  !! foot runs to {need / (TYPE['caption'] / 72.0 * LINE):.0f} "
                  f"lines ({len(str(txt))} chars, {2 * line_cap(wid, TYPE['caption'])} "
                  f"fits): {str(txt)[:60]!r}...")
        h = max(0.56, need)
        self.text(s, txt, M, y + 0.56 - h, wid, h, role="caption",
                  italic=True, color=SILVER if s._posb_dark else MUTED)

    def sources(self, s, pairs, y=6.62):
        """Source lines, each attached to the claim it actually supports.

        A single citation in the footer reads as "the source for this slide",
        and stops being true the moment a second source appears on it -- which
        is exactly what happened when a movie from one paper landed under a
        number from another. Taking (what, citation) pairs makes the omission
        visible while you are writing the slide rather than while someone is
        looking at it.

            d.sources(s, [("D = 7.7 µm²/s", "Elowitz et al. 1999"),
                          ("movie", "Valverde-Mendez et al. 2025, Movie S4")])
        """
        dark = s._posb_dark
        wid = (W - 2 * M) / len(pairs)
        for i, (what, cite) in enumerate(pairs):
            x = M + i * wid
            # NOT .upper(): these labels carry units, and case is meaningful
            # in a unit. "µm²/s" upper-cases to "MM²/S", which is a different
            # quantity and a thousand times bigger.
            wh = max(0.26, text_height(what, wid - 0.25, TYPE["caption"]))
            self.text(s, what, x, y, wid - 0.25, wh, role="caption",
                      bold=True, color=CYAN if dark else TEAL)
            self.text(s, cite, x, y + wh, wid - 0.25,
                      max(0.44, text_height(cite, wid - 0.25, TYPE["caption"])),
                      role="caption", italic=True,
                      color=SILVER if dark else MUTED)
        return y + 0.6

    def notes(self, s, txt):
        """Set the speaker notes for a slide.

        This used to ASSIGN, which meant a second call on the same slide
        silently destroyed the first. That is not a theoretical hazard:
        inserting a slide into a deck without giving it its own
        `s = d.light()` leaves two notes() calls pointing at one slide, and
        three notes were lost that way in s18 on 25 October -- found only by
        unzipping the pptx and mapping notesSlides back to slides.

        So it appends, and the build reports it. A slide carrying two notes
        is nearly always an editing mistake; the author should be told rather
        than lose a paragraph to a method that looked like it worked.
        """
        tf = s.notes_slide.notes_text_frame
        if tf.text.strip():
            self.doubled_notes.append(
                (len(self.prs.slides._sldIdLst), tf.text.strip()[:58]))
            tf.text = tf.text.rstrip() + "\n\n" + txt
        else:
            tf.text = txt

    # -- the paper-figure slot ----------------------------------------------
    def unattributed(self, s, x, y, w, note="source not yet identified"):
        """A visible ATTRIBUTION NEEDED stamp, on the slide, not in the notes.

        A speaker note is invisible in presentation mode, so a figure whose
        source is unresolved can be projected in front of eighty people with
        nothing to stop it. This is the stop: an amber bar that is impossible to
        miss while rehearsing and embarrassing enough to remove before delivery.

        The intended lifecycle is that this call gets deleted, not that it gets
        tolerated.
        """
        self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, 0.42,
                   fill=None, line=AMBER, lw=2)
        self.text(s, "ATTRIBUTION NEEDED", x + 0.15, y + 0.06, 1.75, 0.3,
                  size=10, bold=True, color=AMBER)
        self.text(s, note, x + 1.95, y + 0.07, w - 2.1, 0.3, size=12,
                  italic=True, color=AMBER)
        self.unattributed_figures.append(note)
        return y + 0.42

    def paper_figure(self, s, key, x, y, w, h, ref, caption,
                     show_caption=False):
        """Embed a figure from a published paper -- if it is available locally.

        Copyrighted figures cannot live in this public CC BY repository. So the
        image is looked up in `private/paper-figures/<key>.png`, which is
        gitignored:

          * present  -> the real figure is embedded (your classroom deck)
          * absent   -> a labelled slot is drawn naming the exact figure
                        (what CI builds, and what a fork sees)

        Same source, same command, two outputs. Nothing is ever edited by hand.
        """
        img = _resolve_paper_figure(key)
        if img.exists():
            ix, iy, iw, ih = self.image(s, img, x, y, w, h)   # records img
            # 0.28in held a 14pt ref on one line. At caption size a long ref
            # in a narrow column wraps, so the box has to grow -- but growing
            # it unconditionally pushed the caption into whatever the caller
            # placed underneath (session 10 slide 7). Grow it only when the
            # ref will actually wrap: at 16pt a column holds about 9 characters
            # per inch.
            # Reserve at the size this will actually RENDER at, not at the
            # number passed. scale() maps a bare size=14 up onto the 20pt
            # content floor, so reserving at TYPE["caption"] (16) under-counted
            # every citation by 25% and a two-line ref in a narrow column ran
            # into whatever the caller placed beneath it. Fixed 25 October;
            # s18 and s19 had each worked around it locally.
            # A portrait panel is only about 3in wide, and a journal
            # citation set to that column wraps onto three lines and lands
            # on the foot line. The citation is not part of the figure, so
            # it need not live inside the figure's width.
            #
            # But widen it ONLY when it actually wraps badly. A first cut
            # gave every panel narrower than 4.6in a 4.6in citation box,
            # which pushed the citations on s10 slide 6 and s19 slide 37 --
            # both already taught, both wrapping onto nothing -- into
            # neighbouring text. The test is the symptom, not the width.
            one_line = text_height("Xg", 99.0, scale(14))
            rw, rx = iw, ix
            if text_height(ref, iw, scale(14)) > 2.2 * one_line:
                rw = min(max(iw, 4.6), W - 2 * M)
                rx = min(max(M, ix + iw / 2 - rw / 2), W - M - rw)
            ref_h = max(0.30, text_height(ref, rw, scale(14)))
            self.text(s, ref, rx, iy + ih + 0.04, rw, ref_h, size=14,
                      italic=True, color=MUTED if not s._posb_dark else SILVER,
                      align="c")
            # THE CAPTION. Until 25 October this argument was accepted,
            # carried through 62 call sites across the course, and then
            # silently dropped on every slide where the figure actually
            # EXISTED -- it was only ever drawn on the amber placeholder that
            # CI sees. So the public build showed the reading of each figure
            # and the classroom build showed a bare journal panel and a
            # citation line, with nothing saying what the room was looking at.
            #
            # Rendering it unconditionally is the right end state and it is
            # not what this change does, because it reflows nine decks --
            # several already taught -- with new overlaps and off-slide
            # shapes. So it is opt-in per call site, and every caller that
            # passes a caption WITHOUT asking for it is counted and reported
            # at build time. The debt is now visible and finite instead of
            # silent. Flip the default once the list is empty.
            if caption and show_caption:
                # Same column as the citation, for the same reason.
                cap_h = max(0.30, text_height(caption, rw, scale(14)))
                self.text(s, caption, rx, iy + ih + 0.04 + ref_h + 0.06,
                          rw, cap_h, size=14,
                          color=INK if not s._posb_dark else MINT,
                          align="c")
            # A slot whose aspect ratio does not match the figure's wastes the
            # space it reserved: the image shrinks to fit and lands small in a
            # big empty box. Cheap to detect, invisible until you look at the
            # rendered slide, so detect it.
            if caption and not show_caption:
                self.dropped_captions.append((key, " ".join(
                    str(caption).split())[:58]))
            fill = (iw * ih) / (w * h)
            if fill < 0.75:
                self.loose_slots.append(
                    (key, round(fill, 2), (round(w, 2), round(h, 2)),
                     (round(iw, 2), round(ih, 2))))
            return True

        self.missing_figures.append((key, ref))
        box = self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
                         fill=CARD, line=AMBER, lw=2)
        box.line.dash_style = 4      # dashed
        self.text(s, "FIGURE FROM THE PAPER", x, y + h / 2 - 0.55, w, 0.3,
                  size=11, bold=True, color=AMBER, align="c")
        self.text(s, ref, x, y + h / 2 - 0.22, w, 0.35, size=14, font=HEAD,
                  bold=True, color=INK, align="c")
        self.text(s, caption, x + 0.2, y + h / 2 + 0.14, w - 0.4, 0.6,
                  size=11.5, italic=True, color=MUTED, align="c")
        return False

    # -- the reading handed out at the end of this class ---------------------
    def assigned_here(self):
        """Papers this session hands out: the ones the NEXT session discusses.

        Read from readings.yaml through the same resolver the checker uses, so
        the slide and docs/readings.md cannot say different things.
        """
        from tools.build_readings import resolve
        rows, errors = resolve(readings_spec(), sessions())
        if errors:
            raise RuntimeError(
                "readings.yaml does not validate, so no deck can be built from "
                "it. Run `python tools/build_readings.py` to see why.")
        return [r for r in rows if r["assign"] == self.session]

    def previewed_here(self):
        """Papers named as coming, weeks before they are assigned.

        See the note on `preview_in` in tools/build_readings.py. This is the
        answer to abstract machinery with no visible destination: the paper is
        named now, the obligation arrives later.
        """
        from tools.build_readings import resolve
        rows, _ = resolve(readings_spec(), sessions())
        return [r for r in rows if self.session in (r.get("preview") or [])]

    def coming_up(self, s, y=6.35, size=16):
        """One line: the paper this session is building toward."""
        rows = self.previewed_here()
        if not rows:
            return False
        dark = s._posb_dark
        r = rows[0]
        when = sessions().get(r["discuss"], {}).get("date")
        when = when.strftime("%d %B").lstrip("0") if when is not None else "later"
        self.text(s, f"BUILDING TOWARD  —  {r['short']}, session {r['discuss']}, {when}",
                  M, y, W - 2 * M, 0.3, size=size, bold=True,
                  color=CYAN if dark else TEAL)
        return True

    def discussed_here(self):
        """Papers this session discusses -- i.e. what they were told to read."""
        from tools.build_readings import resolve
        rows, _ = resolve(readings_spec(), sessions())
        return [r for r in rows
                if r["discuss"] == self.session
                or self.session in (r.get("again") or [])]

    def assigned_on(self, x, y, w, s, prefix="You read this for today",
                    key=None):
        """A one-line reminder of when the reading for this session went out.

        Small, and it earns its place: it is the visible half of the contract.
        Students who see the date on the slide learn that the assignment is
        real, which is most of why they do it the following week.

        `key` exists because of a date that was wrong for three weeks without
        looking wrong (5 October 2026). A slide about a paper carried over from
        the PREVIOUS session still called `assigned_on`, which reads the FIRST
        paper this session discusses and prints ITS assignment date -- under a
        prefix naming the carried paper. The two dates were a single meeting
        apart, so the sentence scanned perfectly and said the wrong thing. Name
        the paper when the slide is not about this session's own reading, and a
        key that this session does not carry raises rather than printing
        something plausible.
        """
        rows = self.discussed_here()
        if key is not None:
            from tools.build_readings import resolve
            allrows, _ = resolve(readings_spec(), sessions())
            rows = [r for r in allrows if r["key"] == key]
            if not rows:
                raise ValueError(
                    f"assigned_on: no reading keyed {key!r} in readings.yaml")
        if not rows:
            return 0
        when = sessions()[rows[0]["assign"]]["date"].strftime("%A %d %B").replace(" 0", " ")
        self.text(s, f"{prefix} — assigned {when}.", x, y, w, 0.3, size=11,
                  italic=True, color=SILVER if s._posb_dark else MUTED)
        return len(rows)

    def assignment(self, s, y=5.55, label="Before next class", row_h=None):
        """Render the reading due at the next meeting. Returns the box bottom.

        Returning the bottom rather than a count so callers can put the next
        thing under it: the box grows with the number of papers, and a hard-coded
        y below it is a collision waiting for the second reading to be added.

        Nothing is typed here. If readings.yaml says session N+1 discusses a
        paper, the slide says so; if the paper moves, the slide moves with it.
        A deck that quietly disagrees with the syllabus is how a class ends up
        arguing about a paper half the room has not read.
        """
        rows = self.assigned_here()
        self.assignment_rendered = True
        if not rows:
            return y

        # Required first, optional last -- the order they should be done in,
        # not alphabetical order, which is what the file happens to be sorted by.
        rows = sorted(rows, key=lambda r: (not r["required"], r.get("key", "")))

        # One or two papers get a two-line blurb; three (session 9) would
        # overflow the slide, so they fall back to a single line.
        # row_h: pass one when the box has a slide to itself. At the packed
        # default a wrapped blurb runs into the NEXT row's citation -- the
        # blurb box ends 0.02 in before it. Session 24 carries two required
        # papers plus four optional, so session 23's box is six rows and
        # cannot share a slide at any row height.
        # row_h USED to be a pair of hand-set constants, 0.74 and 0.56. They
        # were measured against the literal sizes below (14 for the citation,
        # 12.5/11.5 for the blurb) and then scale() started mapping those onto
        # the legibility floors -- 14 -> 20 and both blurb sizes -> 16 -- so
        # every box in this card became shorter than one line of the type it
        # holds, and the ink rendered outside it into the next row. Measure
        # instead: ask each row how tall it actually is and pitch the card to
        # the largest. Never shrink below the old constants, so a card that
        # fitted before still fits.
        CITE_H = TYPE["body"] / 72.0 * LINE
        one = TYPE["caption"] / 72.0 * LINE
        cite_x_probe = M + 1.5
        blurb_w = W - M - 0.2 - cite_x_probe
        floor = 0.74 if len(rows) <= 2 else 0.56
        if row_h is None:
            tall = max(text_height(r.get("slide_focus")
                                   or first_sentence(r.get("focus")) or "",
                                   blurb_w, TYPE["caption"])
                       for r in rows)
            row_h = max(floor, CITE_H + max(tall, one) + 0.04)
        h = 0.52 + row_h * len(rows)
        # The box grows with the number of readings, and a deck written when
        # there was one paper will happily run it off the bottom when a second
        # is added. Clamp, and tell the build so the deck gets reflowed rather
        # than shipped with a box hanging over the edge.
        if y + h > H - 0.18:
            self.assignment_overflow = (self.session, round(y, 2),
                                        round(y + h - (H - 0.18), 2))
            y = H - 0.18 - h
        dark = s._posb_dark
        nxt = sessions().get(self.session + 1)
        when = nxt["date"].strftime("%A").rstrip() if nxt else "next class"
        self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, M, y, W - 2 * M, h,
                   fill=None if dark else WASH, line=CYAN if dark else TEAL, lw=1.5)
        self.text(s, f"{label.upper()} — {when.upper()}", M + 0.3, y + 0.1,
                  6.0, 0.28, size=11.5, bold=True, color=CYAN if dark else TEAL)
        for i, r in enumerate(rows):
            yy = y + 0.4 + i * row_h
            tag = "READ" if r["required"] else "OPTIONAL"
            # AMBER on the dark card measured 3.6:1 -- below AA. CYAN/MINT
            # both clear 4.5:1 on this background.
            # TAG_W is the tag column, and CITE_X is where the citation
            # starts. They were 1.05 and 1.3 against a box starting at
            # M + 0.3 -- so the tag box ended at M + 1.35 and overlapped the
            # citation by 0.05in on every row of every assignment card. With
            # "READ" the tag text stops well short and nothing shows; with
            # "OPTIONAL" it does not, and the two run together on any machine
            # whose fonts set that word even slightly wide. slide_fit does not
            # catch it -- it measures the boxes the builder declares, and
            # these two were declared overlapping. Six decks carry an OPTIONAL
            # tag (s9, s12, s16, s23, s24, s27); session 27 had a per-slide
            # patch nudging the citation by hand, which is fixed here instead.
            # Keep CITE_X >= M + 0.3 + TAG_W.
            TAG_W, CITE_X = 1.05, M + 1.5
            self.text(s, tag, M + 0.3, yy + 0.02, TAG_W, 0.26, size=11,
                      bold=True,
                      color=(CYAN if dark else AMBER) if r["required"] else MUTED)
            self.text(s, short_cite(r), CITE_X, yy, W - M - 0.2 - CITE_X,
                      CITE_H, size=14, bold=True,
                      color=WHITE if dark else INK)
            # `slide_focus` if readings.yaml supplies one, else the first
            # sentence of `focus`. The focus text is written for the
            # readings page and runs long; on a slide it clipped.
            blurb = r.get("slide_focus") or first_sentence(r.get("focus"))
            # A blurb that wraps past its box does not get clipped -- it
            # renders outside, into the NEXT row's citation, and the only
            # thing that notices is a person looking at the slide. Font
            # metrics differ between machines, so a blurb that fits where the
            # deck was built can wrap where it is presented. Say so at build
            # time, with the number of characters to cut.
            bw = W - M - 0.2 - CITE_X
            # The packed row height declared a 0.26in blurb box while one
            # line of caption type is 0.269in, so the box was shorter than a
            # single line could ever be: it reported zero lines of capacity
            # and rendered its ink outside itself. Floor it at one line. The
            # row still fits -- 0.28 for the citation plus one line is 0.549
            # against a 0.56 packed row.
            need = text_height(blurb, bw, TYPE["caption"])
            bh = max(need, one)
            # The row was pitched to hold this, so a warning here means the
            # caller forced row_h and the blurb no longer fits under it.
            if CITE_H + bh > row_h + 0.02:
                fits = max(1, int((row_h - CITE_H) / one))
                print(f"  !! reading blurb for {r.get('key', '?')} needs "
                      f"{need / one:.0f} lines in {fits}; cut about "
                      f"{max(1, len(blurb) - line_cap(bw, TYPE['caption']) * fits)} "
                      f"characters: {blurb[:50]!r}")
            self.text(s, blurb, CITE_X, yy + CITE_H, bw, bh,
                      size=12.5 if row_h > 0.6 else 11.5,
                      italic=True, color=MINT if dark else BODY)
        return y + h

    # -- video ---------------------------------------------------------------
    def movie(self, s, path, x, y, w, h, poster=None, caption=None):
        """Embed a video, letterboxed into the box and centred.

        PowerPoint plays an embedded mp4 in presentation mode; the poster frame
        is what shows until you click it, so it should be the END state of the
        clip rather than the first frame -- a still of the finished picture
        reads as a figure if the video never gets played, which happens more
        often than anyone admits.
        """
        from pptx.util import Inches as _In
        p = self._used(path)
        post = Path(poster) if poster else p.with_name(p.stem + "_poster.png")
        if not post.is_absolute():
            post = ROOT / post
        if not post.exists():
            post = _extract_poster(p, post)
        self._used(post)

        if post.exists():
            from PIL import Image as _Image
            iw, ih = _Image.open(post).size
            scale = min(w / iw, h / ih)
            dw, dh = iw * scale, ih * scale
            x += (w - dw) / 2
            y += (h - dh) / 2
            w, h = dw, dh

        s.shapes.add_movie(str(p), _In(x), _In(y), _In(w), _In(h),
                           poster_frame_image=str(post) if post.exists() else None,
                           mime_type="video/mp4")
        if caption:
            self.text(s, caption, x, y + h + 0.04, w, 0.28, size=12,
                      italic=True, align="c",
                      color=SILVER if s._posb_dark else MUTED)
        return y + h

    def paper_movie(self, s, key, x, y, w, h, ref, caption):
        """A movie from a published paper -- if it is available locally.

        Exactly the paper_figure contract, for video. Present in
        private/paper-movies/<key>.mp4 -> embedded. Absent -> a labelled slot
        naming the movie and where to get it, so the public build and a fork
        see an instruction rather than a hole.

        Supplementary movies are usually the one part of a paper that cannot be
        replaced by a still, which is exactly why they are worth the trouble.
        """
        mp4 = PAPER_MOVIES / f"{key}.mp4"
        if mp4.exists():
            bottom = self.movie(s, mp4, x, y, w, h, caption=ref)
            return True

        self.missing_movies.append((key, ref))
        box = self.shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h,
                         fill=CARD, line=AMBER, lw=2)
        box.line.dash_style = 4
        self.text(s, "▶  MOVIE FROM THE PAPER", x, y + h / 2 - 0.6, w, 0.3,
                  size=11, bold=True, color=AMBER, align="c")
        self.text(s, ref, x, y + h / 2 - 0.26, w, 0.35, size=14, font=HEAD,
                  bold=True, color=INK, align="c")
        self.text(s, caption, x + 0.2, y + h / 2 + 0.12, w - 0.4, 0.7,
                  size=11.5, italic=True, color=MUTED, align="c")
        self.text(s, f"private/paper-movies/{key}.mp4", x, y + h - 0.28, w, 0.25,
                  size=12, italic=True, color=MUTED, align="c")
        return False

    # -- pacing --------------------------------------------------------------
    def pacing(self, total=89, thin=4.5):
        """Minutes of exposition per slide, per segment.

        The failure this catches: a segment where you talk for eight minutes
        with nothing on the screen changing. That is not a short lecture, it is
        an improvised one, and it is invisible in the source -- the deck looks
        fine, the slide looks fine, and only the ratio gives it away.

        Reference point: the 2025 decks ran about 2.2 minutes per slide, with
        almost no student working time. This course gives 35-48% of the period
        back to the students, so the exposition slide count halves -- but the
        RATE should not change much. Anything past `thin` minutes on one
        exposition slide is flagged.

        It also enforces a ceiling on student work: no single block longer
        than ten minutes. That is a teaching judgement, not a measurement --
        past ten minutes the fast half has finished and stopped and the slow
        half has stalled, and neither is being taught. Two eight-minute blocks
        with a debrief between them are worth more than one twenty.

        Segments whose label names an activity are excluded from the slide
        rate: during a vote or a handout set the slide is static on
        purpose. So are segments whose
        label says "board" -- see BOARD_WORDS -- but those are reported
        separately, because "I will derive this at the board" is a claim about
        how the session runs and should not hide inside the student-time number.

        Returns (rows, summary).
        """
        rows, expo_min, expo_slides, act_min, board_min = [], 0, 0, 0, 0
        # Adam's rule, August 2026: no single stretch of student work may run
        # longer than this. A long block is not more practice, it is less
        # teaching -- the room drifts, the fast half finishes and stops, and
        # nobody is being taught for the back half of it. Split it and put
        # something in between.
        MAX_ACTIVITY = 10
        merged, last = [], None
        for badge, label, is_step in self.segments:
            # An intermediate slide in a derivation run is the SAME slide at
            # an earlier moment, not another slide's worth of material. Counting
            # it would make a six-step derivation read as six slides in four
            # minutes and report a carefully paced segment as rushed.
            if badge == last and merged:
                if not is_step:
                    merged[-1][2] += 1
            else:
                merged.append([badge, label, 0 if is_step else 1])
                last = badge
        for row in merged:
            row[2] = max(row[2], 1)

        # A derivation run is one slide revealed a line at a time, so
        # slides-per-minute is the wrong measure of it. What matters is whether
        # there are enough STEPS for the time: past this many minutes on one
        # step the reveal has stopped pacing anything and the room is watching
        # a static slide again.
        MAX_MIN_PER_STEP = 3.0
        for badge, label, k in merged:
            nums = re.findall(r"\d+", badge)
            mins = int(nums[1]) - int(nums[0]) if len(nums) >= 2 else 0
            low = label.lower()
            activity = any(w in low for w in self.ACTIVITY_WORDS)
            board = (not activity) and any(w in low for w in self.BOARD_WORDS)
            # A header that matches NEITHER list is counted as exposition by
            # default, and that default is silent and wrong often enough to
            # matter: session 8 spent a fortnight reported at 22% student time
            # because its handout segment was headed "Faded set", which is on
            # no list, so twelve minutes of student work were counted as me
            # talking. A design decision was taken on that number. So an
            # unmatched header is now reported rather than assumed.
            if not activity and not board and mins >= 4:
                self.unclassified.append((badge, label, mins))
            n_steps = self.step_runs.get(badge, 0)
            if activity:
                act_min += mins
            elif board:
                board_min += mins
            else:
                expo_min += mins
                expo_slides += k
            rows.append({"badge": badge, "label": label, "slides": k,
                         "minutes": mins, "activity": activity, "board": board,
                         "steps": n_steps,
                         "per_slide": mins / k if k else 0,
                         "per_step": mins / n_steps if n_steps else 0,
                         "long": activity and mins > MAX_ACTIVITY,
                         # A step run is exempt from the slide-rate check and
                         # held to the per-step one instead.
                         "sparse": bool(n_steps) and mins / n_steps > MAX_MIN_PER_STEP,
                         "thin": (not activity) and (not board)
                                 and (not n_steps)
                                 and k and mins / k > thin})
        rate = expo_min / expo_slides if expo_slides else 0
        return rows, {"exposition_min": expo_min, "exposition_slides": expo_slides,
                      "min_per_slide": rate, "activity_min": act_min,
                      "activity_frac": act_min / total if total else 0,
                      "board_min": board_min, "max_activity": MAX_ACTIVITY,
                      "bad_glyphs": self.bad_glyphs,
                      "loose_subscripts": self.loose_subscripts,
                      "long": [r for r in rows if r["long"]],
                      "sparse": [r for r in rows if r["sparse"]],
                      "max_min_per_step": MAX_MIN_PER_STEP,
                      "thin": [r for r in rows if r["thin"]]}

    # -- output --------------------------------------------------------------
    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(path))
        return path
