#!/usr/bin/env python3
"""Validate a compiled Physics batch against its raw batch and the IBfolio quality gates.

Usage: python tools/physics/validate_batch.py compiled_batches/physics/<b>.json raw_batches/physics/<b>.json
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARCH = json.load(open(os.path.join(ROOT, "tools", "physics", "archetypes.json"), encoding="utf-8"))
KATEX = os.path.join(ROOT, "raw_batches", "physics", "_katex.min.js")

PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|UNCLEAR|raw PDF|flattened|missing table|see PDF|see the PDF|illegible)\b", re.I)
SMART_QUOTE_RE = re.compile(r"``|''")
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\ufffd]")
RAW_ONLY = ("questionText", "markschemeText", "questionRefImages", "markschemeRefImages", "alsoIn", "option")
REQUIRED = ("id", "subject", "level", "syllabus", "source", "sourceType", "year", "session", "paper", "tz", "qnum",
            "section", "questionType", "marks", "calculator", "topic", "subtopic", "archetype", "difficulty",
            "pdfFile", "pdfPage", "msFile", "msAvailable", "hasDiagram", "diagramImages", "statementLatex",
            "parts", "options", "steps", "finalAnswerLatex", "msNotes")
COPY = ("id", "level", "syllabus", "year", "session", "paper", "tz", "qnum", "pdfFile", "pdfPage", "msFile")


def subtopic_table():
    subjects = json.load(open(os.path.join(ROOT, "data", "subjects.json"), encoding="utf-8"))
    ph = next(s for s in subjects if s["id"] == "physics")
    t = {}
    for top in ph["topics"]:
        for s in top["subtopics"]:
            t[s["code"]] = (int(top["topic"]), s["level"], "2025" if int(top["topic"]) >= 14 else "2016")
    return t


def walk(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}" if path else k)


def balanced(text):
    s = text.replace(r"\$", "")
    return s.count("$$") % 2 == 0 and s.replace("$$", "").count("$") % 2 == 0


def validate(compiled, raw):
    errs = []
    try:
        items = json.load(open(compiled, encoding="utf-8"))
    except Exception as e:
        return [f"JSON parse error: {e}"]
    raws = {r["id"]: r for r in json.load(open(raw, encoding="utf-8"))}
    if not isinstance(items, list):
        return ["root must be a JSON array"]
    got = [x.get("id") for x in items if isinstance(x, dict)]
    miss = [i for i in raws if i not in got]
    extra = [i for i in got if i not in raws]
    if miss:
        errs.append(f"missing {len(miss)} raw ids: {miss[:6]}")
    if extra:
        errs.append(f"unexpected ids: {extra[:6]}")
    if len(got) != len(set(got)):
        errs.append("duplicate ids in batch")
    subs = subtopic_table()
    for p in items:
        pid = p.get("id")
        r = raws.get(pid)
        if r is None:
            continue
        for k in REQUIRED:
            if k not in p:
                errs.append(f"{pid}: missing field {k}")
        for k in RAW_ONLY:
            if k in p:
                errs.append(f"{pid}: remove raw-only field {k}")
        for k in COPY:
            if p.get(k) != r.get(k):
                errs.append(f"{pid}: {k}={p.get(k)!r} must equal raw {r.get(k)!r}")
        if p.get("subject") != "physics" or p.get("sourceType") != "past-paper":
            errs.append(f"{pid}: subject must be 'physics' and sourceType 'past-paper'")
        if p.get("msAvailable") is not True:
            errs.append(f"{pid}: msAvailable must be true (all raw items have a markscheme)")
        paper = r["paper"]
        sub = p.get("subtopic")
        if sub not in subs:
            errs.append(f"{pid}: invalid subtopic {sub!r}")
        else:
            topic, slvl, syl = subs[sub]
            if p.get("topic") != topic:
                errs.append(f"{pid}: topic must be {topic} for subtopic {sub}")
            if syl != r["syllabus"]:
                errs.append(f"{pid}: subtopic {sub} belongs to the {syl} syllabus but this question is {r['syllabus']} syllabus")
            if slvl == "HL" and p.get("level") != "HL":
                errs.append(f"{pid}: subtopic {sub} is HL-only; this question is on the SL paper so pick an SL subtopic")
            if p.get("archetype") not in ARCH.get(sub, []):
                errs.append(f"{pid}: archetype {p.get('archetype')!r} not in the closed list for {sub}: {ARCH.get(sub)}")
            if paper == "P3" and r.get("option") and sub != f"Opt {r['option']}":
                errs.append(f"{pid}: Paper 3 Option {r['option']} question must use subtopic 'Opt {r['option']}'")
            if paper == "P3" and not r.get("option") and sub.startswith("Opt"):
                errs.append(f"{pid}: Paper 3 Section A question must use a core subtopic (1.1-12.2), not an option")
        for sec in p.get("secondarySubtopics") or []:
            if sec not in subs or subs[sec][2] != r["syllabus"]:
                errs.append(f"{pid}: invalid secondarySubtopic {sec!r}")
        if p.get("difficulty") not in ("Easy", "Medium", "Hard"):
            errs.append(f"{pid}: difficulty must be Easy/Medium/Hard")
        exp_calc = paper != "P1"
        if p.get("calculator") is not exp_calc:
            errs.append(f"{pid}: calculator must be {str(exp_calc).lower()} for {paper}")
        exp_sec = r["section"] if paper == "P3" else ("A" if paper in ("P1", "P1A", "P1B") else "B")
        if p.get("section") != exp_sec:
            errs.append(f"{pid}: section must be {exp_sec!r}")
        imgs = p.get("diagramImages") or []
        if not set(imgs) <= set(r["diagramImages"]):
            errs.append(f"{pid}: diagramImages may only keep entries from the raw list")
        if p.get("hasDiagram") != bool(imgs):
            errs.append(f"{pid}: hasDiagram must equal bool(diagramImages)")
        for im in imgs:
            fp = os.path.join(ROOT, im)
            if not os.path.isfile(fp) or os.path.getsize(fp) == 0:
                errs.append(f"{pid}: missing image {im}")
        if paper in ("P1", "P1A"):
            if p.get("questionType") != "mcq" or p.get("marks") != 1 or p.get("parts") != []:
                errs.append(f"{pid}: MCQ needs questionType 'mcq', marks 1, parts []")
            opts = p.get("options") or []
            if [o.get("label") for o in opts] != ["A", "B", "C", "D"] or any(not str(o.get("textLatex", "")).strip() for o in opts):
                errs.append(f"{pid}: options must be 4 entries labelled A-D with non-empty textLatex")
            if p.get("correctOption") != r.get("correctOption"):
                errs.append(f"{pid}: correctOption must equal the official key {r.get('correctOption')!r}")
            if not p.get("steps"):
                errs.append(f"{pid}: MCQ needs at least one explanation step")
            if not str(p.get("statementLatex", "")).strip():
                errs.append(f"{pid}: empty statementLatex")
        else:
            qt = p.get("questionType")
            allowed = {"P1B": ("data",), "P2": ("short", "extended"), "P3": ("data",) if not r.get("option") else ("short", "extended")}[paper]
            if qt not in allowed:
                errs.append(f"{pid}: questionType must be one of {allowed}")
            if p.get("options") not in ([], None):
                errs.append(f"{pid}: options must be [] for structured questions")
            parts = p.get("parts")
            if not isinstance(parts, list) or not parts:
                errs.append(f"{pid}: parts must be a non-empty list")
            else:
                pm = sum(int(x.get("marks") or 0) for x in parts)
                if pm != p.get("marks"):
                    errs.append(f"{pid}: marks {p.get('marks')} != sum of part marks {pm}")
                if any(not isinstance(x.get("marks"), int) or x["marks"] <= 0 for x in parts):
                    errs.append(f"{pid}: every part needs positive integer marks")
                labels = [x.get("label") for x in parts]
                if len(labels) != len(set(labels)):
                    errs.append(f"{pid}: duplicate part labels {labels}")
                step_parts = {s.get("part") for s in p.get("steps") or []}
                uncovered = [l for l in labels if l not in step_parts]
                if uncovered:
                    errs.append(f"{pid}: no steps for parts {uncovered} (step.part must equal the part label)")
        for s in p.get("steps") or []:
            if not isinstance(s.get("marks"), list) or not str(s.get("contentLatex", "")).strip() or not s.get("title"):
                errs.append(f"{pid}: each step needs part, title, marks[] and contentLatex")
                break
        for path, text in walk(p):
            if CTRL_RE.search(text):
                errs.append(f"{pid}.{path}: control/replacement character")
            if SMART_QUOTE_RE.search(text):
                errs.append(f"{pid}.{path}: LaTeX smart quotes")
            m = PLACEHOLDER_RE.search(text)
            if m:
                errs.append(f"{pid}.{path}: placeholder/meta note {m.group(0)!r}")
            if not balanced(text):
                errs.append(f"{pid}.{path}: unbalanced $")
            if re.search(r"\\[,;!:]\s*\^", text):
                errs.append(f"{pid}.{path}: spacing command before ^ (write {{}}^\\circ)")
            if "«" in text or "»" in text:
                errs.append(f"{pid}.{path}: IB guillemets «» found: write optional words in plain parentheses")
            if "✓" in text or "✔" in text:
                errs.append(f"{pid}.{path}: tick mark found: put mark points in steps[].marks instead")
    if not errs and os.path.exists(KATEX):
        res = subprocess.run(["node", os.path.join(ROOT, "tools", "physics", "katex_check.cjs"), KATEX, compiled],
                             capture_output=True, text=True, encoding="utf-8")
        if res.returncode != 0:
            errs += [l for l in res.stdout.splitlines() if l.startswith(("KATEX ERROR", "MD BOLD"))][:30]
            if not errs:
                errs.append("KaTeX check failed: " + (res.stderr or res.stdout)[-400:])
    return errs


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: validate_batch.py <compiled.json> <raw.json>")
    errs = validate(sys.argv[1], sys.argv[2])
    if errs:
        print(f"FAIL ({len(errs)} issues) {sys.argv[1]}")
        for e in errs[:60]:
            print("  -", e)
        sys.exit(1)
    print(f"OK {sys.argv[1]} ({len(json.load(open(sys.argv[1], encoding='utf-8')))} problems)")


if __name__ == "__main__":
    main()
