#!/usr/bin/env python3
"""Merge compiled_batches/*.json into data/all_problems.json and data/bundle.js."""
import json
import os
import re
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
COMPILED_DIR = os.path.join(ROOT, "compiled_batches")
DATA_DIR = os.path.join(ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)

TOPIC_CATALOG = [
    {
        "topic": 1, "name": "Number & Algebra", "short": "Topic 1",
        "subtopics": [
            ("SL 1.1", "Scientific Notation & Standard Form"),
            ("SL 1.2", "Arithmetic Sequences & Series"),
            ("SL 1.3", "Geometric Sequences & Series"),
            ("SL 1.4", "Financial Applications"),
            ("SL 1.5", "Intro to Exponents & Logarithms"),
            ("SL 1.6", "Simple Deductive Proof"),
            ("SL 1.7", "Laws of Exponents & Logarithms"),
            ("SL 1.8", "Infinite Geometric Series"),
            ("SL 1.9", "Binomial Theorem"),
        ],
    },
    {
        "topic": 2, "name": "Functions", "short": "Topic 2",
        "subtopics": [
            ("SL 2.1", "Straight Lines"),
            ("SL 2.2", "Functions, Domain & Range"),
            ("SL 2.3", "Graphs of Functions"),
            ("SL 2.4", "Key Features & Intersections"),
            ("SL 2.5", "Composite & Inverse Functions"),
            ("SL 2.6", "Quadratic Functions"),
            ("SL 2.7", "Quadratic Equations, Inequalities & Discriminant"),
            ("SL 2.8", "Rational Functions & Asymptotes"),
            ("SL 2.9", "Exponential & Logarithmic Functions"),
            ("SL 2.10", "Solving Equations Graphically & Analytically"),
            ("SL 2.11", "Transformations of Graphs"),
        ],
    },
    {
        "topic": 3, "name": "Geometry & Trigonometry", "short": "Topic 3",
        "subtopics": [
            ("SL 3.1", "3D Geometry & Solids"),
            ("SL 3.2", "Sine Rule, Cosine Rule & Area"),
            ("SL 3.3", "Applications of Trigonometry"),
            ("SL 3.4", "Radians, Arcs & Sectors"),
            ("SL 3.5", "Unit Circle & Exact Trig Values"),
            ("SL 3.6", "Trig Identities & Double Angles"),
            ("SL 3.7", "Sinusoidal Modelling"),
            ("SL 3.8", "Solving Trigonometric Equations"),
        ],
    },
    {
        "topic": 4, "name": "Statistics & Probability", "short": "Topic 4",
        "subtopics": [
            ("SL 4.1", "Sampling & Outliers"),
            ("SL 4.2", "Cumulative Frequency & Box Plots"),
            ("SL 4.3", "Mean, Variance & Standard Deviation"),
            ("SL 4.4", "Correlation & Regression (y on x)"),
            ("SL 4.5", "Basic Probability"),
            ("SL 4.6", "Venn & Tree Diagrams"),
            ("SL 4.7", "Discrete Random Variables"),
            ("SL 4.8", "Binomial Distribution"),
            ("SL 4.9", "Normal & Inverse Normal"),
            ("SL 4.10", "Regression Line (x on y)"),
            ("SL 4.11", "Conditional Probability & Independence"),
            ("SL 4.12", "Standardization & Unknown Parameters"),
            ("SL 4.13", "Bayes' Theorem"),
        ],
    },
    {
        "topic": 5, "name": "Calculus", "short": "Topic 5",
        "subtopics": [
            ("SL 5.1", "Limits & Derivative as Gradient"),
            ("SL 5.2", "Increasing & Decreasing Functions"),
            ("SL 5.3", "Differentiation of Polynomials"),
            ("SL 5.4", "Tangents & Normals"),
            ("SL 5.5", "Intro to Integration & Definite Integrals"),
            ("SL 5.6", "Chain, Product & Quotient Rules"),
            ("SL 5.7", "Second Derivative & Curve Behaviour"),
            ("SL 5.8", "Extrema, Optimization & Inflection"),
            ("SL 5.9", "Kinematics"),
            ("SL 5.10", "Indefinite Integration & Substitution"),
            ("SL 5.11", "Areas Under & Between Curves"),
        ],
    },
]

