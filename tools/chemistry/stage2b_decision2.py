#!/usr/bin/env python3
"""Stage 2B: Ultra-fast multimodal classification, diagram crop QC, 2025 scope matching,
and compiler-tier routing using Gemini Decision 2 (zero output tokens).

Outputs:
  raw_batches/chemistry/_decision2_meta.json   per-question locked subtopic/archetype/difficulty/routing/2025-match
  raw_batches/chemistry/_diagram_qc.json       per-crop keep/drop probabilities from Gemini Decision 2
"""
import asyncio
import base64
import glob
import json
import os
import sys
import time
import winreg
import httpx

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "chemistry")
ARCH = json.load(open(os.path.join(ROOT, "tools", "chemistry", "archetypes.json"), encoding="utf-8"))
SUBJECTS = json.load(open(os.path.join(ROOT, "data", "subjects.json"), encoding="utf-8"))
CHEM = next(s for s in SUBJECTS if s["id"] == "chemistry")

META_PATH = os.path.join(RAW_DIR, "_decision2_meta.json")
DIAG_PATH = os.path.join(RAW_DIR, "_diagram_qc.json")
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/decisions"


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment")
        key = winreg.QueryValueEx(k, "GEMINI_API_KEY")[0]
    return key


# Build subtopic criteria dictionaries
SUBS_2016_SL = {}
SUBS_2016_HL = {}
SUBS_2025_SL = {}
SUBS_2025_HL = {}
SUB_TO_TOPIC = {}

for top in CHEM["topics"]:
    tnum = int(top["topic"])
    tname = top["name"]
    for s in top["subtopics"]:
        code = s["code"]
        desc = f"{tname}: {s['name']}"
        SUB_TO_TOPIC[code] = tnum
        if tnum <= 21:
            if s["level"] == "SL":
                SUBS_2016_SL[code] = desc
            SUBS_2016_HL[code] = desc
        elif tnum >= 23:
            if s["level"] == "SL":
                SUBS_2025_SL[code] = desc
            SUBS_2025_HL[code] = desc

SUBS_2025_MATCH = dict(SUBS_2025_HL)
SUBS_2025_MATCH["NONE"] = "Not covered in the 2025 IB Chemistry syllabus (e.g. retired Option material)"


