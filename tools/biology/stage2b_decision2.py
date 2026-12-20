#!/usr/bin/env python3
"""Stage 2B for IB Biology: Multimodal classification, diagram crop QC, 2025 Theme A-D matching,
and vision/model routing using Gemini Decision 2 (zero output tokens)."""
import asyncio
import base64
import glob
import json
import os
import time
import winreg
import httpx

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "biology")
ARCH = json.load(open(os.path.join(ROOT, "tools", "biology", "archetypes.json"), encoding="utf-8"))
SUBJECTS = json.load(open(os.path.join(ROOT, "data", "subjects.json"), encoding="utf-8"))
BIO = next(s for s in SUBJECTS if s["id"] == "biology")

META_PATH = os.path.join(RAW_DIR, "_decision2_meta.json")
DIAG_PATH = os.path.join(RAW_DIR, "_diagram_qc.json")
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/decisions"


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment")
        key = winreg.QueryValueEx(k, "GEMINI_API_KEY")[0]
    return key


SUBS_2016_SL, SUBS_2016_HL = {}, {}
SUBS_2025_SL, SUBS_2025_HL = {}, {}
SUB_TO_TOPIC = {}

for top in BIO["topics"]:
    tnum = int(top["topic"])
    tname = top["name"]
    for s in top["subtopics"]:
        code = s["code"]
        desc = f"{tname}: {s['name']}"
        SUB_TO_TOPIC[code] = tnum
        if tnum <= 11:
            if s["level"] == "SL":
                SUBS_2016_SL[code] = desc
            SUBS_2016_HL[code] = desc
        elif tnum >= 13:
            if s["level"] == "SL":
                SUBS_2025_SL[code] = desc
            SUBS_2025_HL[code] = desc

SUBS_2025_MATCH = dict(SUBS_2025_HL)
SUBS_2025_MATCH["NONE"] = "Not covered in the 2025 IB Biology syllabus (e.g. retired Option material)"