SUBTOPIC_NAMES = {code: name for t in TOPIC_CATALOG for code, name in t["subtopics"]}
TOPIC_NAMES = {t["topic"]: t["name"] for t in TOPIC_CATALOG}

def normalize_subtopic(code, topic):
    if not code:
        return f"SL {topic}.1"
    m = re.search(r"(\d+)\.(\d+)", str(code))
    if m:
        c = f"SL {m.group(1)}.{m.group(2)}"
        if c in SUBTOPIC_NAMES:
            return c
    return f"SL {topic}.1"

def check_balanced_latex(text):
    if not isinstance(text, str):
        return True
    s = text.replace(r"\$", "")
    if s.count("$$") % 2 != 0:
        return False
    rem = s.replace("$$", "")
    return rem.count("$") % 2 == 0


CANONICAL_ARCHETYPES = {
    "SL 1.1": "Scientific Notation & Standard Form",
    "SL 1.2": "Arithmetic Sequences & Series",
    "SL 1.3": "Geometric Sequences & Series",
    "SL 1.4": "Compound Interest, Depreciation & TVM Finance",
    "SL 1.5": "Intro to Exponents & Logarithms",
    "SL 1.6": "Deductive Algebraic Proof",
    "SL 1.7": "Logarithm Laws & Exponential Equations",
    "SL 1.8": "Infinite Geometric Series & Convergence",
    "SL 1.9": "Binomial Theorem & Expansion Coefficients",
    "SL 2.1": "Straight Lines & Perpendicular Bisectors",
    "SL 2.2": "Functions, Domain & Range",
    "SL 2.3": "Graph Sketching & Modelling",
    "SL 2.4": "Key Graph Features & Intersections (GDC)",
    "SL 2.5": "Composite & Inverse Functions",
    "SL 2.6": "Quadratic Functions, Vertex & Optimization",
    "SL 2.7": "Quadratic Equations, Inequalities & Discriminant",
    "SL 2.8": "Rational Functions & Asymptotes",
    "SL 2.9": "Exponential & Logarithmic Functions/Models",
    "SL 2.10": "Solving Equations Graphically & Analytically",
    "SL 2.11": "Graph Transformations",
    "SL 3.1": "3D Geometry, Distance, Midpoint & Solids",
    "SL 3.2": "Sine Rule, Cosine Rule & Triangle Area",
    "SL 3.3": "Bearings, Elevation/Depression & 2D/3D Trig",
    "SL 3.4": "Radians, Arc Length, Sectors & Segments",
    "SL 3.5": "Unit Circle, Exact Trig Values & Ambiguous Case",
    "SL 3.6": "Trig Identities & Double-Angle Formulae",
    "SL 3.7": "Sinusoidal Functions & Periodic Modelling",
    "SL 3.8": "Solving Trigonometric Equations",
    "SL 4.1": "Sampling Methods & Outliers",
    "SL 4.2": "Cumulative Frequency, Histograms & Box Plots",
    "SL 4.3": "Mean, Median, Variance, SD & Linear Shifts",
    "SL 4.4": "Correlation & Regression Line (y on x)",
    "SL 4.5": "Basic Probability & Expected Occurrences",
    "SL 4.6": "Venn Diagrams, Tree Diagrams & Combined Events",
    "SL 4.7": "Discrete Random Variables & Expected Value",
    "SL 4.8": "Binomial Distribution",
    "SL 4.9": "Normal & Inverse Normal Distributions",
    "SL 4.10": "Regression Line (x on y)",
    "SL 4.11": "Conditional Probability & Independence",
    "SL 4.12": "Standardization (z-scores) & Unknown μ, σ",
    "SL 4.13": "Bayes' Theorem & Conditional Trees",
    "SL 5.1": "Limits & Derivative as Gradient",
    "SL 5.2": "Increasing & Decreasing Functions",
    "SL 5.3": "Differentiation of Polynomials",
    "SL 5.4": "Tangents & Normals to Curves",
    "SL 5.5": "Intro to Integration & Definite Integrals",
    "SL 5.6": "Chain, Product & Quotient Rules",
    "SL 5.7": "Second Derivative & f / f' / f'' Graphs",
    "SL 5.8": "Stationary Points, Inflection & Optimization",
    "SL 5.9": "Kinematics (Displacement, Velocity, Distance)",
    "SL 5.10": "Indefinite Integration & Substitution",
    "SL 5.11": "Definite Integrals & Areas Between Curves",
}

