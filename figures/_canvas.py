"""Canvas and type-floor helpers shared by the late-term figure modules.

These four functions were written inside `figures/s25_populations.py` in
November 2026 and are lifted here unchanged in contract so that s26, s27 and
s28 do not each carry their own copy. **s25 keeps its own definitions** — it
is a taught session and copying it into a shared import for tidiness is not
worth the risk of changing a figure that has already been on a wall. When s25
is next rebuilt for some other reason, it can import from here and its local
copies can go.

Why each one exists, in one line apiece (the long versions are in s25):

- `settle` — `tight_layout` is content-dependent and is NOT idempotent on an
  aspect-equal axes, so it is run to its fixed point. The gate must measure
  the geometry that is actually saved.
- `written_size` — the size `savefig` WRITES, read back from the PNG bytes,
  not `get_size_inches()`. With `savefig.bbox = "tight"` those differ, and a
  guard that reports the figsize for a file that was cropped is the exact
  measurement error deck-bar D5a is about.
- `report` — says what the DECK's own box does to this file's type. A figure
  no deck places is reported as unchecked rather than silently passed.
- `save` — settle, measure, report, write.
"""
import io

import matplotlib.pyplot as plt

OUT = "figures/build"

_PLACEMENTS = None


def deck_placements():
    """stem -> (max_w_in, box_h_in), read from the decks by figure_fit."""
    global _PLACEMENTS
    if _PLACEMENTS is None:
        try:
            from tools.figure_fit import _placements
            _PLACEMENTS = _placements()
        except Exception as exc:                            # noqa: BLE001
            print(f"  !! could not read the decks' placement calls ({exc}) "
                  f"-- NO figure's type floor is checked in this run")
            _PLACEMENTS = {}
    return _PLACEMENTS


def settle(fig, passes=6):
    """Run `tight_layout` to its fixed point, not once."""
    last = None
    for _ in range(passes):
        fig.tight_layout()
        now = tuple(round(v, 5) for ax in fig.axes
                    for v in ax.get_position().bounds)
        if now == last:
            return
        last = now


def written_size(fig, **kw):
    """The size savefig ACTUALLY writes, in inches, read back from the bytes."""
    from PIL import Image
    buf = io.BytesIO()
    fig.savefig(buf, format="png", **kw)
    buf.seek(0)
    iw, ih = Image.open(buf).size
    dpi = float(plt.rcParams["savefig.dpi"])
    return iw / dpi, ih / dpi


def report(name, w, h, floor):
    """Say what the deck's own box does to this file's type.

    `theme.image(x, y, bw, bh)` fits the PNG inside (bw, bh) preserving
    aspect, so the projected scale is min(bw, bh * aspect) / w. `floor` is the
    body size, because every piece of text in these figures is at it.
    """
    box = deck_placements().get(name)
    if box is None:
        print(f"  ?? {name}: saved {w:.3f} x {h:.3f} in -- no deck call "
              f"places it, so the type floor is NOT checked here")
        return None
    bw, bh = box
    scale = min(bw, bh * (w / h)) / w
    if floor * scale < floor - 0.5:
        print(f"  !! {name}: saved {w:.3f} x {h:.3f} in into the deck's "
              f"{bw:.2f} x {bh:.2f} in box -- scale {scale:.3f}, so {floor} pt "
              f"lands at {floor * scale:.1f} pt, under the {floor} pt floor. "
              f"Re-author the panel or raise the deck's box; do NOT shrink "
              f"the type (deck-gauntlet 5.3)")
    return scale


def save(fig, name, floor, out=OUT, tight=True):
    """Settle, measure what will be written, report against the deck, write.

    `tight=False` writes the canvas the figure DECLARES, by passing an
    explicit Bbox over the whole figure. It does NOT pass `bbox_inches=None`:
    None is indistinguishable from the argument being absent, so matplotlib
    falls back to `rcParams["savefig.bbox"]`, which this repo sets to
    "tight" -- s25's `_written_size` warns about exactly this and the first
    version of this function did it anyway, producing an 11.19 in file from
    a 10.2 in figsize and no error anywhere.

    Why a module would want that. Under "tight", the saved width is set by
    the content, not the figsize: `settle`'s `tight_layout` shrinks the axes
    to make room for anything outside it, and the crop keeps the overhang
    anyway, so one long caption both squeezes the data and widens the file.
    The deck then scales that width into its own box and every label inside
    goes down with it. Pinning the canvas makes the geometry deterministic
    and turns an overflow into visible clipping instead of a silent resize.
    A module that pins MUST place its own text with `subplots_adjust`.
    """
    if tight:
        settle(fig)          # tight_layout would undo a pinned layout
        kw = {}
    else:
        from matplotlib.transforms import Bbox
        kw = dict(bbox_inches=Bbox([[0, 0], list(fig.get_size_inches())]))
    w, h = written_size(fig, **kw)
    report(name, w, h, floor)
    fig.savefig(f"{out}/{name}.png", **kw)
    plt.close(fig)
    return w, h
