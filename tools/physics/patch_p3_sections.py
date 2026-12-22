#!/usr/bin/env python3
"""Fix Paper 3 Section A items that were tagged with an option because the contents
table on page 2 was read as an 'Option X —' heading.

Raw batches: recompute `option` / `section` from headings after Q1 (atomic rewrite).
Compiled batches: an item whose raw is now Section A but which still carries an
option subtopic is moved to subtopic 1.2 (topic 1), section "A", questionType "data",
archetype "Experimental Data Analysis & Graphing"; its other subtopics stay secondary.
"""
import json
import os
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage2_extract import RAW_DIR, ROOT, find_question_starts, option_headings  # noqa: E402

COMPILED = os.path.join(ROOT, "compiled_batches", "physics")


def dump(arr, fp):
    tmp = fp + ".tmp"
    json.dump(arr, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, fp)


def main():
    inv = json.load(open(os.path.join(RAW_DIR, "_inventory.json"), encoding="utf-8"))
    qp_path = {p["qp"]["file"]: p["qp"]["path"] for p in inv["pairs"] if p.get("qp")}
    cache = {}
    raw_fixed, comp_fixed = 0, 0
    for f in sorted(os.listdir(RAW_DIR)):
        if not (f.startswith("p3_") and f.endswith(".json")):
            continue
        fp = os.path.join(RAW_DIR, f)
        arr = json.load(open(fp, encoding="utf-8"))
        section_a = set()
        dirty = False
        for it in arr:
            pf = it["pdfFile"]
            if pf not in cache:
                d = pymupdf.open(qp_path[pf])
                starts = find_question_starts(d)
                heads = [h for h in option_headings(d) if starts and (h[0], h[1]) > (starts[0][1], starts[0][2])]
                cache[pf] = ({q: (pi, y) for q, pi, y in starts}, heads)
            starts, heads = cache[pf]
            spi, sy = starts[it["qnum"]]
            before = [h for h in heads if (h[0], h[1]) <= (spi, sy + 2)]
            opt, sec = (before[-1][2], "B") if before else (None, "A")
            if (it.get("option"), it["section"]) != (opt, sec):
                it["option"], it["section"] = opt, sec
                dirty = True
                raw_fixed += 1
            if sec == "A":
                section_a.add(it["id"])
        if dirty:
            dump(arr, fp)
        cp = os.path.join(COMPILED, f)
        if not os.path.exists(cp):
            continue
        comp = json.load(open(cp, encoding="utf-8"))
        cdirty = False
        for p in comp:
            if p["id"] in section_a and str(p.get("subtopic", "")).startswith("Opt"):
                sec2 = [s for s in (p.get("secondarySubtopics") or []) if s != "1.2" and not s.startswith("Opt")]
                p.update(topic=1, subtopic="1.2", section="A", questionType="data",
                         archetype="Experimental Data Analysis & Graphing", secondarySubtopics=sec2)
                cdirty = True
                comp_fixed += 1
                print("compiled fixed:", p["id"], "secondary", sec2)
        if cdirty:
            dump(comp, cp)
    print(f"raw items re-tagged: {raw_fixed} | compiled items fixed: {comp_fixed}")


if __name__ == "__main__":
    main()