def canonicalize_archetype(sub, raw_arch):
    base = CANONICAL_ARCHETYPES.get(sub, raw_arch or sub)
    low = (raw_arch or "").lower()
    # Keep high-value sub-distinctions inside major subtopics where helpful
    if sub == "SL 1.4":
        if "depreciat" in low: return "Annual Depreciation & Asset Value"
        if "annuit" in low or "loan" in low or "deposit" in low or "mortgage" in low: return "Annuities, Loans & Regular Deposits (TVM)"
        return "Compound Interest & Doubling Time (TVM)"
    if sub == "SL 2.5":
        if "inverse" in low and "composite" in low: return "Composite & Inverse Functions"
        if "inverse" in low: return "Inverse Functions & Restricted Domains"
        if "composite" in low: return "Composite Functions"
    if sub == "SL 2.7":
        if "discriminant" in low or "root" in low: return "Discriminant & Nature of Roots"
        if "inequalit" in low: return "Quadratic Inequalities"
    if sub == "SL 5.8":
        if "optim" in low or "minim" in low or "maxim" in low: return "Calculus Optimization Problems"
        if "inflect" in low or "inflex" in low: return "Points of Inflection & Concavity"
    if sub == "SL 5.11":
        if "between" in low or "enclosed" in low: return "Area Between Two Curves"
        return "Definite Integrals & Area Under a Curve"
    return base


def sanitize_katex(obj):
    if isinstance(obj, str):
        return re.sub(r'(\\[,;!])\^', r'\1{}^', obj)
    if isinstance(obj, list):
        return [sanitize_katex(x) for x in obj]
    if isinstance(obj, dict):
        return {k: sanitize_katex(v) for k, v in obj.items()}
    return obj

def load_all():
    problems = []
    seen_ids = set()
    progress_ids = set()
    batch_files = sorted(f for f in os.listdir(COMPILED_DIR) if f.endswith(".json"))
    issues = []
    for bf in batch_files:
        fp = os.path.join(COMPILED_DIR, bf)
        with open(fp, encoding="utf-8") as f:
            arr = json.load(f)
        if not isinstance(arr, list):
            issues.append(f"{bf}: not a list")
            continue
        for idx, p in enumerate(arr):
            p = sanitize_katex(p)
            if not isinstance(p, dict):
                continue
            pid = p.get("id")
            progress_id = p.get("progressId", pid)
            for value in (pid, progress_id):
                if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,128}", value):
                    raise ValueError(f"{bf}[{idx}] needs a stable question ID, got {value!r}")
            if pid in seen_ids or progress_id in progress_ids:
                raise ValueError(f"{bf}[{idx}] duplicate question or progress ID: {pid}, {progress_id}")
            seen_ids.add(pid)
            progress_ids.add(progress_id)
            # Normalize topic/subtopic
            topic = int(p.get("topic") or 1)
            if topic not in TOPIC_NAMES:
                m = re.search(r"(\d+)\.", str(p.get("subtopic", "")))
                topic = int(m.group(1)) if m and int(m.group(1)) in TOPIC_NAMES else 1
            sub = normalize_subtopic(p.get("subtopic"), topic)
            p["id"] = pid
            p["topic"] = topic
            p["topicName"] = TOPIC_NAMES[topic]
            p["subtopic"] = sub
            p["subtopicName"] = SUBTOPIC_NAMES.get(sub, p.get("subtopicName") or "")
            p["marks"] = int(p.get("marks") or 6)
            p["paper"] = "P1" if str(p.get("paper", "")).upper() == "P1" else "P2"
            p["calculator"] = p["paper"] == "P2"
            p["section"] = "B" if str(p.get("section", "")).upper() == "B" or p["marks"] >= 10 else "A"
            p["sourceType"] = p.get("sourceType") or ("questionbank" if "qb" in bf else "past-paper")
            p["rawArchetype"] = (p.get("archetype") or p["subtopicName"]).strip()
            p["archetype"] = canonicalize_archetype(sub, p["rawArchetype"])
            p["difficulty"] = p.get("difficulty") if p.get("difficulty") in ("Easy", "Medium", "Hard") else ("Hard" if p["marks"] >= 12 else ("Medium" if p["marks"] >= 6 else "Easy"))
            p["msAvailable"] = bool(p.get("msAvailable", True))
            p["parts"] = p.get("parts") if isinstance(p.get("parts"), list) else []
            p["steps"] = p.get("steps") if isinstance(p.get("steps"), list) else []
            p["msNotes"] = p.get("msNotes") or ""
            p["finalAnswerLatex"] = p.get("finalAnswerLatex") or ""
            # Validate diagram images actually exist
            imgs = p.get("diagramImages") if isinstance(p.get("diagramImages"), list) else []
            valid_imgs = [im for im in imgs if os.path.exists(os.path.join(ROOT, im))]
            p["diagramImages"] = valid_imgs
            p["hasDiagram"] = len(valid_imgs) > 0
            # Check latex balance
            for field in ("statementLatex", "finalAnswerLatex"):
                if not check_balanced_latex(p.get(field, "")):
                    issues.append(f"{pid}.{field}: unbalanced $")
            for st in p["steps"]:
                if not check_balanced_latex(st.get("contentLatex", "")):
                    issues.append(f"{pid}.step: unbalanced $")
            problems.append(p)
    return problems, batch_files, issues

