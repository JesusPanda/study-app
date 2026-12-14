#!/usr/bin/env python3
"""Stage 1 Audit for IB Economics SL & HL past papers (2020-2026)."""
import hashlib
import json
import os
import re
from collections import defaultdict
import pymupdf

BANK_ROOT = r"C:\Users\matte\Downloads\IB Bank"
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "raw_batches", "economics")
os.makedirs(OUT_DIR, exist_ok=True)

FNAME_RE = re.compile(
    r"^IB Economics (?P<level>SL|HL) Paper (?P<paper>[123])"
    r"(?: (?P<tz>TZ[0-9A-Z]))?"
    r" (?P<session>May|November) (?P<year>20\d{2})"
    r"(?P<ms> markscheme)?\.pdf$",
    re.IGNORECASE,
)


def detect_language(text: str) -> str:
    sample = text[:2000].lower()
    if any(w in sample for w in ("economía", "nivel superior", "nivel medio", "instrucciones para los alumnos", "prueba 1", "prueba 2", "prueba 3")):
        return "es"
    if any(w in sample for w in ("économie", "niveau supérieur", "niveau moyen", "instructions destinées aux candidats", "épreuve 1", "épreuve 2", "épreuve 3")):
        return "fr"
    if any(w in sample for w in ("wirtschaft", "höheres niveau", "standardniveau")):
        return "de"
    return "en"


def inspect_pdf(path: str) -> dict:
    with open(path, "rb") as f:
        md5 = hashlib.md5(f.read()).hexdigest()
    doc = pymupdf.open(path)
    pages = len(doc)
    first_pages_text = []
    for i in range(min(3, pages)):
        first_pages_text.append(doc[i].get_text("text"))
    joined = "\n".join(first_pages_text)
    lang = detect_language(joined)
    # Grab IB exam code like M22/3/ECONO/HP1/ENG/TZ1/XX
    code_match = re.search(r"[MN]\d{2}/3/ECONO/[HS]P[123]/[A-Z]{3}/TZ\d/[A-Z0-9]+", joined)
    exam_code = code_match.group(0) if code_match else None
    # Count image / vector heavy pages
    img_pages = []
    for i in range(pages):
        pg = doc[i]
        if pg.get_images() or len(pg.get_drawings()) > 40:
            img_pages.append(i)
    # Compute body hash (pages 1..end normalized) to detect SL/HL identical questions even with different cover pages
    body_text = "\n".join(doc[i].get_text("text") for i in range(1, pages)) if pages > 1 else joined
    norm_body = re.sub(r"\s+", " ", re.sub(r"[MN]\d{2}/3/ECONO/\S+", "", body_text)).strip().lower()
    body_md5 = hashlib.md5(norm_body.encode("utf-8")).hexdigest()
    doc.close()
    return {
        "md5": md5,
        "bodyMd5": body_md5,
        "pages": pages,
        "lang": lang,
        "examCode": exam_code,
        "visualPages0": img_pages,
        "preview": re.sub(r"\s+", " ", first_pages_text[0][:240]).strip() if first_pages_text else "",
    }


