#!/usr/bin/env python3
"""Compile IBfolio problem batches across all IB subjects into data/<subject>/bundle.js,
data/<subject>/all_problems.json, data/catalog.js, data/catalog.json, subjects.js,
and backwards-compatible data/bundle.js + data/all_problems.json (Math AA)."""
import argparse
import json
import os
import re
from collections import Counter, defaultdict
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
COMPILED_DIR = os.path.join(ROOT, "compiled_batches")
DATA_DIR = os.path.join(ROOT, "data")
SUBJECTS_JSON = os.path.join(DATA_DIR, "subjects.json")
os.makedirs(DATA_DIR, exist_ok=True)

# Canonical archetypes for Math AA SL (preserved for clean Archetype Guide grouping)
MATH_AA_CANONICAL_ARCHETYPES = {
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


def load_subjects():
    with open(SUBJECTS_JSON, encoding="utf-8") as f:
        return json.load(f)


def sync_subjects_js(subjects):
    """Keep subjects.js in sync with data/subjects.json."""
    js = "\n".join([
        "// Auto-synced from data/subjects.json (single source of truth for all IBfolio subjects).",
        "// Works identically over HTTP(S) and file://.",
        "window.IBFOLIO_BUNDLES = window.IBFOLIO_BUNDLES || {};",
        "window.IBFOLIO_SUBJECTS = " + json.dumps(subjects, ensure_ascii=False) + ";",
        "window.IBFOLIO_SUBJECT_MAP = new Map(window.IBFOLIO_SUBJECTS.map(s => [s.id, s]));",
        "window.IBfolioSubjects = {",
        "  all: () => window.IBFOLIO_SUBJECTS,",
        "  get: id => window.IBFOLIO_SUBJECT_MAP.get(id) || null,",
        "  papersFor(subject, level, era = 'all') {",
        "    if (!subject) return [];",
        "    const hl = level === 'hl';",
        "    return subject.papers.filter(p => (hl || !p.hlOnly) && (era === 'all' || !p.era || p.era === era));",
        "  },",
        "  topicsFor(subject, level, includeLegacy = false) {",
        "    if (!subject) return [];",
        "    const hl = level === 'hl';",
        "    return subject.topics",
        "      .filter(t => (includeLegacy || !t.legacy) && (hl || t.level !== 'HL'))",
        "      .map(t => ({ ...t, subtopics: t.subtopics.filter(sub => hl || sub.level !== 'HL') }))",
        "      .filter(t => t.subtopics.length > 0);",
        "  },",
        "  badgeFor(subject, problem) {",
        "    if (!subject || !problem) return '';",
        "    const paper = subject.papers.find(p => p.code === problem.paper);",
        "    if (subject.hasCalculatorToggle && problem.calculator !== undefined) {",
        "      if (subject.id === 'math-aa') return problem.calculator ? 'GDC' : 'No GDC';",
        "      if (paper?.badge) return paper.badge;",
        "      return problem.calculator ? 'Calculator' : 'No Calculator';",
        "    }",
        "    return paper?.badge || problem.paper || '';",
        "  },",
        "  gradeBoundariesFor(subject, level) {",
        "    const b = subject?.gradeBoundaries;",
        "    return (level === 'hl' ? b?.hl : b?.sl) || [17, 29, 44, 58, 68, 79];",
        "  }",
        "};",
        "",
    ])
    with open(os.path.join(ROOT, "subjects.js"), "w", encoding="utf-8") as f:
        f.write(js)


def check_balanced_latex(text):
    if not isinstance(text, str):
        return True
    s = text.replace(r"\$", "")
    if s.count("$$") % 2 != 0:
        return False
    rem = s.replace("$$", "")
    return rem.count("$") % 2 == 0


def sanitize_katex(obj):
    if isinstance(obj, str):
        return re.sub(r"(\\[,;!])\^", r"\1{}^", obj)
    if isinstance(obj, list):
        return [sanitize_katex(x) for x in obj]
    if isinstance(obj, dict):
        return {k: sanitize_katex(v) for k, v in obj.items()}
    return obj


def canonicalize_archetype(subject_id, sub, raw_arch, subtopic_name):
    if subject_id != "math-aa":
        return (raw_arch or subtopic_name or sub).strip()
    base = MATH_AA_CANONICAL_ARCHETYPES.get(sub, raw_arch or subtopic_name or sub)
    low = (raw_arch or "").lower()
    if sub == "SL 1.4":
        if "depreciat" in low:
            return "Annual Depreciation & Asset Value"
        if any(k in low for k in ("annuit", "loan", "deposit", "mortgage")):
            return "Annuities, Loans & Regular Deposits (TVM)"
        return "Compound Interest & Doubling Time (TVM)"
    if sub == "SL 2.5":
        if "inverse" in low and "composite" in low:
            return "Composite & Inverse Functions"
        if "inverse" in low:
            return "Inverse Functions & Restricted Domains"
        if "composite" in low:
            return "Composite Functions"
    if sub == "SL 2.7":
        if "discriminant" in low or "root" in low:
            return "Discriminant & Nature of Roots"
        if "inequalit" in low:
            return "Quadratic Inequalities"
    if sub == "SL 5.8":
        if any(k in low for k in ("optim", "minim", "maxim")):
            return "Calculus Optimization Problems"
        if "inflect" in low or "inflex" in low:
            return "Points of Inflection & Concavity"
    if sub == "SL 5.11":
        if "between" in low or "enclosed" in low:
            return "Area Between Two Curves"
        return "Definite Integrals & Area Under a Curve"
    return base


def build_subtopic_lookup(subject):
    topic_names = {}
    sub_meta = {}
    num_to_code = {}
    first_sub_by_topic = {}
    for t in subject["topics"]:
        tnum = int(t["topic"])
        topic_names[tnum] = t["name"]
        for s in t["subtopics"]:
            code = s["code"]
            if tnum not in first_sub_by_topic:
                first_sub_by_topic[tnum] = code
            sub_meta[code] = {
                "code": code,
                "name": s["name"],
                "topic": tnum,
                "level": s.get("level", t.get("level", "SL")),
            }
            m = re.match(r"^(?:(?:SL|AHL)\s+)?(\d+\.\d+)$", code)
            if m:
                num_to_code[m.group(1)] = code
            if code.lower().startswith("opt "):
                num_to_code[code.lower()] = code
    return topic_names, sub_meta, num_to_code, first_sub_by_topic


def normalize_subtopic(raw_code, raw_topic, sub_meta, num_to_code, first_sub_by_topic):
    if raw_code:
        s = str(raw_code).strip()
        if s in sub_meta:
            return s
        low = s.lower()
        if low in num_to_code:
            return num_to_code[low]
        m = re.search(r"(\d+\.\d+)", s)
        if m and m.group(1) in num_to_code:
            return num_to_code[m.group(1)]
        opt = re.search(r"opt(?:ion)?\s*([a-d])", low)
        if opt and f"opt {opt.group(1)}" in num_to_code:
            return num_to_code[f"opt {opt.group(1)}"]
    tnum = int(raw_topic) if raw_topic and int(raw_topic) in first_sub_by_topic else next(iter(first_sub_by_topic))
    return first_sub_by_topic[tnum]


def sub_sort_key(code):
    s = str(code)
    # 2025 Tools & Experimental Skills sort after Themes / Structure & Reactivity
    m = re.fullmatch(r"T\.(\d+)", s)
    if m:
        return (190, int(m.group(1)), s)
    # Chemistry 2025 syllabus codes: S1.1-S3.2 then R1.1-R3.4 after numbered topics and options
    m = re.fullmatch(r"([SR])(\d+)\.(\d+)", s)
    if m:
        base = 110 if m.group(1) == "S" else 120
        return (base + int(m.group(2)), int(m.group(3)), s)
    # Biology 2025 syllabus codes: A1.1-D4.3 after numbered topics and options
    m = re.fullmatch(r"([A-D])(\d+)\.(\d+)", s)
    if m:
        return (130 + (ord(m.group(1)) - ord("A")) * 10 + int(m.group(2)), int(m.group(3)), s)
    m = re.search(r"(\d+)\.(\d+)", s)
    if m:
        return (int(m.group(1)), int(m.group(2)), s)
    # Lettered themes from newer syllabi (e.g. Physics 2025 "A.1"–"E.5") sort after numbered topics and options
    m = re.fullmatch(r"([A-Z])\.(\d+)", s)
    if m:
        return (100 + ord(m.group(1)) - ord("A"), int(m.group(2)), s)
    return (99, 99, s)


def collect_batch_files(subject_id):
    files = []
    # Legacy root compiled_batches/*.json belong to math-aa
    if subject_id == "math-aa" and os.path.isdir(COMPILED_DIR):
        for name in sorted(os.listdir(COMPILED_DIR)):
            fp = os.path.join(COMPILED_DIR, name)
            if name.endswith(".json") and os.path.isfile(fp):
                files.append((name, fp))
    sub_dir = os.path.join(COMPILED_DIR, subject_id)
    if os.path.isdir(sub_dir):
        for name in sorted(os.listdir(sub_dir)):
            fp = os.path.join(sub_dir, name)
            if name.endswith(".json") and os.path.isfile(fp):
                files.append((f"{subject_id}/{name}", fp))
    return files


def pick_mock(problems, name, desc, target_marks, time_min, predicate):
    pool = [p for p in problems if predicate(p)]
    if not pool:
        return None
    pool.sort(key=lambda x: (0 if x["sourceType"] == "past-paper" else 1, -(x.get("year") or 0), x["subtopic"]))
    sec_a = [p for p in pool if p.get("section") == "A"]
    sec_b = [p for p in pool if p.get("section") == "B"]
    chosen = []
    used_subs = Counter()
    total = 0

    def pick_from(candidates, mark_budget):
        nonlocal total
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

    if target_marks >= 60 and sec_a and sec_b:
        pick_from(sec_a, int(target_marks * 0.48))
        pick_from(sec_b, target_marks)
        if total < target_marks - 6:
            pick_from(sec_a, target_marks)
    else:
        pick_from(pool, target_marks)

    return {
        "id": re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"),
        "title": name,
        "description": desc,
        "targetMarks": target_marks,
        "actualMarks": sum(c["marks"] for c in chosen),
        "durationMin": time_min,
        "problemIds": [c["id"] for c in chosen],
    }


def compile_subject(subject, global_seen_ids, global_progress_ids):
    sid = subject["id"]
    topic_names, sub_meta, num_to_code, first_sub_by_topic = build_subtopic_lookup(subject)
    valid_papers = {p["code"]: p for p in subject["papers"]}
    default_paper = subject["papers"][0]["code"] if subject["papers"] else "P1"

    problems = []
    issues = []
    batch_files = collect_batch_files(sid)

    for label, fp in batch_files:
        with open(fp, encoding="utf-8") as f:
            arr = json.load(f)
        if not isinstance(arr, list):
            issues.append(f"{label}: not a list")
            continue
        for idx, p in enumerate(arr):
            p = sanitize_katex(p)
            if not isinstance(p, dict):
                continue
            pid = p.get("id")
            progress_id = p.get("progressId", pid)
            for value in (pid, progress_id):
                if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,128}", value):
                    raise ValueError(f"{label}[{idx}] needs a stable question ID, got {value!r}")
            if pid in global_seen_ids or progress_id in global_progress_ids:
                raise ValueError(f"{label}[{idx}] duplicate global question or progress ID: {pid}, {progress_id}")
            global_seen_ids.add(pid)
            global_progress_ids.add(progress_id)

            raw_topic = p.get("topic")
            if raw_topic is not None:
                try:
                    raw_topic = int(raw_topic)
                except (ValueError, TypeError):
                    raw_topic = None
            sub = normalize_subtopic(p.get("subtopic"), raw_topic, sub_meta, num_to_code, first_sub_by_topic)
            meta = sub_meta[sub]
            topic = meta["topic"]

            paper_code = str(p.get("paper") or default_paper).upper()
            if paper_code not in valid_papers:
                paper_code = default_paper
            paper_def = valid_papers[paper_code]

            # Determine SL vs HL level: explicit field wins; otherwise HL if subtopic or paper is HL-only
            raw_level = str(p.get("level") or "").upper()
            if raw_level in ("SL", "HL"):
                level = raw_level
            elif meta["level"] == "HL" or paper_def.get("hlOnly"):
                level = "HL"
            else:
                level = "SL"

            p["id"] = pid
            p["subject"] = sid
            p["level"] = level
            p["topic"] = topic
            p["topicName"] = topic_names[topic]
            p["subtopic"] = sub
            p["subtopicName"] = meta["name"]
            p["marks"] = int(p.get("marks") or (1 if p.get("questionType") == "mcq" else 6))
            p["paper"] = paper_code
            p["calculator"] = bool(p.get("calculator", paper_def.get("calculator", True)))
            if paper_def.get("hasSections") is False:
                p["section"] = ""
            elif subject.get("hasSections"):
                raw_sec = str(p.get("section", "")).upper()
                if raw_sec in ("A", "B", "C"):
                    p["section"] = raw_sec
                else:
                    p["section"] = "B" if p["marks"] >= 10 else "A"
            else:
                p["section"] = str(p.get("section", "")).upper()

            if p.get("questionType"):
                p["questionType"] = str(p["questionType"]).lower()
            p["sourceType"] = p.get("sourceType") or ("questionbank" if "qb" in label.lower() else "past-paper")
            p["rawArchetype"] = (p.get("archetype") or p["subtopicName"]).strip()
            p["archetype"] = canonicalize_archetype(sid, sub, p["rawArchetype"], p["subtopicName"])
            p["difficulty"] = (
                p.get("difficulty")
                if p.get("difficulty") in ("Easy", "Medium", "Hard")
                else ("Hard" if p["marks"] >= 12 else ("Medium" if p["marks"] >= 6 else "Easy"))
            )
            p["msAvailable"] = bool(p.get("msAvailable", True))
            p["parts"] = p.get("parts") if isinstance(p.get("parts"), list) else []
            p["steps"] = p.get("steps") if isinstance(p.get("steps"), list) else []
            if isinstance(p.get("options"), list):
                p["options"] = p["options"]
            p["msNotes"] = p.get("msNotes") or ""
            p["finalAnswerLatex"] = p.get("finalAnswerLatex") or ""
            p.pop("mondayScope", None)

            imgs = p.get("diagramImages") if isinstance(p.get("diagramImages"), list) else []
            valid_imgs = [im for im in imgs if os.path.exists(os.path.join(ROOT, im))]
            p["diagramImages"] = valid_imgs
            p["hasDiagram"] = len(valid_imgs) > 0

            for field in ("statementLatex", "finalAnswerLatex"):
                if not check_balanced_latex(p.get(field, "")):
                    issues.append(f"{pid}.{field}: unbalanced $")
            for st in p["steps"]:
                if not check_balanced_latex(st.get("contentLatex", "")):
                    issues.append(f"{pid}.step: unbalanced $")
            problems.append(p)

    problems.sort(key=lambda p: (sub_sort_key(p["subtopic"]), p["paper"], -(int(p.get("year") or 0)), p["id"]))

    arch_map = defaultdict(list)
    for p in problems:
        arch_map[(p["topic"], p["subtopic"], p["archetype"])].append(p)
    archetypes = []
    for (t, sub, arch), items in sorted(arch_map.items(), key=lambda kv: (sub_sort_key(kv[0][1]), -len(kv[1]), kv[0][2])):
        archetypes.append({
            "topic": t,
            "topicName": topic_names[t],
            "subtopic": sub,
            "subtopicName": sub_meta[sub]["name"],
            "level": sub_meta[sub]["level"],
            "name": arch,
            "count": len(items),
            "avgMarks": round(sum(x["marks"] for x in items) / len(items), 1),
            "problemIds": [x["id"] for x in items],
        })

    # Generate subject-appropriate mock presets using active (non-retired) problems
    active_problems = [p for p in problems if p.get("syllabus2025Fit") != "retired"]
    retired_count = len(problems) - len(active_problems)
    mock_presets = []
    for paper in subject["papers"]:
        pcode = paper["code"]
        if not paper.get("hlOnly") and paper.get("slMarks"):
            m = pick_mock(
                active_problems,
                f"Full {subject['shortName']} SL — {paper['label']}",
                f"Authentic SL {paper['label']} spanning all SL topics.",
                paper["slMarks"],
                paper["slMinutes"],
                lambda p, c=pcode: p["paper"] == c and p["level"] != "HL",
            )
            if m:
                m["level"] = "SL"
                m["paper"] = pcode
                mock_presets.append(m)
        if paper.get("hlMarks"):
            m = pick_mock(
                active_problems,
                f"Full {subject['shortName']} HL — {paper['label']}",
                f"Full HL {paper['label']} combining SL core and HL extensions.",
                paper["hlMarks"],
                paper["hlMinutes"],
                lambda p, c=pcode: p["paper"] == c,
            )
            if m:
                m["level"] = "HL"
                m["paper"] = pcode
                mock_presets.append(m)

    for t in subject["topics"]:
        if t.get("legacy"):
            continue
        tnum = t["topic"]
        m = pick_mock(
            active_problems,
            f"{t['short']} Mock — {t['name']}",
            f"Focused topic practice across {t['name']}.",
            36,
            40,
            lambda p, tn=tnum: p["topic"] == tn,
        )
        if m:
            m["level"] = t.get("level", "SL")
            m["topic"] = tnum
            mock_presets.append(m)

    sl_count = sum(1 for p in active_problems if p["level"] != "HL")
    hl_only_count = sum(1 for p in active_problems if p["level"] == "HL")
    paper_counts = {paper["code"]: sum(1 for p in active_problems if p["paper"] == paper["code"]) for paper in subject["papers"]}

    bundle = {
        "meta": {
            "subject": sid,
            "title": f"IB {subject['name']} — Questionbank & Mock Platform",
            "totalProblems": len(active_problems),
            "allProblemsCount": len(problems),
            "retiredCount": retired_count,
            "slCount": sl_count,
            "hlOnlyCount": hl_only_count,
            "pastPaperCount": sum(1 for p in active_problems if p["sourceType"] == "past-paper"),
            "questionbankCount": sum(1 for p in active_problems if p["sourceType"] == "questionbank"),
            "paperCounts": paper_counts,
            "missingMsCount": sum(1 for p in active_problems if not p["msAvailable"]),
            "topicCounts": {str(k): v for k, v in Counter(p["topic"] for p in active_problems).items()},
            "batchesLoaded": [label for label, _ in batch_files],
        },
        "topics": subject["topics"],
        "archetypes": archetypes,
        "mockPresets": mock_presets,
        "problems": problems,
    }

    out_dir = os.path.join(DATA_DIR, sid)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "all_problems.json"), "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False)
    with open(os.path.join(out_dir, "bundle.js"), "w", encoding="utf-8") as f:
        f.write("window.IBFOLIO_BUNDLES = window.IBFOLIO_BUNDLES || {};\n")
        f.write(f"window.IBFOLIO_BUNDLES[{json.dumps(sid)}] = ")
        json.dump(bundle, f, ensure_ascii=False)
        f.write(";\n")
        if sid == "math-aa":
            f.write("window.IB_MATH_PLATFORM_DATA = window.IBFOLIO_BUNDLES['math-aa'];\n")

    # Maintain legacy data/bundle.js & data/all_problems.json for Math AA backwards compatibility
    if sid == "math-aa":
        with open(os.path.join(DATA_DIR, "all_problems.json"), "w", encoding="utf-8") as f:
            json.dump(bundle, f, ensure_ascii=False)
        with open(os.path.join(DATA_DIR, "bundle.js"), "w", encoding="utf-8") as f:
            f.write("window.IBFOLIO_BUNDLES = window.IBFOLIO_BUNDLES || {};\n")
            f.write("window.IBFOLIO_BUNDLES['math-aa'] = ")
            json.dump(bundle, f, ensure_ascii=False)
            f.write(";\nwindow.IB_MATH_PLATFORM_DATA = window.IBFOLIO_BUNDLES['math-aa'];\n")

    summary = {
        "totalProblems": len(active_problems),
        "retiredCount": retired_count,
        "slCount": sl_count,
        "hlOnlyCount": hl_only_count,
        "pastPaperCount": bundle["meta"]["pastPaperCount"],
        "pastPaperSlCount": sum(1 for p in active_problems if p["sourceType"] == "past-paper" and p["level"] != "HL"),
        "questionbankCount": bundle["meta"]["questionbankCount"],
        "paperCounts": paper_counts,
        "topicCounts": bundle["meta"]["topicCounts"],
        "status": "populated" if problems else "skeleton",
    }
    return bundle, summary, issues