# Exact Monday Dec 14 P2 SL Test scope (from Ms Wilson's SL coverage tracker):
# Topic 1: SL 1.1–1.9 (all green)
# Topic 2: SL 2.1 (a-e), 2.2 (a-b), 2.3 (a-b), 2.4 (a-b), 2.5 (a-b), 2.6 (a-c), 2.7 (b quadratic formula only)
# Excluded from Monday SL scope: SL 2.7a/c (quadratic inequalities & discriminant), SL 2.8–2.11, and off-topic T4/T5 QB items.
MONDAY_SUBTOPICS = {
    "SL 1.1", "SL 1.2", "SL 1.3", "SL 1.4", "SL 1.5",
    "SL 1.6", "SL 1.7", "SL 1.8", "SL 1.9",
    "SL 2.1", "SL 2.2", "SL 2.3", "SL 2.4", "SL 2.5", "SL 2.6", "SL 2.7",
}
MONDAY_EXCLUDED_IDS = {
    # Pure SL 2.7a (quadratic inequalities) & SL 2.7c (discriminant / nature of roots) — white in SL tracker
    "2024-Nov-P2-1-Q6",
    "2024-Nov-P2-2-Q6",
    "QB-21M.2.SL.TZ2.5b",
    "2026-May-P1-3-Q7",
    "2025-May-P1-2-Q5",
    "2025-May-P1-3-Q5",
    "2023-May-P1-1-Q5",
    "2022-Nov-P1-TZ0-Q7",
    "2021-May-P1-1-Q7",
    # Mis-tagged Questionbank items requiring Topic 4 (Probability) or Topic 5 (Calculus / Kinematics)
    "QB-22M.2.SL.TZ1.4b",
    "QB-22M.2.SL.TZ2.6b",
    "QB-18N.2.SL.TZ0.T_4b.iii",
    "QB-21M.2.SL.TZ1.9e",
    "QB-17M.2.SL.TZ1.S_6",
}

