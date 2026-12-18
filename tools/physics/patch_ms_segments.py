#!/usr/bin/env python3
"""Re-map markscheme pages onto structured questions in the existing raw batches
(fix for continuation pages with no left-column question number), in place.

Writes each changed raw batch atomically and prints the ids whose markscheme
pages changed, flagging those that already have a compiled version.
Usage: python tools/physics/patch_ms_segments.py [--dry-run]
"""
import json
import os
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage2_extract import RAW_DIR, REF_DIR, ROOT, clean_lines, ms_segments, save_png, span_lines  # noqa: E402

COMPILED = os.path.join(ROOT, "compiled_batches", "physics")


def main():
    dry = "--dry-run" in sys.argv
    inv = json.load(open(os.path.join(RAW_DIR, "_inventory.json"), encoding="utf-8"))
    ms_path = {p["ms"]["file"]: p["ms"]["path"] for p in inv["pairs"] if p.get("ms")}
    cache = {}
    changed = []
    for f in sorted(os.listdir(RAW_DIR)):
        if not f.endswith(".json") or f.startswith("_"):
            continue
        fp = os.path.join(RAW_DIR, f)
        arr = json.load(open(fp, encoding="utf-8"))
        dirty = False
        for it in arr:
            if "markschemeRefImages" not in it:
                continue
            mf = it["msFile"]
            if mf not in cache:
                d = pymupdf.open(ms_path[mf])
                cache[mf] = (d, ms_segments(d))
            ms_doc, segs = cache[mf]
            slug = it["id"].rsplit("-Q", 1)[0]
            refs, txt = [], []
            for pg, r in segs.get(it["qnum"], []):
                txt.append(clean_lines(span_lines(ms_doc[pg], r)))
                fn = f"{slug}_MS_p{pg + 1}.png"
                ref = f"raw_batches/physics/_ref/{fn}"
                if not dry and not os.path.exists(os.path.join(REF_DIR, fn)):
                    save_png(ms_doc[pg], ms_doc[pg].rect, os.path.join(REF_DIR, fn), 90)
                if ref not in refs:
                    refs.append(ref)
            new_txt = "\n---\n".join(txt)
            if refs != it["markschemeRefImages"] or new_txt != it["markschemeText"]:
                added = [x.rsplit("_", 1)[1][:-4] for x in refs if x not in it["markschemeRefImages"]]
                removed = [x.rsplit("_", 1)[1][:-4] for x in it["markschemeRefImages"] if x not in refs]
                comp = os.path.join(COMPILED, f)
                compiled = os.path.exists(comp)
                changed.append((f[:-5], it["id"], added, removed, len(new_txt) - len(it["markschemeText"]), compiled))
                it["markschemeRefImages"], it["markschemeText"] = refs, new_txt
                dirty = True
        if dirty and not dry:
            tmp = fp + ".tmp"
            json.dump(arr, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            os.replace(tmp, fp)
    for b, i, a, r, dt, c in changed:
        print(f"{'COMPILED' if c else 'pending '} {b:30s} {i:45s} +pages{a} -pages{r} text{dt:+d}")
    print(f"{len(changed)} questions changed; {sum(1 for x in changed if x[5])} already compiled")
    out = os.path.join(RAW_DIR, "_ms_patch_report.json")
    if not dry:
        json.dump([{"batch": b, "id": i, "addedPages": a, "removedPages": r, "compiled": c}
                   for b, i, a, r, dt, c in changed], open(out, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
