"""Helpers for compiling Math AA HL batches (see IB_STUDY_PLATFORM_PLAYBOOK.md).

Write LaTeX in raw strings; json.dump handles the backslash escaping.
"""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "compiled_batches", "math-aa")
SUBJ = {s["id"]: s for s in json.load(open(os.path.join(ROOT, "data", "subjects.json")))}["math-aa"]
SUBTOPICS = {st["code"]: st["name"] for t in SUBJ["topics"] for st in t["subtopics"]}
TOPIC_OF = {st["code"]: t["topic"] for t in SUBJ["topics"] for st in t["subtopics"]}
MON = {"May": "May", "Nov": "Nov"}

def step(part, title, marks, content, gdc=None):
    return {"part": part, "title": title, "marks": marks, "contentLatex": content, "gdcTip": gdc}

def problem(year, session, paper, tz, qnum, marks, subtopic, parts, steps, statement,
            final="", ms_notes="", section="B", calculator=None, difficulty="Hard",
            secondary=None, diagrams=None, ms_available=True, level=None, pdf_page=None,
            archetype=None):
    assert subtopic in SUBTOPICS, subtopic
    if parts:
        assert sum(p["marks"] for p in parts) == marks, (year, session, paper, tz, qnum, sum(p["marks"] for p in parts), marks)
    tzs = f"-{tz}" if tz else ""
    pid = f"math-aa-hl-{year}-{session}-{paper}{tzs}-Q{qnum}"
    base = f"{year}-{session}-{paper}{tzs}"
    diagrams = diagrams or []
    return {
        "id": pid, "subject": "math-aa", "level": level or ("HL" if paper == "P3" or subtopic.startswith("AHL") else "HL"),
        "source": f"{year} {session} {paper}{(' ' + tz) if tz else ''} · Q{qnum}",
        "sourceType": "past-paper", "year": year, "session": session, "paper": paper,
        "tz": tz or "TZ0", "qnum": qnum, "section": section, "marks": marks,
        "calculator": (paper != "P1") if calculator is None else calculator,
        "topic": TOPIC_OF[subtopic], "subtopic": subtopic,
        "archetype": archetype or SUBTOPICS[subtopic],
        "difficulty": difficulty, "pdfFile": f"{base}.pdf", "pdfPage": pdf_page,
        "msFile": f"{base}-MS.pdf", "msAvailable": ms_available,
        "hasDiagram": bool(diagrams), "diagramImages": diagrams,
        "statementLatex": statement, "parts": parts, "steps": steps if ms_available else [],
        "finalAnswerLatex": final, "msNotes": ms_notes,
        **({"secondarySubtopics": secondary} if secondary else {}),
    }

def P(label, marks, prompt):
    return {"label": label, "marks": marks, "promptLatex": prompt}

def write(name, problems):
    os.makedirs(OUT, exist_ok=True)
    ids = [p["id"] for p in problems]
    assert len(ids) == len(set(ids)), "duplicate ids"
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(problems, f, ensure_ascii=False, indent=1)
    print("wrote", path, len(problems), "problems,", sum(p["marks"] for p in problems), "marks")

def crop(pdf, page1, box80, out, dpi=130):
    """Render one page and crop to box given in 80-dpi pixel coords (x0,y0,x1,y1)."""
    import subprocess, tempfile
    from PIL import Image
    d = tempfile.mkdtemp()
    subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page1), "-l", str(page1), "-png", pdf, d + "/p"], check=True)
    img = Image.open([os.path.join(d, f) for f in os.listdir(d)][0])
    k = dpi / 80
    img.crop(tuple(int(v * k) for v in box80)).save(os.path.join(ROOT, out), optimize=True)
