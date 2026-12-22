#!/usr/bin/env python3
"""Classify, de-duplicate and audit Math AA HL questions with the Gemini Decisions API.

Uses gemini-decision-2 only (zero output tokens). Never call generative Gemini models here; see AGENTS.md.

  classify  subtopic, SL/HL level and syllabus fit for questions with no `syllabus` tag yet
  twins     is this HL question the same as one from that session's SL papers?
  audit     do the transcription and solution match the official exam and markscheme pages?
  control   audit deliberately corrupted copies, to show the audit scores separate good from bad

Results are cached in raw_batches/math-aa-hl/_decisions.json, so reruns only do missing work.
Source PDFs: $IB_BANK_AA_HL, default ~/Downloads/IB Bank/Math AA HL.
Usage: python tools/math_aa_hl/decisions_pass.py classify twins audit control
"""
import asyncio
import base64
import copy
import json
import os
import random
import re
import sys
import time

import httpx
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages import ROOT, load_hl, locate  # noqa: E402

ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/decisions"
CACHE = os.path.join(ROOT, "raw_batches", "math-aa-hl", "_decisions.json")
SUBJ = next(s for s in json.load(open(os.path.join(ROOT, "data", "subjects.json"), encoding="utf-8")) if s["id"] == "math-aa")
CRITERIA = {s["code"]: f"{t['name']}: {s['code']} {s['name']} ({s['level']})" for t in SUBJ["topics"] for s in t["subtopics"]}
SEM = asyncio.Semaphore(25)


def load_sl():
    out = []
    folder = os.path.join(ROOT, "compiled_batches")
    for name in sorted(os.listdir(folder)):
        if name.endswith(".json"):
            out += json.load(open(os.path.join(folder, name), encoding="utf-8"))
    return out


def question_text(p):
    parts = "\n".join(f"{x['label']} [{x['marks']} marks] {x['promptLatex']}" for x in p.get("parts") or [])
    return f"[{p['marks']} marks]\n{p['statementLatex']}\n{parts}"


def solution_text(p):
    steps = "\n".join(f"{s.get('part', '')} {s['title']} {s.get('marks', '')}: {s['contentLatex']}" for s in p["steps"])
    return f"{steps}\nFINAL: {p.get('finalAnswerLatex', '')}"


def words(p):
    return set(re.findall(r"[a-z]{3,}|\d+(?:\.\d+)?", question_text(p).lower()))


def image(raw):
    return {"type": "image", "data": base64.b64encode(raw).decode("ascii"), "mime_type": "image/png"}


def render(path, pages, dpi=100):
    with pymupdf.open(path) as doc:
        return [image(doc[i].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY).tobytes("png")) for i in pages]


async def decide(client, inputs, questions):
    payload = {"model": "gemini-decision-2", "input": inputs, "questions": questions}
    headers = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
    async with SEM:
        for attempt in range(7):
            try:
                r = await client.post(ENDPOINT, json=payload, headers=headers, timeout=90)
            except httpx.TransportError:
                await asyncio.sleep(1.5 * 1.7 ** attempt)
                continue
            if r.status_code == 200:
                body = r.json()
                return body["answers"], body["usage"]["total_input_tokens"]
            if r.status_code not in (429, 500, 502, 503, 504):
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
            await asyncio.sleep(1.5 * 1.7 ** attempt)
    raise RuntimeError("Decisions API kept failing")


async def classify(client, p):
    inputs = [{"type": "text", "text": f"IB Math AA HL exam question.\n{question_text(p)}\n\nSOLUTION:\n{solution_text(p)}"}]
    for rel in (p.get("diagramImages") or [])[:1]:
        inputs.append(image(open(os.path.join(ROOT, rel), "rb").read()))
    ans, tokens = await decide(client, inputs, {
        "subtopic": {"type": "choice", "criteria": CRITERIA,
                     "instructions": "Which single IB Math AA (2021+) subtopic does this question mainly test?"},
        "level": {"type": "choice", "instructions": "Under the 2021+ IB Math AA guide, what does solving every part of this question need?",
                  "criteria": {"SL": "Solvable in full with Math AA SL content alone.",
                               "HL": "At least one part needs content that is only in Math AA HL (AHL)."}},
        "in_syllabus": {"type": "noul", "instructions": "Is everything needed for this question still in the 2021+ IB Math AA syllabus (SL or HL)?"},
    })
    top = sorted(ans["subtopic"]["probabilities"].items(), key=lambda kv: -kv[1])[:4]
    return {"subtopic": top[0][0], "conf": round(top[0][1], 4), "top": [[k, round(v, 3)] for k, v in top],
            "level": ans["level"]["choice"], "levelConf": round(ans["level"]["confidence"], 4),
            "inSyllabus": round(ans["in_syllabus"]["noul"], 4), "tokens": tokens}