def pick_mock(problems, name, desc, target_marks, time_min, predicate):
    pool = [p for p in problems if predicate(p)]
    # Sort newest past-papers first, diversify subtopics
    pool.sort(key=lambda x: (0 if x["sourceType"] == "past-paper" else 1, -(x.get("year") or 0), x["subtopic"]))
    sec_a = [p for p in pool if p["section"] == "A"]
    sec_b = [p for p in pool if p["section"] == "B"]
    chosen = []
    used_subs = Counter()
    total = 0

    def pick_from(candidates, mark_budget):
        nonlocal total
        # First pass: prefer unseen subtopics
        for allow_dup in (False, True):
            for p in candidates:
                if p["id"] in {c["id"] for c in chosen}:
                    continue
                if not allow_dup and used_subs[p["subtopic"]] > 0:
                    continue
                if total + p["marks"] <= mark_budget + 3:
                    chosen.append(p)
                    used_subs[p["subtopic"]] += 1
                    total += p["marks"]
                if total >= mark_budget - 3:
                    return

    if target_marks >= 70:
        pick_from(sec_a, int(target_marks * 0.48))
        pick_from(sec_b, target_marks)
        if total < target_marks - 6:
            pick_from(sec_a, target_marks)
    else:
        pick_from(sec_a + sec_b, target_marks)

    return {
        "id": re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"),
        "title": name,
        "description": desc,
        "targetMarks": target_marks,
        "actualMarks": sum(c["marks"] for c in chosen),
        "durationMin": time_min,
        "problemIds": [c["id"] for c in chosen],
    }

