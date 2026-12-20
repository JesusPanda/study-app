#!/usr/bin/env python3
"""Stage 1 audit for IB Chemistry SL & HL past papers (2020-2026, both syllabi)."""
import hashlib
import json
import os
import re
from collections import defaultdict
import pymupdf

BANK_ROOT = r"C:\Users\matte\Downloads\IB Bank"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "raw_batches", "chemistry")
os.makedirs(OUT_DIR, exist_ok=True)

FNAME_RE = re.compile(
    r"^IB Chemistry (?P<level>SL|HL) Paper (?P<paper>1A|1B|[123])"
    r"(?: (?P<tz>TZ[0-9A-Z]))?"
    r" (?P<session>May|November) (?P<year>20\d{2})"
    r"(?P<ms> markscheme)?\.pdf$",
    re.I,
)

LANG_HINTS = {
    "es": ("química", "nivel superior", "nivel medio", "instrucciones para los alumnos", "prueba 1", "prueba 2"),
    "fr": ("chimie", "niveau supérieur", "niveau moyen", "instructions destinées aux candidats", "épreuve"),
    "de": ("höheres niveau", "standardniveau", "hinweise für die kandidaten"),
}


def detect_language(text):
    s = text[:3000].lower()
    for lang, words in LANG_HINTS.items():
        if any(w in s for w in words):
            return lang
    return "en"


def inspect(path):
    with open(path, "rb") as f:
        raw = f.read()
    doc = pymupdf.open(path)
    n = len(doc)
    texts = [doc[i].get_text("text") for i in range(n)]
    chars = sum(len(t.strip()) for t in texts)
    head = "\n".join(texts[:3])
    code = re.search(r"[MN]\d{2}/4/CHEMI/[HS]P[123][AB]?/[A-Z]{3}/TZ\d/[A-Z0-9]+", head)
    code2 = re.search(r"\d{4}\s*[–-]\s*\d{4}", head)
    body = "\n".join(texts[1:]) if n > 1 else head
    norm = re.sub(
        r"\s+",
        " ",
        re.sub(r"[MN]\d{2}/4/CHEMI/\S+|\d{4}\s*[–-]\s*\d{4}|\d{2}EP\d{2}", "", body),
    ).strip().lower()
    doc.close()
    return {
        "md5": hashlib.md5(raw).hexdigest(),
        "bodyMd5": hashlib.md5(norm.encode()).hexdigest(),
        "pages": n,
        "textChars": chars,
        "scanned": chars < 200 * max(1, n) * 0.2,
        "lang": detect_language(head),
        "examCode": code.group(0) if code else None,
        "paperCode": code2.group(0) if code2 else None,
        "preview": re.sub(r"\s+", " ", texts[0][:200]).strip() if texts else "",
    }


def main():
    recs, unmatched = [], []
    for d in ("Chemistry SL", "Chemistry HL"):
        folder = os.path.join(BANK_ROOT, d)
        for fn in sorted(os.listdir(folder)):
            if not fn.lower().endswith(".pdf"):
                continue
            m = FNAME_RE.match(fn)
            if not m:
                unmatched.append(fn)
                continue
            r = {
                "file": fn,
                "path": os.path.join(folder, fn),
                "level": m["level"].upper(),
                "paper": "P" + m["paper"].upper(),
                "tz": (m["tz"] or "TZ0").upper(),
                "session": m["session"].capitalize(),
                "year": int(m["year"]),
                "isMs": bool(m["ms"]),
            }
            r.update(inspect(r["path"]))
            r["syllabus"] = "2025" if r["year"] >= 2025 else "2016"
            recs.append(r)

    groups = defaultdict(lambda: {"qp": None, "ms": None})
    for r in recs:
        slot = "ms" if r["isMs"] else "qp"
        key = (r["level"], r["year"], r["session"], r["paper"], r["tz"])
        cur = groups[key][slot]
        # Prefer clean English non-scanned PDFs over scanned or non-English duplicates
        if cur is None:
            groups[key][slot] = r
        else:
            cur_score = (cur["lang"] == "en", not cur["scanned"], cur["textChars"])
            new_score = (r["lang"] == "en", not r["scanned"], r["textChars"])
            if new_score > cur_score:
                groups[key][slot] = r
    pairs = [
        {"level": k[0], "year": k[1], "session": k[2], "paper": k[3], "tz": k[4], **v}
        for k, v in sorted(groups.items())
    ]
    inv = {"total": len(recs), "unmatched": unmatched, "pairs": pairs}
    with open(os.path.join(OUT_DIR, "_inventory.json"), "w", encoding="utf-8") as f:
        json.dump(inv, f, ensure_ascii=False, indent=1)

    print(f"PDFs={len(recs)} unmatched={unmatched}")
    paired_en = 0
    for p in pairs:
        qp, ms = p["qp"], p["ms"]
        flag = []
        if not qp:
            flag.append("ORPHAN-MS")
        if qp and not ms:
            flag.append("NO-MS")
        if qp and qp["lang"] != "en":
            flag.append("LANG=" + qp["lang"])
        if qp and qp["scanned"]:
            flag.append("SCANNED")
        if ms and ms["scanned"]:
            flag.append("MS-SCANNED")
        if qp and ms and qp["lang"] == "en" and not qp["scanned"]:
            paired_en += 1
        print(
            f"{p['level']} {p['year']} {p['session'][:3]} {p['paper']:4s} {p['tz']} | "
            f"qp={'%dpg' % qp['pages'] if qp else '-':>5s} ms={'%dpg' % ms['pages'] if ms else '-':>5s} | "
            f"code={qp['examCode'] if qp else ''} {qp['paperCode'] if qp else ''} {' '.join(flag)}"
        )

    print(f"\nPaired clean English papers: {paired_en}")
    by_body = defaultdict(list)
    for r in recs:
        if not r["isMs"]:
            by_body[r["bodyMd5"]].append(f"{r['level']} {r['year']} {r['session']} {r['paper']} {r['tz']}")
    print("Body-identical QP groups:")
    for v in by_body.values():
        if len(v) > 1:
            print("  ", " == ".join(v))
    by_md5 = defaultdict(list)
    for r in recs:
        by_md5[r["md5"]].append(r["file"])
    print("Byte-identical files:")
    for v in by_md5.values():
        if len(v) > 1:
            print("  ", " == ".join(v))


if __name__ == "__main__":
    main()
