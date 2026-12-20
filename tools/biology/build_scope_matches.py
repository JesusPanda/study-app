#!/usr/bin/env python3
"""Build data/biology/scope-matches.js mapping 2025 Biology subtopics (A1.1-D4.3)
to matching 2016-syllabus questions using direct subtopic equivalences + Gemini Decision 2 classifications."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BUNDLE_JSON = os.path.join(ROOT, "data", "biology", "all_problems.json")
D2_META = os.path.join(ROOT, "raw_batches", "biology", "_decision2_meta.json")
OUT_JS = os.path.join(ROOT, "data", "biology", "scope-matches.js")

DIRECT_SUBTOPICS = {
    "A1.1": ["2.2"],
    "A1.2": ["2.6", "7.1"],
    "A2.1": ["1.5"],
    "A2.2": ["1.1", "1.2"],
    "A2.3": [],
    "A3.1": ["3.1", "3.2", "5.3"],
    "A3.2": ["5.4"],
    "A4.1": ["5.1", "10.3"],
    "A4.2": [],
    "B1.1": ["2.3"],
    "B1.2": ["2.4"],
    "B2.1": ["1.3", "1.4"],
    "B2.2": ["1.2"],
    "B2.3": ["1.1"],
    "B3.1": ["6.4"],
    "B3.2": ["6.2", "9.1", "9.2"],
    "B3.3": ["11.2"],
    "B4.1": [],
    "B4.2": [],
    "C1.1": ["2.1", "2.5", "8.1"],
    "C1.2": ["2.8", "8.2"],
    "C1.3": ["2.9", "8.3"],
    "C2.1": [],
    "C2.2": ["6.5"],
    "C3.1": ["6.5", "6.6", "9.3"],
    "C3.2": ["6.3", "11.1"],
    "C4.1": ["4.1"],
    "C4.2": ["4.2", "4.3"],
    "D1.1": ["2.7", "3.5", "7.1"],
    "D1.2": ["2.7", "7.2", "7.3"],
    "D1.3": ["3.1", "3.5"],
    "D2.1": ["1.6", "3.3", "10.1"],
    "D2.2": ["7.2"],
    "D2.3": ["1.4"],
    "D3.1": ["6.6", "9.4", "11.4"],
    "D3.2": ["3.4", "10.2"],
    "D3.3": ["6.6", "11.3"],
    "D4.1": ["5.2", "10.3"],
    "D4.2": [],
    "D4.3": ["4.4"],
}


def main():
    bundle = json.load(open(BUNDLE_JSON, encoding="utf-8"))
    d2 = json.load(open(D2_META, encoding="utf-8"))
    old = [p for p in bundle["problems"] if p.get("syllabus") == "2016"]
    old_subs = {p["subtopic"] for p in old}

    rules = {}
    for code in DIRECT_SUBTOPICS:
        subs = [s for s in DIRECT_SUBTOPICS[code] if s in old_subs]
        covered = set()
        for p in old:
            if p["subtopic"] in subs or any(s in subs for s in (p.get("secondarySubtopics") or [])):
                covered.add(p["id"])
        qids = []
        for p in old:
            if p["id"] in covered:
                continue
            m = d2.get(p["id"], {})
            if m.get("match2025") == code and m.get("match2025Conf", 0) >= 0.65:
                qids.append(p["id"])
        entry = {}
        if subs:
            entry["subtopics"] = subs
        if qids:
            entry["questions"] = sorted(qids)
        rules[code] = entry

    js = (
        "// Older 2016-syllabus Biology questions relevant to each 2025 Theme A-D subtopic.\n"
        "// Keep original paper and syllabus labels intact.\n"
        "window.IBfolioBiologyMatches = "
        + json.dumps(rules, ensure_ascii=False, indent=2)
        + ";\n"
    )
    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write(js)
    total_q = sum(len(v.get("questions", [])) for v in rules.values())
    print(f"Wrote {OUT_JS}: {len(rules)} 2025 subtopics, {total_q} extra individual question links")


if __name__ == "__main__":
    main()
