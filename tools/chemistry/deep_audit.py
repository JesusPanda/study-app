#!/usr/bin/env python3
"""Deep deterministic quality audit across all compiled Chemistry batches."""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "chemistry")
OUT_DIR = os.path.join(ROOT, "compiled_batches", "chemistry")


def raw_bracket_marks(qtext):
    # Extract [n] marks (excluding [Maximum mark: N], [Ar], [Ne], [H+], [OH-], etc.)
    cleaned = re.sub(r"\[Maximum marks?:\s*\d+\]", "", qtext, flags=re.I)
    nums = [int(m.group(1)) for m in re.finditer(r"(?m)(?:^|\s)\[(\d{1,2})\](?:\s|$)", cleaned)]
    return sum(nums), nums


def main():
    total = 0
    mcq_mismatch = []
    mark_mismatch = []
    short_stmt = []
    short_step = []
    ce_hits = []
    ms_missing_notes = []

    for rf in sorted(glob.glob(os.path.join(RAW_DIR, "[a-z]*.json"))):
        bname = os.path.basename(rf)
        cf = os.path.join(OUT_DIR, bname)
        if not os.path.exists(cf):
            print("MISSING BATCH:", bname)
            continue
        rmap = {x["id"]: x for x in json.load(open(rf, encoding="utf-8"))}
        for p in json.load(open(cf, encoding="utf-8")):
            total += 1
            pid = p["id"]
            r = rmap[pid]
            if len(p.get("statementLatex", "").strip()) < 25:
                short_stmt.append((pid, p.get("statementLatex", "")[:60]))
            for st in p.get("steps") or []:
                if len(st.get("contentLatex", "").strip()) < 12:
                    short_step.append((pid, st.get("part"), st.get("contentLatex", "")))
            dump = json.dumps(p, ensure_ascii=False)
            if r"\ce{" in dump:
                ce_hits.append(pid)
            if re.search(r"markscheme\s+(?:missing|not\s+available|unavailable)", dump, re.I):
                ms_missing_notes.append(pid)
            if p["questionType"] == "mcq":
                key = p["correctOption"]
                fa = p.get("finalAnswerLatex", "")
                if not re.search(rf"\*\*{re.escape(key)}\*\*|\b{re.escape(key)}\b", fa):
                    mcq_mismatch.append((pid, key, fa[:60]))
            else:
                rsum, rnums = raw_bracket_marks(r["questionText"])
                if rsum > 0 and abs(rsum - p["marks"]) >= 2:
                    mark_mismatch.append((pid, p["marks"], rsum, rnums))

    print(f"Audited {total} compiled Chemistry problems:")
    print(f"  MCQ finalAnswer key mismatches: {len(mcq_mismatch)}")
    for x in mcq_mismatch[:15]:
        print("   ", x)
    print(f"  Structured mark diffs (>=2 vs raw [n]): {len(mark_mismatch)}")
    for x in mark_mismatch[:25]:
        print("   ", x)
    print(f"  Short statements (<25 chars): {len(short_stmt)}")
    for x in short_stmt[:10]:
        print("   ", x)
    print(f"  Short steps (<12 chars): {len(short_step)}")
    for x in short_step[:10]:
        print("   ", x)
    print(f"  mhchem \\ce hits: {len(ce_hits)}")
    print(f"  'markscheme missing' notes: {len(ms_missing_notes)}")


if __name__ == "__main__":
    main()
