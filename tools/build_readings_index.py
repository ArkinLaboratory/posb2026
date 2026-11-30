#!/usr/bin/env python3
"""Regenerate private/readings-index.md from the FIRST PAGE TEXT of every PDF.

Filenames in private/readings/ are not reliable: some papers are filed under
DOI-style names and some have two copies. A gauntlet brief that builds its
source list from a filename filter will declare a paper missing when it is
present -- which happened twice on 29 November 2026. This index is the
answer, and it is derived, so it cannot drift as long as it is re-run.

    python tools/build_readings_index.py
"""
import hashlib, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC  = ROOT / "private" / "readings"
OUT  = ROOT / "private" / "readings-index.md"

def first_page(pdf):
    try:
        t = subprocess.run(["pdftotext", "-f", "1", "-l", "1", "-layout", str(pdf), "-"],
                           capture_output=True, text=True, timeout=60).stdout
    except Exception as e:
        return f"[could not read: {e}]"
    t = re.sub(r"Downloaded from .*", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:160] or "[no extractable text -- scanned?]"

def main():
    pdfs = sorted(SRC.glob("*.pdf"))
    if not pdfs:
        sys.exit(f"no PDFs under {SRC}")
    digests = {}
    rows = []
    for p in pdfs:
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        digests.setdefault(h, []).append(p.name)
        rows.append((p.name, h, first_page(p)))

    dupes = {h: n for h, n in digests.items() if len(n) > 1}
    lines = [
        "# Readings index — what is actually in private/readings/",
        "",
        "**Derived file — do not hand-edit.** Regenerate with",
        "`python tools/build_readings_index.py`.",
        "",
        "Generated from the FIRST PAGE TEXT of every PDF, not from its filename.",
        "",
        "**Why this file exists.** Some papers are filed under DOI-style names",
        "rather than the `Session NN - author-year` convention the rest use, and",
        "some have two copies. On 29 November 2026 a gauntlet brief declared",
        "Gibson 2010 absent from the repo on the strength of `ls | grep gibson`;",
        "earlier the same day Wittmann was declared absent without the directory",
        "being checked at all. **Never conclude a paper is missing from a",
        "filename search.** Check this index, or regenerate it.",
        "",
        f"{len(pdfs)} PDFs.",
        "",
    ]
    if dupes:
        lines += ["## Byte-identical duplicates", ""]
        for h, names in sorted(dupes.items()):
            lines.append("- " + " == ".join(f"`{n}`" for n in sorted(names)))
        lines.append("")
    lines += ["## Every file, by what its first page says", "",
              "| file | first page |", "|---|---|"]
    for name, _h, txt in rows:
        lines.append(f"| `{name}` | {txt.replace('|', '/')} |")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(pdfs)} PDFs, {len(dupes)} duplicate pair(s)")

if __name__ == "__main__":
    main()