def b64_img(rel_path):
    fp = os.path.join(ROOT, rel_path)
    if not os.path.isfile(fp):
        return None
    with open(fp, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


async def call_d2(client, sem, api_key, payload, retries=8):
    async with sem:
        r = None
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
                    await asyncio.sleep(min(35.0, 2.0 * (1.7 ** attempt)))
                    continue
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
            except (httpx.TimeoutException, httpx.ConnectError, httpx.ReadError):
                await asyncio.sleep(min(20.0, 2.0 * (1.7 ** attempt)))
        raise RuntimeError(f"Max retries exceeded (last status={r.status_code if r is not None else 'net'})")


def load_all_raw():
    items = []
    for fp in sorted(glob.glob(os.path.join(RAW_DIR, "[a-z]*.json"))):
        batch = os.path.basename(fp)[:-5]
        for it in json.load(open(fp, encoding="utf-8")):
            it["_batch"] = batch
            items.append(it)
    return items


async def classify_question(client, sem, api_key, it):
    syl, lvl, paper, opt = it["syllabus"], it["level"], it["paper"], it.get("option")
    txt = f"IB Biology {lvl} ({syl} syllabus) {paper} Q{it['qnum']}\n\nQUESTION:\n{it['questionText'][:3500]}"
    if it.get("markschemeText"):
        txt += f"\n\nMARKSCHEME:\n{it['markschemeText'][:2000]}"
    inp = [{"type": "text", "text": txt}]
    # Attach 1 image if question has diagrams or short/mangled text; otherwise text-only saves ~60% Decision-2 tokens too!
    if it.get("hasDiagram") or len(it["questionText"]) < 120:
        for img in (it.get("questionRefImages") or [])[:1]:
            b = b64_img(img)
            if b:
                inp.append({"type": "image", "data": b, "mime_type": "image/png"})

    questions = {
        "difficulty": {
            "type": "choice",
            "instructions": "Rate the IB Biology exam difficulty of this question.",
            "criteria": {
                "Easy": "Direct recall, simple identification, or straightforward 1-step interpretation.",
                "Medium": "Standard explanation, data/graph analysis, or application of core biological concepts.",
                "Hard": "Complex multi-part reasoning, tricky HL mechanism, extended essay, pedigree/dihybrid/cladogram deduction, or unfamiliar experimental data.",
            },
        },
        "needs_vision_compiler": {
            "type": "noul",
            "instructions": "Does compiling this question accurately require inspecting the PDF page image (e.g., because of a micrograph, graph, table, pedigree, cladogram, diagram labels, or mangled symbols/options)?",
        },
    }

    fixed_sub = f"Opt {opt}" if (paper == "P3" and opt) else None
    if not fixed_sub:
        crit = (SUBS_2016_HL if lvl == "HL" else SUBS_2016_SL) if syl == "2016" else (SUBS_2025_HL if lvl == "HL" else SUBS_2025_SL)
        questions["subtopic"] = {
            "type": "choice",
            "instructions": f"Which single primary IB Biology ({syl} syllabus, {lvl}) subtopic does this question mainly test?",
            "criteria": crit,
        }
    if syl == "2016":
        questions["match_2025"] = {
            "type": "choice",
            "instructions": "Which 2025 IB Biology syllabus subtopic (A1.1-D4.3) best corresponds to this 2016-syllabus question? Choose NONE only if retired from 2025 syllabus.",
            "criteria": SUBS_2025_MATCH,
        }

    resp = await call_d2(client, sem, api_key, {"model": "gemini-decision-2", "input": inp, "questions": questions})
    ans = resp["answers"]
    sub = fixed_sub if fixed_sub else ans["subtopic"]["choice"]
    sub_conf = 1.0 if fixed_sub else ans["subtopic"]["confidence"]
    archs = ARCH[sub]
    if len(archs) == 1:
        archetype, arch_conf = archs[0], 1.0
    else:
        arch_resp = await call_d2(
            client, sem, api_key,
            {
                "model": "gemini-decision-2",
                "input": [{"type": "text", "text": txt}],
                "questions": {
                    "archetype": {
                        "type": "choice",
                        "instructions": f"Choose the single best canonical archetype within IB Biology subtopic {sub}.",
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
        "needsVision": bool(it.get("hasDiagram")) or (ans["needs_vision_compiler"]["noul"] >= 0.40),
        "needsVisionProb": round(ans["needs_vision_compiler"]["noul"], 4),
        "tokens": resp.get("usage", {}).get("total_input_tokens", 0),
    }
    if syl == "2016":
        m25 = ans["match_2025"]
        out["match2025"] = m25["choice"]
        out["match2025Conf"] = round(m25["confidence"], 4)
    return out


async def qc_diagram(client, sem, api_key, img_rel, qtext):
    b = b64_img(img_rel)
    if not b:
        return img_rel, {"keep": False, "keepProb": 0.0, "tokens": 0}
    payload = {
        "model": "gemini-decision-2",
        "input": [
            {"type": "text", "text": f"This cropped image was extracted from an IB Biology exam question:\n{qtext[:1000]}\nShould this crop be shown to students?"},
            {"type": "image", "data": b, "mime_type": "image/png"},
        ],
        "questions": {
            "keep": {
                "type": "noul",
                "instructions": "Is this a useful biological diagram, micrograph, graph, cladogram, pedigree, anatomical drawing, or visual figure needed to answer the question? Answer NO if it is blank space, dotted answer lines, an empty box, page header/barcode, or plain text with no visual figure.",
            }
        },
    }
    resp = await call_d2(client, sem, api_key, payload)
    ans = resp["answers"]
    return img_rel, {
        "keep": ans["keep"]["noul"] >= 0.45,
        "keepProb": round(ans["keep"]["noul"], 4),
        "tokens": resp.get("usage", {}).get("total_input_tokens", 0),
    }


async def main_async():
    api_key = get_api_key()
    items = load_all_raw()
    print(f"Loaded {len(items)} raw Biology items")
    meta = json.load(open(META_PATH, encoding="utf-8")) if os.path.exists(META_PATH) else {}
    diag_qc = json.load(open(DIAG_PATH, encoding="utf-8")) if os.path.exists(DIAG_PATH) else {}

    sem = asyncio.Semaphore(15)
    t0 = time.time()
    async with httpx.AsyncClient() as client:
        todo_q = [it for it in items if it["id"] not in meta]
        print(f"Pass 1 (Decision 2 classification + 2025 matching): {len(todo_q)} to run ({len(meta)} cached)")
        for start in range(0, len(todo_q), 100):
            chunk = todo_q[start : start + 100]
            results = await asyncio.gather(*(classify_question(client, sem, api_key, it) for it in chunk))
            for r in results:
                meta[r["id"]] = r
            with open(META_PATH, "w", encoding="utf-8") as f:
                json.dump(meta, f, ensure_ascii=False, indent=1)
            print(f"  classified {min(start + 100, len(todo_q))}/{len(todo_q)} ({time.time() - t0:.1f}s)")

        diag_jobs = [(im, it["questionText"]) for it in items for im in (it.get("diagramImages") or []) if im not in diag_qc]
        print(f"Pass 2 (Decision 2 diagram QC): {len(diag_jobs)} crops ({len(diag_qc)} cached)")
        for start in range(0, len(diag_jobs), 100):
            chunk = diag_jobs[start : start + 100]
            results = await asyncio.gather(*(qc_diagram(client, sem, api_key, im, qt) for im, qt in chunk))
            for im, r in results:
                diag_qc[im] = r
            with open(DIAG_PATH, "w", encoding="utf-8") as f:
                json.dump(diag_qc, f, ensure_ascii=False, indent=1)
            print(f"  QC'd {min(start + 100, len(diag_jobs))}/{len(diag_jobs)} ({time.time() - t0:.1f}s)")

    toks = sum(v.get("tokens", 0) for v in meta.values()) + sum(v.get("tokens", 0) for v in diag_qc.values())
    kept_d = sum(1 for v in diag_qc.values() if v.get("keep"))
    vis_n = sum(1 for v in meta.values() if v.get("needsVision"))
    print(f"\nDONE in {time.time() - t0:.1f}s | {len(meta)} Qs (needsVision={vis_n}) | diagrams {kept_d}/{len(diag_qc)} kept | Decision-2 tokens={toks:,} (~${toks * 0.10 / 1e6:.3f})")


if __name__ == "__main__":
    asyncio.run(main_async())
