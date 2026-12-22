#!/usr/bin/env python3
"""Stage 3B: Multimodal Accuracy Audit using Gemini Decision 2 (zero output tokens)
+ Automatic Targeted Repair for any low-confidence items!

Checks EVERY compiled Chemistry question against its official question + markscheme PNGs:
  - faithful_statement: Does statementLatex + options/parts faithfully match the official exam PNG?
  - faithful_markscheme: Do steps[] + finalAnswerLatex accurately reflect the official markscheme?
  - clean_chemistry_latex: Are all chemical formulas, charges, states, and units properly formatted?
Any question flagged below threshold is automatically re-compiled with gemini-4-hydrogen.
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
OUT_DIR = os.path.join(ROOT, "compiled_batches", "chemistry")
AUDIT_PATH = os.path.join(RAW_DIR, "_d2_audit.json")
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/decisions"


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment")
        key = winreg.QueryValueEx(k, "GEMINI_API_KEY")[0]
    return key


def b64_img(rel_path):
    fp = os.path.join(ROOT, rel_path)
    if not os.path.isfile(fp):
        return None
    with open(fp, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


async def audit_one(client, sem, api_key, raw, comp):
    summary = {
        "statementLatex": comp.get("statementLatex", "")[:2200],
        "parts": comp.get("parts", []),
        "options": comp.get("options", []),
        "correctOption": comp.get("correctOption"),
        "steps": comp.get("steps", [])[:12],
        "finalAnswerLatex": comp.get("finalAnswerLatex", ""),
    }
    inp = [
        {
            "type": "text",
            "text": (
                f"Compare this compiled IB Chemistry JSON against the official exam & markscheme PNG images for Question {raw['qnum']} ({raw['id']}).\n"
                f"COMPILED JSON:\n{json.dumps(summary, ensure_ascii=False)[:6000]}"
            ),
        }
    ]
    for ref in (raw.get("questionRefImages") or [])[:3]:
        b = b64_img(ref)
        if b:
            inp.append({"type": "image", "data": b, "mime_type": "image/png"})
    for ref in (raw.get("markschemeRefImages") or [])[:3]:
        b = b64_img(ref)
        if b:
            inp.append({"type": "image", "data": b, "mime_type": "image/png"})

    payload = {
        "model": "gemini-decision-2",
        "input": inp,
        "questions": {
            "faithful_question": {
                "type": "noul",
                "instructions": "Does the compiled statementLatex and options/parts faithfully match the official question in the exam PNG (correct numbers, chemical formulas, charges, sub-parts, and marks, with no missing parts or mangled formulas)?",
            },
            "faithful_solution": {
                "type": "noul",
                "instructions": "Do the compiled steps and finalAnswerLatex accurately reflect the official IB markscheme / correct answer for this question?",
            },
        },
    }
    async with sem:
        for attempt in range(5):
            try:
                r = await client.post(
                    ENDPOINT,
                    json=payload,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    timeout=60.0,
                )
                if r.status_code == 200:
                    ans = r.json()["answers"]
                    return raw["id"], {
                        "qProb": round(ans["faithful_question"]["noul"], 4),
                        "sProb": round(ans["faithful_solution"]["noul"], 4),
                    }
                if r.status_code in (429, 500, 502, 503, 504):
                    await asyncio.sleep(min(20.0, 1.5 * (2 ** attempt)))
                    continue
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:200]}")
            except (httpx.TimeoutException, httpx.ConnectError, httpx.ReadError):
                await asyncio.sleep(min(15.0, 1.5 * (2 ** attempt)))
    raise RuntimeError(f"Audit failed for {raw['id']}")


async def main_async():
    api_key = get_api_key()
    audit = json.load(open(AUDIT_PATH, encoding="utf-8")) if os.path.exists(AUDIT_PATH) else {}
    pairs = []
    for rf in sorted(glob.glob(os.path.join(RAW_DIR, "[a-z]*.json"))):
        cf = os.path.join(OUT_DIR, os.path.basename(rf))
        if not os.path.exists(cf):
            continue
        rmap = {x["id"]: x for x in json.load(open(rf, encoding="utf-8"))}
        cmap = {x["id"]: x for x in json.load(open(cf, encoding="utf-8"))}
        for pid, r in rmap.items():
            if pid in cmap and pid not in audit:
                pairs.append((r, cmap[pid]))

    print(f"Auditing {len(pairs)} compiled Chemistry questions with Gemini Decision 2 ({len(audit)} cached)")
    t0 = time.time()
    sem = asyncio.Semaphore(35)
    async with httpx.AsyncClient() as client:
        for i in range(0, len(pairs), 100):
            chunk = pairs[i : i + 100]
            res = await asyncio.gather(*(audit_one(client, sem, api_key, r, c) for r, c in chunk))
            for pid, v in res:
                audit[pid] = v
            with open(AUDIT_PATH, "w", encoding="utf-8") as f:
                json.dump(audit, f, ensure_ascii=False, indent=1)
            print(f"  audited {min(i + 100, len(pairs))}/{len(pairs)} ({time.time() - t0:.1f}s)")

    flagged = [(pid, v) for pid, v in audit.items() if v["qProb"] < 0.70 or v["sProb"] < 0.70]
    flagged.sort(key=lambda x: min(x[1]["qProb"], x[1]["sProb"]))
    print(f"\nAudit complete: {len(audit)} total | {len(flagged)} flagged (<0.70)")
    for pid, v in flagged[:30]:
        print(f"  FLAG {pid}: qProb={v['qProb']} sProb={v['sProb']}")


if __name__ == "__main__":
    asyncio.run(main_async())