async def twin(client, p, sl):
    mine = words(p)
    pool = [q for q in sl if (q.get("year"), q.get("session")) == (p["year"], p["session"])]
    ranked = sorted(((len(mine & words(q)) / max(1, len(mine | words(q))), q) for q in pool), key=lambda x: -x[0])[:2]
    best, tokens = {"id": None, "same": 0.0, "extends": 0.0}, 0
    for score, q in ranked:
        if score < 0.2:
            continue
        ans, used = await decide(client, [{"type": "text", "text": f"QUESTION A (HL paper):\n{question_text(p)}\n\nQUESTION B (SL paper):\n{question_text(q)}"}], {
            "same": {"type": "noul", "instructions": "Are A and B the same exam question (same context, same given values, same tasks in every part), ignoring formatting and small wording differences?"},
            "extends": {"type": "noul", "instructions": "Do A and B share the same context and given values, but one has extra or different parts?"},
        })
        tokens += used
        if ans["same"]["noul"] >= best["same"]:
            best = {"id": q["id"], "same": round(ans["same"]["noul"], 4), "extends": round(ans["extends"]["noul"], 4),
                    "overlap": round(score, 3), "marks": [p["marks"], q["marks"]]}
    return {**best, "tokens": tokens}


async def audit(client, p, where):
    exam, exam_pages, ms, ms_pages = where
    inputs = [{"type": "text", "text": f"Compiled question {p['qnum']}:\n{question_text(p)}\n\nHas figure attached: {bool(p.get('diagramImages'))}\n\nOfficial exam page(s) follow; look only at question {p['qnum']}."}]
    inputs += await asyncio.to_thread(render, exam, exam_pages[:4])
    q, t1 = await decide(client, inputs, {
        "faithful": {"type": "noul", "instructions": f"Does the compiled text match official question {p['qnum']} exactly in its maths: every number, sign, exponent, function, domain, part and mark allocation, with nothing missing?"},
        "figure": {"type": "noul", "instructions": f"Does official question {p['qnum']} include a printed graph, diagram or figure (not a blank answer box or a table)?"},
    })
    s, t2 = {"solution": {"noul": None}}, 0
    if ms_pages:
        inputs = [{"type": "text", "text": f"Compiled question {p['qnum']}:\n{question_text(p)}\n\nCompiled solution:\n{solution_text(p)}\n\nOfficial markscheme page(s) follow; look only at question {p['qnum']}."}]
        inputs += await asyncio.to_thread(render, ms, ms_pages[:12])
        s, t2 = await decide(client, inputs, {
            "solution": {"type": "noul", "instructions": f"Do the compiled solution's final answers and key results for every part agree with the official markscheme for question {p['qnum']} (any valid method shown there is fine)?"}})
    return {"faithful": round(q["faithful"]["noul"], 4), "figure": round(q["figure"]["noul"], 4),
            "solution": s["solution"]["noul"] and round(s["solution"]["noul"], 4), "tokens": t1 + t2}


def corrupt(p, rng):
    """Change one number in the question and one in the final answer."""
    p = copy.deepcopy(p)

    def bump(text):
        hits = list(re.finditer(r"(?<![\d.])[2-9](?![\d.])", text))
        if not hits:
            return text
        m = rng.choice(hits)
        return text[:m.start()] + str(int(m.group()) % 9 + 1) + text[m.end():]
    if p["parts"]:
        part = rng.choice(p["parts"])
        part["promptLatex"], before = bump(part["promptLatex"]), part["promptLatex"]
        if part["promptLatex"] == before:
            p["statementLatex"] = bump(p["statementLatex"])
    else:
        p["statementLatex"] = bump(p["statementLatex"])
    p["finalAnswerLatex"] = bump(p["finalAnswerLatex"])
    if p["steps"]:
        p["steps"][-1]["contentLatex"] = bump(p["steps"][-1]["contentLatex"])
    return p


async def main(passes):
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    hl, sl = load_hl(), load_sl()
    where = locate(hl)
    rng = random.Random(7)
    async with httpx.AsyncClient(limits=httpx.Limits(max_connections=30)) as client:
        for name in passes:
            done = cache.setdefault(name, {})
            jobs = []
            for p in hl:
                if p["id"] in done:
                    continue
                if name == "classify" and "syllabus" not in p:
                    jobs.append((p["id"], classify(client, p)))
                elif name == "twins" and p["paper"] != "P3":
                    jobs.append((p["id"], twin(client, p, sl)))
                elif name == "audit":
                    jobs.append((p["id"], audit(client, p, where[p["id"]])))
            if name == "control" and not done:
                jobs = [(p["id"], audit(client, corrupt(p, rng), where[p["id"]])) for p in rng.sample(hl, 40)]
            t0 = time.time()

            async def run(pid, job):
                done[pid] = await job
            results = await asyncio.gather(*(run(*j) for j in jobs), return_exceptions=True)
            with open(CACHE, "w", encoding="utf-8", newline="\n") as f:
                json.dump(cache, f, ensure_ascii=False, indent=1, sort_keys=True)
            errors = [str(e) or type(e).__name__ for e in results if isinstance(e, Exception)]
            tokens = sum(v["tokens"] for v in done.values())
            print(f"{name}: ran {len(jobs)}, cached {len(done)}, errors {len(errors)} {errors[:2]}, "
                  f"{tokens:,} tokens (~${tokens * 0.10 / 1e6:.2f}), {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or ["classify", "twins", "audit", "control"]))
