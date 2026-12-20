#!/usr/bin/env python3
"""Build data/chemistry/scope-matches.js mapping 2025 Chemistry subtopics (S1.1-S3.2, R1.1-R3.4)
to matching 2016-syllabus questions using direct subtopic equivalences + Gemini Decision 2 classifications."""
import json
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BUNDLE_JSON = os.path.join(ROOT, "data", "chemistry", "all_problems.json")
D2_META = os.path.join(ROOT, "raw_batches", "chemistry", "_decision2_meta.json")
OUT_JS = os.path.join(ROOT, "data", "chemistry", "scope-matches.js")

# Clean, unambiguous 1-to-1 or direct 2016 -> 2025 subtopic mappings
DIRECT_SUBTOPICS = {
    "S1.1": ["1.1"],
    "S1.2": ["2.1"],
    "S1.3": ["2.2", "12.1"],
    "S1.4": ["1.2"],
    "S1.5": [],  # Gas laws were inside 1.3; matched via archetype + Decision 2
    "S2.1": ["4.1"],
    "S2.2": ["4.2", "4.3", "4.4", "14.1", "14.2"],
    "S2.3": ["4.5"],
    "S2.4": [],  # Bonding triangle & polymers were in Opt A; matched via Decision 2
    "S3.1": ["3.1", "3.2", "13.1", "13.2"],
    "S3.2": ["10.1", "11.3", "20.3", "21.1"],
    "R1.1": ["5.1"],
    "R1.2": ["5.2", "5.3", "15.1"],
    "R1.3": [],  # Fuels / energy density / fuel cells were in Opt C; matched via Decision 2
    "R1.4": ["15.2"],
    "R2.1": ["1.3"],
    "R2.2": ["6.1", "16.1", "16.2"],
    "R2.3": ["7.1", "17.1"],
    "R3.1": ["8.1", "8.2", "8.3", "8.4", "18.2", "18.3"],
    "R3.2": ["9.1", "9.2", "19.1"],
    "R3.3": [],  # Free-radical substitution was inside 10.2; matched via Decision 2
    "R3.4": ["18.1", "20.1", "20.2"],
}

DIRECT_ARCHETYPES = {
    "S1.5": ["Gas Laws & Molar Volume of Gases"],
    "S2.4": ["Materials Classification, Bonding Triangles & Metals/ICP-OES", "Catalysts, Liquid Crystals & Polymers"],
    "R1.3": ["Energy Sources, Fossil Fuels & Octane Number", "Solar Energy, Biofuels & Dye-Sensitized Solar Cells", "Global Warming, Electrochemistry, Batteries & Fuel Cells"],
}


def main():
    bundle = json.load(open(BUNDLE_JSON, encoding="utf-8"))
    d2 = json.load(open(D2_META, encoding="utf-8"))
    old = [p for p in bundle["problems"] if p.get("syllabus") == "2016"]
    old_subs = {p["subtopic"] for p in old}
    old_archs = {p["archetype"] for p in old}

    rules = {}
    for code in DIRECT_SUBTOPICS:
        subs = [s for s in DIRECT_SUBTOPICS[code] if s in old_subs]
        archs = [a for a in DIRECT_ARCHETYPES.get(code, []) if a in old_archs]
        covered = set()
        for p in old:
            if p["subtopic"] in subs or any(s in subs for s in (p.get("secondarySubtopics") or [])) or p["archetype"] in archs:
                covered.add(p["id"])
        # Add individual 2016 questions that Decision 2 strongly matched to this 2025 subtopic (>= 0.65 conf)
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
        if archs:
            entry["archetypes"] = archs
        if qids:
            entry["questions"] = sorted(qids)
        rules[code] = entry

    js = (
        "// Older 2016-syllabus Chemistry questions relevant to each 2025 Structure/Reactivity subtopic.\n"
        "// Keep original paper and syllabus labels intact.\n"
        "window.IBfolioChemistryMatches = "
        + json.dumps(rules, ensure_ascii=False, indent=2)
        + ";\n"
    )
    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write(js)
    total_q = sum(len(v.get("questions", [])) for v in rules.values())
    print(f"Wrote {OUT_JS}: {len(rules)} 2025 subtopics, {total_q} extra individual question links")


if __name__ == "__main__":
    main()
