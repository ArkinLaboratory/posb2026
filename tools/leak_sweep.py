#!/usr/bin/env python3
"""Does any printed text on the exam give away any key answer?

For each key part section, search its distinctive signatures against the WHOLE
printed paper minus that part's own stem.  Stronger than a pairwise sweep:
covers premise blocks, later-stem-reveals-earlier-answer, and both directions.
Reports candidates for a human to read.  Nothing here is a verdict.
"""
import re, sys, pathlib, collections

HERE = pathlib.Path(__file__).resolve().parent.parent / "private" / "final"
exam = (HERE / "exam.md").read_text()
key  = (HERE / "key.md").read_text()
exam = exam.split("*End of examination.*")[0]

# ---- split the printed paper into blocks owned by a part ("" = premise/front)
blocks, owner = [], ""
for line in exam.splitlines():
    m = re.match(r'\*\*(\d\.\d)\b', line)
    if m: owner = m.group(1)
    elif re.match(r'^## Problem', line): owner = ""
    blocks.append((owner, line))

def printed_excluding(part):
    return "\n".join(l for o, l in blocks if o != part)

# ---- split the key into part sections
ksec = {}
cur = None
for line in key.splitlines():
    m = re.match(r'^## (\d\.\d) ', line)
    if m: cur = m.group(1); ksec[cur] = []
    elif re.match(r'^#', line) and not line.startswith('## '): cur = None
    if cur: ksec[cur].append(line)
ksec = {k: "\n".join(v) for k, v in ksec.items()}

STOP = set("the a an and or of to in is are be that this it for on with as at by "
           "if then than not no so from what which who when where how why does do "
           "did has have had can could would should will shall may might must "
           "one two both each any all some more most less least same other another "
           "its their they them there here into out up down over under about".split())
MARKS = {"0.5","1","1.5","2","2.5","3","3.5","4","4.5","5","5.5","6"}

def norm(s): return re.sub(r'\s+', ' ', s).strip().lower()

def maths(t):
    out = set()
    for m in re.finditer(r'[A-Za-z0-9\*\_\^\(\)\+\-/=µ\.]{6,}', t):
        s = m.group(0)
        if re.search(r'[\^/=\+]', s) and re.search(r'[A-Za-z]', s):
            out.add(norm(s.strip('*_.')))
    return {s for s in out if len(s) >= 6}

def nums(t):
    out = set()
    for m in re.finditer(r'(?<![\w.])(\d[\d,]*\.?\d*)\s*(µM|uM|mM|nM|%|minutes?|min\b|hours?|hr\b|sites?|fold|per hour|degrees?)?', t):
        v, u = m.group(1).replace(",", ""), (m.group(2) or "")
        if v in MARKS and not u: continue
        if len(v) < 2 and not u: continue
        if re.fullmatch(r'[1-8]\.[0-9]', v): continue          # part reference
        if v.endswith('.') or v.startswith('0'): continue       # sentence fragment
        if not u and float(v) < 10: continue                    # bare small int
        out.add(norm(v + " " + u))
    return out

def grams(t, n=5):
    t = re.sub(r'[^a-z\s]', ' ', t.lower())
    w = [x for x in t.split() if len(x) > 2]
    g = set()
    for i in range(len(w) - n + 1):
        s = w[i:i+n]
        if sum(x in STOP for x in s) >= 3: continue
        g.add(" ".join(s))
    return g

hits = collections.defaultdict(list)
for part, ktext in sorted(ksec.items()):
    pr = printed_excluding(part)
    prn, prg = norm(pr), grams(pr)
    for sig in maths(ktext):
        if sig in prn: hits[part].append(("MATH", sig))
    for sig in nums(ktext):
        if sig and sig in prn: hits[part].append(("NUM ", sig))
    for sig in grams(ktext) & prg:
        hits[part].append(("GRAM", sig))

print(f"{len(ksec)} key sections swept against the printed paper\n")
n = 0
for part in sorted(hits, key=lambda p: (int(p[0]), p)):
    print(f"--- {part}  ({len(hits[part])} candidates)")
    for kind, sig in sorted(set(hits[part])):
        print(f"    {kind}  {sig}")
        n += 1
print(f"\n{n} candidates across {len(hits)} parts — every one needs a human read.")
