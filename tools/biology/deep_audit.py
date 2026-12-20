#!/usr/bin/env python3
"""Deep deterministic quality audit across all compiled Biology batches."""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "biology")
OUT_DIR = os.path.join(ROOT, "compiled_batches", "biology")


def raw_bracket_marks(qtext):
    cleaned = re.sub(r"\[Maximum marks?:\s*\d+\]", "", qtext, flags=re.I)
    nums = [int(m.group(1)) for m in re.finditer(r"(?m)(?:^|\s)\[(\d{1,2})\](?:\s|$)", cleaned)]
    return sum(nums), nums


def main():
    total = 0
    mcq_mismatch, mark_mismatch, short_stmt, short_step, ms_missing = [], [], [], [], []
    for rf in sorted(glob.glob(os.path.join(RAW_DIR, "[a-z]*.json"))):
        bname = os.path.basename(rf)
        cf = os.path.join(OUT_DIR, bname)
        if not os.path.exists(cf):
            continue
        rmap = {x["id"]: x for x in json.load(open(rf, encoding="utf-8"))}
        for p in json.load(open(cf, encoding="utf-8")):
            total += 1
            pid, r = p["id"], rmap[p["id"]]
            if len(p.get("statementLatex", "").strip()) < 20:
                short_stmt.append((pid, p.get("statementLatex", "")[:60]))
            for st in p.get("steps") or []:
                if len(st.get("contentLatex", "").strip()) < 12:
                    short_step.append((pid, st.get("part"), st.get("contentLatex", "")))
            if re.search(r"markscheme\s+(?:missing|not\s+available|unavailable)", json.dumps(p), re.I):
                ms_missing.append(pid)
            if p["questionType"] == "mcq":
                key, fa = p["correctOption"], p.get("finalAnswerLatex", "")
                if not re.search(rf"\*\*{re.escape(key)}\*\*|\b{re.escape(key)}\b", fa):
                    mcq_mismatch.append((pid, key, fa[:60]))
            else:
                rsum, rnums = raw_bracket_marks(r["questionText"])
                if rsum > 0 and abs(rsum - p["marks"]) >= 2:
                    mark_mismatch.append((pid, p["marks"], rsum, rnums))

    print(f"Audited {total} compiled Biology problems:")
    print(f"  MCQ finalAnswer key mismatches: {len(mcq_mismatch)}")
    for x in mcq_mismatch[:15]:
        print("   ", x)
    print(f"  Structured mark diffs (>=2 vs raw [n]): {len(mark_mismatch)}")
    for x in mark_mismatch[:25]:
        print("   ", x)
    print(f"  Short statements (<20 chars): {len(short_stmt)}")
    print(f"  Short steps (<12 chars): {len(short_step)}")
    print(f"  'markscheme missing' notes: {len(ms_missing)}")


if __name__ == "__main__":
    main()
