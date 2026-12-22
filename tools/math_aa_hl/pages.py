"""Locate each HL question's exam and markscheme pages in the source PDFs."""
import glob
import json
import os
import re
import pymupdf as fitz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BANK = os.environ.get("IB_BANK_AA_HL", os.path.join(os.path.expanduser("~"), "Downloads", "IB Bank", "Math AA HL"))


def load_hl():
    out = []
    for fp in sorted(glob.glob(os.path.join(ROOT, "compiled_batches", "math-aa", "*.json"))):
        out += json.load(open(fp, encoding="utf-8"))
    return out


def pdf_paths(p):
    tz = "" if p["tz"] == "TZ0" else p["tz"] + " "
    month = {"May": "May", "Nov": "November"}[p["session"]]
    base = os.path.join(BANK, f"IB Math AA HL Paper {p['paper'][1]} {tz}{month} {p['year']}")
    return base + ".pdf", base + " markscheme.pdf"


def _question_pages(path, nums, markscheme):
    """{qnum: [0-based pages]}, scanning forward so question numbers must appear in order."""
    texts = [pg.get_text() for pg in fitz.open(path)]
    page = 0
    if markscheme:  # instruction pages hold numbered lists too; real answers carry "[n marks]"
        page = next(i for i, t in enumerate(texts)
                    if re.search(r"^\s*1\.?\s", t, re.M) and re.search(r"\[\s*\d+\s*marks?\s*\]", t)
                    and "Instructions to" not in t)
    found = {}
    for n in nums:
        rx = re.compile(rf"^\s*{n}(?:\.\s|\s*\n\s*\(a\))" if markscheme
                        else rf"^\s*{n}\.\s*[\[(]Maximum marks?", re.M)
        hit = next((i for i in range(page, len(texts)) if rx.search(texts[i])), None)
        if hit is not None:
            found[n] = page = hit
    out = {}
    for n in found:
        later = [found[m] for m in found if m > n]
        out[n] = list(range(found[n], max(found[n], min(later) if later else len(texts) - 1) + 1))
    return out


def locate(problems):
    """{id: (exam_pdf, [pages], ms_pdf, [pages])} with 0-based page numbers."""
    papers = {}
    for p in problems:
        papers.setdefault(pdf_paths(p), []).append(p)
    out = {}
    for (exam, ms), items in papers.items():
        nums = sorted(p["qnum"] for p in items)
        e, m = _question_pages(exam, nums, False), _question_pages(ms, nums, True)
        for p in items:
            out[p["id"]] = (exam, e.get(p["qnum"], []), ms, m.get(p["qnum"], []))
    return out


if __name__ == "__main__":
    probs = load_hl()
    loc = locate(probs)
    bad = [(i, len(v[1]), len(v[3])) for i, v in loc.items() if not v[1] or not v[3]]
    print(len(loc), "located; missing:", len(bad), bad[:40])
    print("max pages", max(len(v[1]) for v in loc.values()), max(len(v[3]) for v in loc.values()))