def main():
    problems, batch_files, issues = load_all()
    for p in problems:
        p["mondayScope"] = (p["subtopic"] in MONDAY_SUBTOPICS and p["id"] not in MONDAY_EXCLUDED_IDS)
    # Sort problems cleanly: Topic -> Subtopic -> Paper (P2 first) -> Year desc
    def sub_key(s):
        m = re.search(r"(\d+)\.(\d+)", s)
        return (int(m.group(1)), int(m.group(2))) if m else (99, 99)
    problems.sort(key=lambda p: (sub_key(p["subtopic"]), 0 if p["paper"] == "P2" else 1, -(p.get("year") or 0), p["id"]))

    # Build archetype summary
    arch_map = defaultdict(list)
    for p in problems:
        key = (p["topic"], p["subtopic"], p["archetype"])
        arch_map[key].append(p)
    archetypes = []
    for (t, sub, arch), items in sorted(arch_map.items(), key=lambda kv: (sub_key(kv[0][1]), -len(kv[1]), kv[0][2])):
        archetypes.append({
            "topic": t,
            "topicName": TOPIC_NAMES[t],
            "subtopic": sub,
            "subtopicName": SUBTOPIC_NAMES.get(sub, ""),
            "name": arch,
            "count": len(items),
            "p2Count": sum(1 for x in items if x["paper"] == "P2"),
            "p1Count": sum(1 for x in items if x["paper"] == "P1"),
            "avgMarks": round(sum(x["marks"] for x in items) / len(items), 1),
            "problemIds": [x["id"] for x in items],
        })

    # Build curated mock presets directly from real compiled IB problems
    mock_presets = [
        pick_mock(problems, "Monday P2 SL — Exact Test Scope Mock",
                  "Real IB Paper 2 (GDC) questions matching Monday's exact SL scope: SL 1.1–1.9 & SL 2.1–2.7b (excludes 2.7a/c discriminant & 2.8–2.11).",
                  80, 90, lambda p: p["mondayScope"] and p["paper"] == "P2"),
        pick_mock(problems, "Mini-Mock 1A — Sequences, Series & Finance",
                  "Focused drill on SL 1.2, 1.3, 1.4 & 1.8 (Arithmetic, Geometric, S_inf & TVM Finance).",
                  32, 35, lambda p: p["mondayScope"] and p["subtopic"] in ("SL 1.2", "SL 1.3", "SL 1.4", "SL 1.8")),
        pick_mock(problems, "Mini-Mock 1B — Logs, Exponents, Proof & Binomial",
                  "Focused drill on SL 1.1, 1.5, 1.6, 1.7 & 1.9 (your high-priority Topic 1 weak spots).",
                  32, 35, lambda p: p["mondayScope"] and p["subtopic"] in ("SL 1.1", "SL 1.5", "SL 1.6", "SL 1.7", "SL 1.9")),
        pick_mock(problems, "Mini-Mock 2A — Lines, Functions, Composite & Inverse",
                  "Focused drill on SL 2.1–2.5 (Lines, Domain/Range, Key Features, Composite & Inverse Functions).",
                  32, 35, lambda p: p["mondayScope"] and p["subtopic"] in ("SL 2.1", "SL 2.2", "SL 2.3", "SL 2.4", "SL 2.5")),
        pick_mock(problems, "Mini-Mock 2B — Quadratics & Graph Features (Monday)",
                  "Focused drill on SL 2.4, 2.6 & 2.7b (Quadratics, Vertex/Factored Forms, Quadratic Formula & GDC Features).",
                  32, 35, lambda p: p["mondayScope"] and p["subtopic"] in ("SL 2.4", "SL 2.6", "SL 2.7")),
        pick_mock(problems, "Later Topic 2 — Discriminant, Rationals, Exp/Log & Transforms",
                  "Not on Monday's test: SL 2.7a/c (Discriminant/Inequalities) & SL 2.8–2.11 (Rationals, Exp/Log Models & Transformations).",
                  36, 40, lambda p: p["subtopic"] in ("SL 2.7", "SL 2.8", "SL 2.9", "SL 2.10", "SL 2.11") and not p["mondayScope"]),
        pick_mock(problems, "Full IB Math AA SL — Paper 2 Mock (Topics 1–5)",
                  "Authentic 2021–2026 IB AA SL Paper 2 covering all five syllabus topics.",
                  80, 90, lambda p: p["paper"] == "P2" and p["sourceType"] == "past-paper"),
        pick_mock(problems, "Topic 3 Mock — Geometry & Trigonometry",
                  "Real 2021–2026 IB AA SL questions across SL 3.1–3.8.",
                  36, 40, lambda p: p["topic"] == 3),
        pick_mock(problems, "Topic 4 Mock — Statistics & Probability",
                  "Real 2021–2026 IB AA SL questions across SL 4.1–4.13.",
                  36, 40, lambda p: p["topic"] == 4),
        pick_mock(problems, "Topic 5 Mock — Calculus",
                  "Real 2021–2026 IB AA SL questions across SL 5.1–5.11.",
                  40, 45, lambda p: p["topic"] == 5),
    ]

    bundle = {
        "meta": {
            "title": "IB Math AA SL — Real Past-Paper Questionbank & Mock Platform",
            "totalProblems": len(problems),
            "mondayCount": sum(1 for p in problems if p["mondayScope"]),
            "mondayP2Count": sum(1 for p in problems if p["mondayScope"] and p["paper"] == "P2"),
            "mondayScopeLabel": "SL 1.1–1.9 (all) & SL 2.1–2.7b (excl. 2.7a/c discriminant & 2.8–2.11)",
            "pastPaperCount": sum(1 for p in problems if p["sourceType"] == "past-paper"),
            "questionbankCount": sum(1 for p in problems if p["sourceType"] == "questionbank"),
            "p2Count": sum(1 for p in problems if p["paper"] == "P2"),
            "p1Count": sum(1 for p in problems if p["paper"] == "P1"),
            "missingMsCount": sum(1 for p in problems if not p["msAvailable"]),
            "topicCounts": dict(Counter(p["topic"] for p in problems)),
            "batchesLoaded": batch_files,
        },
        "topics": [
            {
                "topic": t["topic"],
                "name": t["name"],
                "short": t["short"],
                "subtopics": [{"code": c, "name": n} for c, n in t["subtopics"]],
            }
            for t in TOPIC_CATALOG
        ],
        "archetypes": archetypes,
        "mockPresets": mock_presets,
        "problems": problems,
    }

    json_path = os.path.join(DATA_DIR, "all_problems.json")
    js_path = os.path.join(DATA_DIR, "bundle.js")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False)
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.IB_MATH_PLATFORM_DATA = ")
        json.dump(bundle, f, ensure_ascii=False)
        f.write(";\n")

    print(f"Built bundle from {len(batch_files)} batches -> {len(problems)} problems ({bundle['meta']['pastPaperCount']} past-paper, {bundle['meta']['questionbankCount']} QB)")
    print(f"Topic counts: {bundle['meta']['topicCounts']}")
    print(f"Archetypes: {len(archetypes)} | Missing MS: {bundle['meta']['missingMsCount']} | LaTeX balance warnings: {len(issues)}")
    for iss in issues[:15]:
        print("  WARN:", iss)

if __name__ == "__main__":
    main()
