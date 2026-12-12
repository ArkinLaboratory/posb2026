#!/usr/bin/env python3
"""Check the final paper against its marking scheme.

    python tools/check_final.py          # report
    python tools/check_final.py --bless  # accept the current stems as reviewed

Four things have gone wrong on this paper more than once, and three of them a
human reading the two documents side by side did not catch:

  * a part's marks moved and the key's itemization did not follow;
  * a problem's parts were reweighted and the key's problem header did not;
  * a part was added and no key section was written for it;
  * **a stem was rewritten and its key section still answered the old
    question.** That one is the dangerous one, because both documents look
    internally consistent and the marks still add. It happened to 6.3: the
    stem stopped asking what sets the firing level, the key went on paying two
    of four marks for it, and three separate reviewers found it before any
    check did.

The first three are arithmetic and are checked here directly. The fourth is
not mechanical, so this script keeps a fingerprint of every stem in
`private/final/.stem-hashes.json` and reports any stem that has changed since
someone last confirmed the key matches it. Run with --bless after reading the
key section for each stem the report names.
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAM = ROOT / "private" / "final" / "exam.md"
KEY  = ROOT / "private" / "final" / "key.md"
SEEN = ROOT / "private" / "final" / ".stem-hashes.json"


def paper():
    """The exam up to the end marker.

    Everything after "End of examination." is apparatus -- the spare-space
    page -- and is neither a stem nor a premise. Without this cut it lands
    inside 8.2's span and inside problem 8's block, so a change to the spare
    page reports as a change to 8.2's stem and sends the reader hunting for
    an edit that is not there.
    """
    text = EXAM.read_text()
    i = text.find("*End of examination.*")
    return text[:i] if i > 0 else text


def stems():
    """Every part's number, declared marks and stem text, in paper order."""
    text = paper()
    out = {}
    for m in re.finditer(r'\*\*(\d\.\d)\*\*(.*?)(?=\*\*\d\.\d\*\*|^## |\Z)',
                         text, re.S | re.M):
        q, body = m.group(1), m.group(2)
        pts = [int(x) for x in re.findall(r'\((\d+) points?\)', body)]
        if not pts:
            raise SystemExit(f"check_final: {q} declares no marks")
        # the stem minus its answer-space markers, which are the builder's
        clean = re.sub(r'<!--.*?-->', '', body, flags=re.S).strip()
        out[q] = dict(pts=sum(pts), text=clean,
                      hash=hashlib.sha256(clean.encode()).hexdigest()[:16])
    return out


def intros():
    """Each problem's prose that is not inside a part stem.

    These carry the paper's givens: the clearance rates of problem 2, the
    "no further cells escape" line of problem 3, the four constants of
    problem 4, the two routes of problem 6. They are not part stems, so until
    December 2026 nothing fingerprinted them -- and an edit to a premise can
    falsify a key section just as completely as an edit to a stem. Hetvi found
    exactly that on 11 December: problem 3's block said no further cells
    escape while 3.1's colleague spoke of a loss rate per division.

    Built by taking each problem whole and deleting the part stems, which are
    tracked separately, so a block anywhere in the problem is covered -- not
    only the one before its first part.
    """
    text = paper()
    part = re.compile(r'\*\*\d\.\d\*\*.*?<!--\s*(?:SP|DRAW2?)[^>]*?-->', re.S)
    out = {}
    for m in re.finditer(r'^## Problem (\d) —(.*?)(?=^## Problem |\Z)',
                         text, re.S | re.M):
        n, body = m.group(1), part.sub("", m.group(2))
        clean = re.sub(r'<!--.*?-->', '', body, flags=re.S)
        clean = re.sub(r'\s+', ' ', clean).strip()
        out[f"{n}.intro"] = dict(
            pts=None, text=clean,
            hash=hashlib.sha256(clean.encode()).hexdigest()[:16])
    return out


