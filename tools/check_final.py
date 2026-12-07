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


def stems():
    """Every part's number, declared marks and stem text, in paper order."""
    text = EXAM.read_text()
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

    stale = [q for q, s in st.items() if seen.get(q) != s["hash"]]
    if "--bless" in sys.argv:
        SEEN.write_text(json.dumps({q: s["hash"] for q, s in st.items()},
                                   indent=1, sort_keys=True) + "\n")
        print(f"blessed {len(st)} stems")
        stale = []

    for b in bad:
        print("  MARKS   ", b)
    for q in sorted(stale):
        print(f"  STEM    {q}: changed since the key was last confirmed "
              f"against it — read the key section, then --bless")

    if bad or stale:
        raise SystemExit(f"\ncheck_final: {len(bad)} mark problems, "
                         f"{len(stale)} unconfirmed stems")
    print("  all clear")


if __name__ == "__main__":
    main()