def main():
    records = []
    unmatched = []
    for level_dir in ("Economics SL", "Economics HL"):
        folder = os.path.join(BANK_ROOT, level_dir)
        for fname in sorted(os.listdir(folder)):
            if not fname.lower().endswith(".pdf"):
                continue
            m = FNAME_RE.match(fname)
            full_path = os.path.join(folder, fname)
            if not m:
                unmatched.append(full_path)
                continue
            meta = inspect_pdf(full_path)
            records.append({
                "file": fname,
                "path": full_path,
                "level": m.group("level").upper(),
                "paper": f"P{m.group('paper')}",
                "tz": (m.group("tz") or "TZ0").upper(),
                "session": m.group("session").capitalize(),
                "year": int(m.group("year")),
                "isMs": bool(m.group("ms")),
                **meta,
            })

    # Pair QP and MS by (level, year, session, paper, tz)
    groups = defaultdict(lambda: {"qp": None, "ms": None})
    for r in records:
        key = (r["level"], r["year"], r["session"], r["paper"], r["tz"])
        slot = "ms" if r["isMs"] else "qp"
        groups[key][slot] = r

    # Check MD5 duplicates across all PDFs (especially SL vs HL P1/P2)
    by_md5 = defaultdict(list)
    for r in records:
        by_md5[r["md5"]].append(f"{r['level']} {r['year']} {r['session']} {r['paper']} {r['tz']} {'MS' if r['isMs'] else 'QP'}")

    paired = []
    missing_ms = []
    orphan_ms = []
    non_en = [r for r in records if r["lang"] != "en"]

    for key in sorted(groups.keys()):
        level, year, session, paper, tz = key
        g = groups[key]
        entry = {
            "level": level,
            "year": year,
            "session": session,
            "paper": paper,
            "tz": tz,
            "qp": g["qp"],
            "ms": g["ms"],
            "hasMs": g["ms"] is not None,
        }
        paired.append(entry)
        if g["qp"] and not g["ms"]:
            missing_ms.append(key)
        if g["ms"] and not g["qp"]:
            orphan_ms.append(key)

    inventory = {
        "totalPdfs": len(records),
        "unmatchedFiles": unmatched,
        "nonEnglishFiles": [r["file"] for r in non_en],
        "duplicateMd5Groups": {k: v for k, v in by_md5.items() if len(v) > 1},
        "missingMs": [list(k) for k in missing_ms],
        "orphanMs": [list(k) for k in orphan_ms],
        "pairs": paired,
    }
    inv_path = os.path.join(OUT_DIR, "_inventory.json")
    with open(inv_path, "w", encoding="utf-8") as f:
        json.dump(inventory, f, ensure_ascii=False, indent=2)

    print(f"Total PDFs scanned: {len(records)} | Unmatched filenames: {len(unmatched)}")
    if unmatched:
        print("  Unmatched:", unmatched)
    print(f"Non-English PDFs: {len(non_en)}")
    for r in non_en:
        print(f"  [{r['lang']}] {r['file']}")
    # Check body-text duplicates across all QPs (catches SL==HL P1/P2 and TZA==TZ1/TZ2/TZ3!)
    by_body = defaultdict(list)
    for r in records:
        if not r["isMs"]:
            by_body[r["bodyMd5"]].append(r)

    print(f"Total QP papers: {sum(1 for r in records if not r['isMs'])}")
    print(f"Unique QP body-text groups: {len(by_body)}")
    dup_groups = [v for v in by_body.values() if len(v) > 1]
    print(f"Body-text duplicate QP groups ({len(dup_groups)}):")
    for grp in sorted(dup_groups, key=lambda g: (g[0]["year"], g[0]["session"], g[0]["paper"], g[0]["tz"])):
        labels = [f"{r['level']} {r['year']} {r['session']} {r['paper']} {r['tz']} (ms={groups[(r['level'],r['year'],r['session'],r['paper'],r['tz'])]['ms'] is not None})" for r in grp]
        print("  =", " == ".join(labels))

    # Also check QPs that have NO body duplicate (unique to SL or HL)
    unique_only = [v[0] for v in by_body.values() if len(v) == 1]
    print(f"\nNon-duplicated QPs ({len(unique_only)}):")
    for r in sorted(unique_only, key=lambda x: (x["paper"], x["year"], x["session"], x["tz"], x["level"])):
        has_ms = groups[(r["level"], r["year"], r["session"], r["paper"], r["tz"])]["ms"] is not None
        print(f"  {r['level']} {r['year']} {r['session']} {r['paper']} {r['tz']} | pages={r['pages']} | hasMs={has_ms} | code={r['examCode']}")
    print(f"Total paper pairs: {len(paired)} | Missing MS: {len(missing_ms)} | Orphan MS: {len(orphan_ms)}")
    for k in missing_ms:
        print(f"  MISSING MS: {k}")
    for k in orphan_ms:
        print(f"  ORPHAN MS: {k}")

    # Breakdown by level x paper x syllabus era
    counts = defaultdict(int)
    for e in paired:
        if not e["qp"]:
            continue
        era = "pre-2022" if e["year"] <= 2021 else "2022+"
        counts[(e["level"], e["paper"], era)] += 1
    print("\nBreakdown (QP count by Level x Paper x Era):")
    for k in sorted(counts.keys()):
        print(f"  {k[0]} {k[1]} ({k[2]}): {counts[k]} papers")


if __name__ == "__main__":
    main()