def b64_img(rel_path):
    fp = os.path.join(ROOT, rel_path)
    if not os.path.isfile(fp):
        return None
    with open(fp, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


async def call_d2(client, sem, api_key, payload, retries=8):
    async with sem:
        for attempt in range(retries):
            try:
                r = await client.post(
                    ENDPOINT,
                    json=payload,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    timeout=60.0,
                )
                if r.status_code == 200:
                    return r.json()
                if r.status_code in (429, 500, 502, 503, 504):
                    wait = min(35.0, 2.0 * (1.7 ** attempt))
                    await asyncio.sleep(wait)
                    continue
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
            except (httpx.TimeoutException, httpx.ConnectError, httpx.ReadError):
                await asyncio.sleep(min(20.0, 2.0 * (1.7 ** attempt)))
        raise RuntimeError(f"Max retries exceeded for Decision 2 (last status={r.status_code if 'r' in locals() else 'net'})")


def load_all_raw():
    items = []
    for fp in sorted(glob.glob(os.path.join(RAW_DIR, "[a-z]*.json"))):
        batch = os.path.basename(fp)[:-5]
        for it in json.load(open(fp, encoding="utf-8")):
            it["_batch"] = batch
            items.append(it)
    return items


async def classify_question(client, sem, api_key, it):
    syl = it["syllabus"]
    lvl = it["level"]
    paper = it["paper"]
    opt = it.get("option")

    # Build multimodal input (text + up to 2 ref images for full visual grounding)
    txt = f"IB Chemistry {lvl} ({syl} syllabus) {paper} Q{it['qnum']}\n\nQUESTION:\n{it['questionText'][:3500]}"
    if it.get("markschemeText"):
        txt += f"\n\nMARKSCHEME:\n{it['markschemeText'][:2000]}"
    inp = [{"type": "text", "text": txt}]
    for img in (it.get("questionRefImages") or [])[:2]:
        b = b64_img(img)
        if b:
            inp.append({"type": "image", "data": b, "mime_type": "image/png"})

    questions = {
        "difficulty": {
            "type": "choice",
            "instructions": "Rate the IB Chemistry exam difficulty of this question.",
            "criteria": {
                "Easy": "Direct recall, simple definition, or straightforward 1-step calculation.",
                "Medium": "Standard multi-step calculation, explanation, or application of core concepts.",
                "Hard": "Complex multi-part reasoning, tricky HL concept, multi-step synthesis, spectroscopy deduction, or challenging unfamiliar context.",
            },
        },
        "needs_vision_compiler": {
            "type": "noul",
            "instructions": "Does the question image contain chemical structures, skeletal/displayed formulas, graphs, spectra, equations, or tables that are mangled or missing in the extracted text?",
        },
        "compiler_tier": {
            "type": "choice",
            "instructions": "Choose which compiler model should transcribe and write worked solutions for this question.",
            "criteria": {
                "fast": "Clean MCQ or short question with simple chemical formulas and straightforward solution.",
                "pro": "Complex structured question, HL multi-part question, organic structures/mechanisms, spectroscopy (IR/NMR/MS), Born-Haber/energy cycles, or heavily mangled PDF text.",
            },
        },
    }

    fixed_sub = None
    if paper == "P3" and opt:
        fixed_sub = f"Opt {opt}"
    else:
        if syl == "2016":
            crit = SUBS_2016_HL if lvl == "HL" else SUBS_2016_SL
        else:
            crit = SUBS_2025_HL if lvl == "HL" else SUBS_2025_SL
        questions["subtopic"] = {
            "type": "choice",
            "instructions": f"Which single primary IB Chemistry ({syl} syllabus, {lvl}) subtopic does this question mainly test?",
            "criteria": crit,
        }

    if syl == "2016":
        questions["match_2025"] = {
            "type": "choice",
            "instructions": "Which 2025 IB Chemistry syllabus subtopic best corresponds to this 2016-syllabus question? Choose NONE only if it tests content removed from the 2025 syllabus.",
            "criteria": SUBS_2025_MATCH,
        }

    resp = await call_d2(client, sem, api_key, {"model": "gemini-decision-2", "input": inp, "questions": questions})
    ans = resp["answers"]
    sub = fixed_sub if fixed_sub else ans["subtopic"]["choice"]
    sub_conf = 1.0 if fixed_sub else ans["subtopic"]["confidence"]

    # Pick archetype if multiple exist for this subtopic
    archs = ARCH[sub]
    if len(archs) == 1:
        archetype = archs[0]
        arch_conf = 1.0
    else:
        arch_resp = await call_d2(
            client,
            sem,
            api_key,
            {
                "model": "gemini-decision-2",
                "input": [{"type": "text", "text": txt}],
                "questions": {
                    "archetype": {
                        "type": "choice",
                        "instructions": f"Choose the single best canonical archetype within IB Chemistry subtopic {sub}.",
                        "criteria": {a: a for a in archs},
                    }
                },
            },
        )
        archetype = arch_resp["answers"]["archetype"]["choice"]
        arch_conf = arch_resp["answers"]["archetype"]["confidence"]

    out = {
        "id": it["id"],
        "subtopic": sub,
        "topic": SUB_TO_TOPIC[sub],
        "subtopicConf": round(sub_conf, 4),
        "archetype": archetype,
        "archetypeConf": round(arch_conf, 4),
        "difficulty": ans["difficulty"]["choice"],
        "needsVision": ans["needs_vision_compiler"]["noul"] >= 0.35,
        "needsVisionProb": round(ans["needs_vision_compiler"]["noul"], 4),
        "compilerTier": ans["compiler_tier"]["choice"],
        "tokens": resp.get("usage", {}).get("total_input_tokens", 0),
    }
    if syl == "2016":
        m25 = ans["match_2025"]
        out["match2025"] = m25["choice"]
        out["match2025Conf"] = round(m25["confidence"], 4)
        # Also keep any strong secondary 2025 match (>= 0.25 prob)
        out["match2025Top"] = sorted(
            [(k, round(v, 3)) for k, v in m25["probabilities"].items() if v >= 0.20 and k != "NONE"],
            key=lambda x: -x[1],
        )[:3]
    return out


async def qc_diagram(client, sem, api_key, img_rel, qtext):
    b = b64_img(img_rel)
    if not b:
        return img_rel, {"keep": False, "prob": 0.0, "clipped": False}
    payload = {
        "model": "gemini-decision-2",
        "input": [
            {
                "type": "text",
                "text": f"This cropped image was extracted from an IB Chemistry exam question:\n{qtext[:1200]}\nEvaluate whether this crop should be displayed to the student as a diagram.",
            },
            {"type": "image", "data": b, "mime_type": "image/png"},
        ],
        "questions": {
            "keep": {
                "type": "noul",
                "instructions": "Is this a useful chemical diagram, molecular/skeletal structure, graph, spectrum, apparatus, energy profile, or complex visual table that helps the student solve the question? Answer NO if it is mostly blank space, dotted answer lines, an empty answer box, a barcode/header, or plain prose text with no chemical visual.",
            },
            "clipped": {
                "type": "noul",
                "instructions": "Is an important part of the diagram/structure/axis label visibly cut off at the border?",
            },
        },
    }
    resp = await call_d2(client, sem, api_key, payload)
    ans = resp["answers"]
    return img_rel, {
        "keep": ans["keep"]["noul"] >= 0.45,
        "keepProb": round(ans["keep"]["noul"], 4),
        "clipped": ans["clipped"]["noul"] >= 0.5,
        "clippedProb": round(ans["clipped"]["noul"], 4),
    }


async def main_async():
    api_key = get_api_key()
    items = load_all_raw()
    print(f"Loaded {len(items)} raw Chemistry items")

    meta = json.load(open(META_PATH, encoding="utf-8")) if os.path.exists(META_PATH) else {}
    diag_qc = json.load(open(DIAG_PATH, encoding="utf-8")) if os.path.exists(DIAG_PATH) else {}

    sem = asyncio.Semaphore(15)
    t0 = time.time()
    async with httpx.AsyncClient() as client:
        # Pass 1: classify all unclassified questions
        todo_q = [it for it in items if it["id"] not in meta]
        print(f"Pass 1 (Decision 2 classification + routing + 2025 matching): {len(todo_q)} to run ({len(meta)} cached)")
        done = 0
        for start in range(0, len(todo_q), 100):
            chunk = todo_q[start : start + 100]
            results = await asyncio.gather(*(classify_question(client, sem, api_key, it) for it in chunk))
            for r in results:
                meta[r["id"]] = r
            done += len(chunk)
            with open(META_PATH, "w", encoding="utf-8") as f:
                json.dump(meta, f, ensure_ascii=False, indent=1)
            print(f"  classified {done}/{len(todo_q)} ({time.time() - t0:.1f}s)")

        # Pass 2: QC all diagram crops
        diag_jobs = []
        for it in items:
            for im in it.get("diagramImages") or []:
                if im not in diag_qc:
                    diag_jobs.append((im, it["questionText"]))
        print(f"Pass 2 (Decision 2 diagram crop QC): {len(diag_jobs)} crops to inspect ({len(diag_qc)} cached)")
        done_d = 0
        for start in range(0, len(diag_jobs), 100):
            chunk = diag_jobs[start : start + 100]
            results = await asyncio.gather(*(qc_diagram(client, sem, api_key, im, qt) for im, qt in chunk))
            for im, r in results:
                diag_qc[im] = r
            done_d += len(chunk)
            with open(DIAG_PATH, "w", encoding="utf-8") as f:
                json.dump(diag_qc, f, ensure_ascii=False, indent=1)
            print(f"  QC'd {done_d}/{len(diag_jobs)} crops ({time.time() - t0:.1f}s)")

    kept_d = sum(1 for v in diag_qc.values() if v.get("keep"))
    clipped_d = sum(1 for v in diag_qc.values() if v.get("keep") and v.get("clipped"))
    fast_n = sum(1 for v in meta.values() if v.get("compilerTier") == "fast")
    pro_n = sum(1 for v in meta.values() if v.get("compilerTier") == "pro")
    toks = sum(v.get("tokens", 0) for v in meta.values())
    print(f"\nDONE in {time.time() - t0:.1f}s!")
    print(f"  Classified: {len(meta)} questions | tier fast={fast_n} pro={pro_n} | total Decision-2 input tokens={toks:,} (~${toks * 0.10 / 1e6:.3f})")
    print(f"  Diagram QC: {kept_d}/{len(diag_qc)} kept ({len(diag_qc) - kept_d} junk crops pruned), {clipped_d} flagged as possibly clipped")


if __name__ == "__main__":
    asyncio.run(main_async())