WORDS = {w: n for n, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve "
    "thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
WORDS.update({"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
              "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90})

OUT_OF = re.compile(
    r"(?:out of|capped at|marked out of|score out of|add it to their score out of)"
    r"\s+\**([a-z-]+|\d+)\**", re.I)


def _value(tok):
    """A written total as a number, or None if it is not one."""
    tok = tok.lower().strip("*")
    if tok.isdigit():
        return int(tok)
    if tok in WORDS:
        return WORDS[tok]
    if "-" in tok:                       # eighty-two, ninety-four
        a, _, b = tok.partition("-")
        if a in WORDS and b in WORDS:
            return WORDS[a] + WORDS[b]
    return None


def totals(st):
    """Every total stated in prose, against the totals the parts actually make.

    The marks check below compares each key SECTION HEADING with its part.
    It never read the prose, so when four parts were cut on 12 December the
    key went on telling the reader to mark a 147 script "out of ninety-four"
    and cap it at ninety-four, in eleven places, with every itemized mark
    underneath adding to eighty-two. Nothing complained. That is a wrong
    total on every script, which is worse than any single mis-marked part.
    """
    u = sum(v["pts"] for q, v in st.items() if q[0] != "8")
    g = sum(v["pts"] for v in st.values())
    ok = {u, g} | {v["pts"] for v in st.values()}
    for p in set(q[0] for q in st):
        ok.add(sum(v["pts"] for q, v in st.items() if q[0] == p))
    bad = []
    for f in (EXAM, KEY):
        for line_no, line in enumerate(f.read_text().split("\n"), 1):
            for m in OUT_OF.finditer(line):
                v = _value(m.group(1))
                if v is not None and v not in ok:
                    bad.append(f"{f.name}:{line_no}: "
                               f"\"{m.group(0)}\" — no part, problem or paper "
                               f"is worth {v} (147 is {u}, 247 is {g})")
    return bad


def key_sections():
    text = KEY.read_text()
    out = {}
    for m in re.finditer(r'^## (\d\.\d) — (.*?) \((\d+)\)\s*(.*?)(?=^## |^# |\Z)',
                         text, re.S | re.M):
        q, head, val, body = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        items = [float(x) for x in re.findall(r'^- ([\d.]+)\s', body, re.M)]
        # a part may carry a second, alternative itemization for a different
        # but equally correct route, written with a different bullet so it is
        # not added to the first. It still has to total the same: 3.3 shipped
        # with its exponential route summing to 4 against the other's 5, and
        # the check did not see it because it only knew one bullet.
        alt = [float(x) for x in re.findall(r'^\s+[·*] ([\d.]+)\s', body, re.M)]
        band  = re.search(r'Banded,\s*([\d.]+)', body)
        subs  = [float(x) for x in
                 re.findall(r'\*\*\((?:a|b)\) ([\d.]+) marks?\.?\*\*', body)]
        total = (sum(subs) if subs else
                 sum(items) if items else
                 float(band.group(1)) if band else None)
        out[q] = dict(head=head, val=val, total=total,
                      alt=sum(alt) if alt else None)
    return out


def problem_headers():
    return {m.group(1): int(m.group(2)) for m in
            re.finditer(r'^# Problem (\d) — .*?\((\d+)\)', KEY.read_text(), re.M)}


def main():
    st, ks, ph = stems(), key_sections(), problem_headers()
    intro = intros()
    seen = json.loads(SEEN.read_text()) if SEEN.exists() else {}
    bad = []

    for q, s in st.items():
        if q not in ks:
            bad.append(f"{q}: no key section"); continue
        k = ks[q]
        if k["val"] != s["pts"]:
            bad.append(f"{q}: paper says {s['pts']}, key heading says {k['val']}")
        if k["total"] is None:
            bad.append(f"{q}: key section has no itemization and no band")
        elif abs(k["total"] - s["pts"]) > 1e-6:
            bad.append(f"{q}: paper says {s['pts']}, key's marks sum to {k['total']}")
        if k["alt"] is not None and abs(k["alt"] - s["pts"]) > 1e-6:
            bad.append(f"{q}: the alternative route in the key sums to "
                       f"{k['alt']}, not {s['pts']}")
    for q in ks:
        if q not in st:
            bad.append(f"{q}: key section for a part the paper does not have")

    for p, declared in ph.items():
        want = sum(v["pts"] for q, v in st.items() if q[0] == p)
        if declared != want:
            bad.append(f"problem {p}: parts sum to {want}, key header says {declared}")

    u = sum(v["pts"] for q, v in st.items() if q[0] != "8")
    g = sum(v["pts"] for v in st.values())
    print(f"{len(st)} parts | 147: {u} | 247: {g}")

    tracked = dict(st, **intro)
    stale = [q for q, s in tracked.items() if seen.get(q) != s["hash"]]
    if "--bless" in sys.argv and KEY.stat().st_mtime < EXAM.stat().st_mtime:
        raise SystemExit(
            "check_final: key.md is older than exam.md — blessing now would "
            "record stems the key has not been read against, which is the one "
            "thing the hashes exist to prevent. Update the key first.")
    if "--bless" in sys.argv:
        SEEN.write_text(json.dumps({q: s["hash"] for q, s in tracked.items()},
                                   indent=1, sort_keys=True) + "\n")
        print(f"blessed {len(st)} stems and {len(intro)} problem premises")
        stale = []

    for b in totals(st):
        print("  TOTAL   ", b)
        bad.append(b)

    for b in bad:
        print("  MARKS   ", b)
    for q in sorted(stale):
        what = ("PREMISE" if q.endswith(".intro") else "STEM   ")
        where = ("every part of that problem"
                 if q.endswith(".intro") else "the key section")
        print(f"  {what} {q}: changed since the key was last confirmed "
              f"against it — read {where}, then --bless")

    if bad or stale:
        raise SystemExit(f"\ncheck_final: {len(bad)} mark problems, "
                         f"{len(stale)} unconfirmed stems")
    print("  all clear")


if __name__ == "__main__":
    main()