def main():
    parser = argparse.ArgumentParser(description="Compile IBfolio subject questionbank bundles.")
    parser.add_argument("--subject", help="Compile only a single subject ID (still updates catalog).")
    args = parser.parse_args()

    subjects = load_subjects()
    sync_subjects_js(subjects)

    catalog_path = os.path.join(DATA_DIR, "catalog.json")
    catalog = {"generated": str(date.today()), "subjects": {}}
    if args.subject and os.path.exists(catalog_path):
        with open(catalog_path, encoding="utf-8") as f:
            catalog = json.load(f)
        catalog["generated"] = str(date.today())

    global_seen_ids = set()
    global_progress_ids = set()

    targets = [s for s in subjects if not args.subject or s["id"] == args.subject]
    if not targets:
        raise SystemExit(f"Unknown subject: {args.subject}. Valid IDs: {[s['id'] for s in subjects]}")

    for subject in targets:
        bundle, summary, issues = compile_subject(subject, global_seen_ids, global_progress_ids)
        catalog["subjects"][subject["id"]] = summary
        print(
            f"[{subject['id']}] {summary['totalProblems']} problems "
            f"(SL: {summary['slCount']}, HL-only: {summary['hlOnlyCount']}) | "
            f"batches: {len(bundle['meta']['batchesLoaded'])} | LaTeX warnings: {len(issues)}"
        )
        for iss in issues[:10]:
            print("  WARN:", iss)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "catalog.js"), "w", encoding="utf-8") as f:
        f.write("window.IBFOLIO_CATALOG = ")
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write(";\n")
    print(f"Updated data/catalog.json, data/catalog.js, and subjects.js.")


if __name__ == "__main__":
    main()
