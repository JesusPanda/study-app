#!/usr/bin/env python3
"""Stage 3 Multimodal Compiler for IB Chemistry SL & HL via Gemini API + Decision-2 Routing.

Uses:
  - Decision-2 pre-computed subtopic, archetype, difficulty, cleaned diagramImages, and model tier
  - gemini-3.8-flash for fast/clean MCQs & straightforward items
  - gemini-4-hydrogen for complex structured/organic/spectroscopy/HL items and all retries
  - Per-question caching in raw_batches/chemistry/_cache/<id>.json (100% resumable)
  - Immediate schema + real KaTeX validation with automatic error-guided self-healing
"""
import argparse
import asyncio
import base64
import glob
import json
import os
import re
import subprocess
import sys
import time
import winreg
import httpx

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "chemistry")
OUT_DIR = os.path.join(ROOT, "compiled_batches", "chemistry")
CACHE_DIR = os.path.join(RAW_DIR, "_cache")
META_PATH = os.path.join(RAW_DIR, "_decision2_meta.json")
DIAG_PATH = os.path.join(RAW_DIR, "_diagram_qc.json")
KATEX = os.path.join(RAW_DIR, "_katex.min.js")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(CACHE_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(ROOT, "tools", "chemistry"))
from validate_batch import ARCH, subtopic_table, validate, balanced, PLACEHOLDER_RE, CTRL_RE, SMART_QUOTE_RE  # noqa: E402

SUBS = subtopic_table()
FAST_MODEL = "gemini-3.8-flash"
PRO_MODEL = "gemini-4-hydrogen"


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


def clean_str(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\ufffd]", "", s)
    s = s.replace("«", "(").replace("»", ")")
    s = s.replace("✓", "").replace("✔", "")
    s = s.replace("``", '"').replace("''", '"')
    # Fix KaTeX spacing-before-superscript error: \,^ -> \,{}^
    s = re.sub(r"(\\[,;!:])\s*\^", r"\1{}^", s)
    # Fix \ ^ -> \ {}^
    s = re.sub(r"\\\s+\^", r"\\ {}^", s)
    # Replace \ce{...} if model ever emits mhchem syntax (not loaded in KaTeX)
    if r"\ce{" in s:
        s = re.sub(r"\\ce\{([^{}]+)\}", lambda m: r"\text{" + m.group(1) + "}", s)
    return s


def deep_clean(obj):
    if isinstance(obj, str):
        return clean_str(obj)
    if isinstance(obj, list):
        return [deep_clean(x) for x in obj]
    if isinstance(obj, dict):
        return {k: deep_clean(v) for k, v in obj.items()}
    return obj


def enforce_contract(item, raw, d2, diag_qc):
    """Deterministically enforce verbatim fields, valid subtopic/archetype, and clean diagrams."""
    item = deep_clean(item)
    paper = raw["paper"]
    # Verbatim metadata from raw
    for k in ("id", "level", "syllabus", "year", "session", "paper", "tz", "qnum", "pdfFile", "pdfPage", "msFile"):
        item[k] = raw[k]
    item["subject"] = "chemistry"
    item["sourceType"] = "past-paper"
    item["source"] = raw["source"]
    item["msAvailable"] = True
    item["calculator"] = paper != "P1"
    item["section"] = raw["section"] if paper == "P3" else ("A" if paper in ("P1", "P1A", "P1B") else "B")

    # Remove raw-only keys if present
    for k in ("questionText", "markschemeText", "questionRefImages", "markschemeRefImages", "alsoIn", "option"):
        item.pop(k, None)

    # Subtopic + topic + archetype enforcement
    sub = item.get("subtopic")
    valid_sub = sub in SUBS and SUBS[sub][2] == raw["syllabus"] and not (SUBS[sub][1] == "HL" and raw["level"] != "HL")
    if paper == "P3" and raw.get("option"):
        sub = f"Opt {raw['option']}"
        valid_sub = True
    elif paper == "P3" and not raw.get("option") and (not valid_sub or str(sub).startswith("Opt")):
        valid_sub = False
    if not valid_sub:
        sub = d2["subtopic"]
    item["subtopic"] = sub
    item["topic"] = SUBS[sub][0]
    if item.get("archetype") not in ARCH.get(sub, []):
        item["archetype"] = d2["archetype"] if d2["archetype"] in ARCH.get(sub, []) else ARCH[sub][0]

    # Secondary subtopics: filter to valid same-syllabus codes
    if "secondarySubtopics" in item:
        secs = [
            s for s in (item.get("secondarySubtopics") or [])
            if isinstance(s, str) and s in SUBS and SUBS[s][2] == raw["syllabus"] and s != sub
            and not (SUBS[s][1] == "HL" and raw["level"] != "HL")
        ]
        if secs:
            item["secondarySubtopics"] = list(dict.fromkeys(secs))
        else:
            item.pop("secondarySubtopics", None)

    if item.get("difficulty") not in ("Easy", "Medium", "Hard"):
        item["difficulty"] = d2.get("difficulty", "Medium")

    # Diagram images: keep only raw images that passed Decision-2 QC (and model didn't explicitly drop)
    raw_imgs = raw.get("diagramImages") or []
    d2_kept = [im for im in raw_imgs if diag_qc.get(im, {}).get("keep", True)]
    model_imgs = item.get("diagramImages")
    if isinstance(model_imgs, list):
        kept = [im for im in model_imgs if im in raw_imgs]
        # Prefer Decision-2 pruned list unless model kept a strict subset of d2_kept
        imgs = [im for im in kept if im in d2_kept] if d2_kept else []
        if not imgs and d2_kept and raw["paper"] in ("P1", "P1A"):
            # For MCQs where options live in diagram, don't accidentally drop a valid diagram
            if any("diagram" in str(o.get("textLatex", "")).lower() for o in (item.get("options") or [])):
                imgs = d2_kept
    else:
        imgs = d2_kept
    item["diagramImages"] = imgs
    item["hasDiagram"] = bool(imgs)

    # MCQ vs Structured enforcement
    if paper in ("P1", "P1A"):
        item["questionType"] = "mcq"
        item["marks"] = 1
        item["parts"] = []
        item["correctOption"] = raw["correctOption"]
        opts = item.get("options") or []
        if len(opts) == 4:
            for lbl, o in zip(["A", "B", "C", "D"], opts):
                o["label"] = lbl
    else:
        item["options"] = []
        item.pop("correctOption", None)
        parts = item.get("parts") or []
        for pt in parts:
            if isinstance(pt.get("marks"), (int, float)):
                pt["marks"] = max(1, int(round(pt["marks"])))
        total_m = sum(int(pt.get("marks") or 0) for pt in parts)
        if total_m > 0:
            item["marks"] = total_m
        if paper == "P1B":
            item["questionType"] = "data"
        elif paper == "P3" and not raw.get("option"):
            item["questionType"] = "data"
        else:
            item["questionType"] = "extended" if item.get("marks", 0) >= 10 else "short"

    # Steps hygiene
    steps = item.get("steps") or []
    for st in steps:
        st.setdefault("gdcTip", None)
        if not isinstance(st.get("marks"), list):
            st["marks"] = ["MP1"]
        if not st.get("title"):
            st["title"] = "Worked solution"
    item["steps"] = steps
    item["msNotes"] = item.get("msNotes") or ""
    item["finalAnswerLatex"] = item.get("finalAnswerLatex") or ""
    return item


def quick_item_errors(item, raw):
    """Fast per-item validation before batch-level KaTeX."""
    errs = []
    paper = raw["paper"]
    if not str(item.get("statementLatex", "")).strip():
        errs.append("empty statementLatex")
    if paper in ("P1", "P1A"):
        opts = item.get("options") or []
        if [o.get("label") for o in opts] != ["A", "B", "C", "D"] or any(not str(o.get("textLatex", "")).strip() for o in opts):
            errs.append("options must be 4 non-empty A-D entries")
        if not item.get("steps"):
            errs.append("MCQ needs at least 1 step")
    else:
        parts = item.get("parts") or []
        if not parts:
            errs.append("structured question needs non-empty parts[]")
        else:
            labels = [p.get("label") for p in parts]
            if len(labels) != len(set(labels)):
                errs.append(f"duplicate part labels {labels}")
            step_parts = {s.get("part") for s in item.get("steps") or []}
            uncovered = [l for l in labels if l not in step_parts]
            if uncovered:
                errs.append(f"missing steps for parts {uncovered}")
    for st in item.get("steps") or []:
        if not str(st.get("contentLatex", "")).strip() or not st.get("title"):
            errs.append("step missing title or contentLatex")
            break
    # Walk strings for balanced $ and placeholders
    def walk(o, p=""):
        if isinstance(o, str):
            if not balanced(o):
                errs.append(f"{p}: unbalanced $")
            m = PLACEHOLDER_RE.search(o)
            if m:
                errs.append(f"{p}: placeholder {m.group(0)!r}")
            if CTRL_RE.search(o) or SMART_QUOTE_RE.search(o):
                errs.append(f"{p}: forbidden control/quote chars")
            no_math = re.sub(r"\$\$[\s\S]*?\$\$|\$[^$\n]+?\$", "", o.replace(r"\$", ""))
            if len(re.findall(r"\*\*", no_math)) % 2 != 0:
                errs.append(f"{p}: odd ** bold count")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{p}[{i}]")
        elif isinstance(o, dict):
            for k, v in o.items():
                walk(v, f"{p}.{k}" if p else k)
    walk(item)
    return errs


SYSTEM_PROMPT = """You are an expert IB Diploma Chemistry examiner and LaTeX/KaTeX typesetter compiling official IB Chemistry past paper questions into IBfolio JSON.

CRITICAL RULES:
1. GROUND TRUTH IS THE ATTACHED PNG IMAGES. PDF text extraction often drops subscripts, superscripts, charges, minus signs, equilibrium arrows, reaction conditions, skeletal formulas, and tables. ALWAYS read the attached question & markscheme PNGs carefully!
2. STANDARD KATEX ONLY (NO \\ce{...} — mhchem is NOT loaded!):
   - Chemical formulas: $\\text{H}_2\\text{SO}_4$, $\\text{Fe}^{2+}$, $\\text{Cr}_2\\text{O}_7^{2-}$, $\\text{CH}_3\\text{COOH}$, $\\text{NH}_4^+$.
   - State symbols: $\\text{H}_2\\text{O(l)}$, $\\text{CO}_2\\text{(g)}$, $\\text{NaCl(aq)}$.
   - Arrows: $\\rightarrow$, $\\rightleftharpoons$, $\\xrightarrow{\\text{H}^+\\text{/heat}}$.
   - Thermodynamics & units: $\\Delta H^\\circ = -890\\ \\text{kJ mol}^{-1}$, $25\\ {}^\\circ\\text{C}$ (NEVER write `\\,^` or `\\ ^` — always `{}^\\circ`), $0.100\\ \\text{mol dm}^{-3}$.
   - Inline math `$...$`, display math `$$...$$`. NO bare `$` currency outside math. NO LaTeX smart quotes (`` or ''). NO placeholders (`TODO`, `UNCLEAR`, `see PDF`, `illegible`).
   - Replace IB guillemets «...» with plain parentheses (...). Never include tick marks ✓.
   - Ensure `**bold**` markers are always balanced.
3. TABLES: Transcribe data tables cleanly as GFM Markdown pipe tables (`| Col 1 | Col 2 |`).
4. DIAGRAMS: Refer to kept diagram images naturally as "the diagram", "the graph", or "the spectrum". For MCQ options that are molecular drawings/graphs shown in the diagram, write e.g. `"Structure A shown in the diagram"` (or transcribe the exact formula if it is simple text).
5. MARKSCHEME FIDELITY:
   - For MCQs: `correctOption` is authoritative. Provide 1-2 clear, accurate steps (`"part": "MCQ"`, `"marks": ["MP1"]`) explaining why the official key is correct (and briefly ruling out key distractors). `finalAnswerLatex`: e.g. `"**B** ($\\text{CH}_3\\text{CHO}$)"`.
   - For Structured (P1B, P2, P3): Every mark-bearing sub-question gets its own entry in `parts[]` with exact labels like `"(a)"`, `"(a)(i)"`, `"(b)(ii)"` and positive integer `marks` matching the `[n]` brackets on the paper. Every part label MUST have at least one matching entry in `steps[]` with `"part"` equal to that exact label! Base every step strictly on the official markscheme PNGs (include method, equations, substitutions, units, creditworthy bullet points, and ALTERNATIVE methods when given). Put ECF / Accept / Do not accept / sig-fig notes in `msNotes`.
6. OUTPUT FORMAT: Return ONLY valid JSON (matching the requested object or array structure), no markdown fences, no commentary."""


def build_mcq_prompt(chunk, d2_map, diag_qc):
    parts = []
    lines = [
        "Compile the following IB Chemistry MCQ questions into a JSON array of objects in the EXACT same order.",
        "Each object MUST have fields: id, subtopic, archetype, difficulty, diagramImages, statementLatex, options (4 objects [{label:'A', textLatex:'...'}..D]), steps ([{part:'MCQ', title:'...', marks:['MP1'], contentLatex:'...', gdcTip:null}]), finalAnswerLatex, msNotes.",
        "Keep the pre-classified subtopic/archetype unless clearly wrong; if changing, pick ONLY from the locked list.\n",
    ]
    for idx, raw in enumerate(chunk, 1):
        d2 = d2_map[raw["id"]]
        kept_imgs = [im for im in (raw.get("diagramImages") or []) if diag_qc.get(im, {}).get("keep", True)]
        lines.append(
            f"=== ITEM {idx}: {raw['id']} ===\n"
            f"Level: {raw['level']} | Syllabus: {raw['syllabus']} | Paper: {raw['paper']} | Official correctOption: {raw['correctOption']}\n"
            f"Pre-classified: subtopic={d2['subtopic']}, archetype={d2['archetype']!r}, difficulty={d2['difficulty']}\n"
            f"Valid archetypes for {d2['subtopic']}: {json.dumps(ARCH[d2['subtopic']])}\n"
            f"Kept diagramImages: {json.dumps(kept_imgs)}\n"
            f"Extracted text:\n{raw['questionText']}\n"
        )
    parts.append({"text": "\n".join(lines)})
    for idx, raw in enumerate(chunk, 1):
        for ref in (raw.get("questionRefImages") or [])[:2]:
            b = b64_img(ref)
            if b:
                parts.append({"text": f"[Image for ITEM {idx} ({raw['id']})]"})
                parts.append({"inlineData": {"mimeType": "image/png", "data": b}})
    return parts


def build_structured_prompt(raw, d2, diag_qc, prev_errors=None):
    parts = []
    kept_imgs = [im for im in (raw.get("diagramImages") or []) if diag_qc.get(im, {}).get("keep", True)]
    txt = (
        f"Compile this IB Chemistry structured question into ONE JSON object.\n"
        f"Required fields: id, subtopic, secondarySubtopics (optional array), archetype, difficulty, diagramImages, "
        f"statementLatex, parts ([{{label, marks, promptLatex}}]), steps ([{{part, title, marks, contentLatex, gdcTip}}]), "
        f"finalAnswerLatex, msNotes.\n\n"
        f"ID: {raw['id']} | Level: {raw['level']} | Syllabus: {raw['syllabus']} | Paper: {raw['paper']} | Section: {raw['section']} | Option: {raw.get('option')}\n"
        f"Pre-classified: subtopic={d2['subtopic']}, archetype={d2['archetype']!r}, difficulty={d2['difficulty']}\n"
        f"Valid archetypes for {d2['subtopic']}: {json.dumps(ARCH[d2['subtopic']])}\n"
        f"Kept diagramImages (remove any only if fully transcribed into Markdown or useless): {json.dumps(kept_imgs)}\n\n"
        f"--- EXTRACTED QUESTION TEXT ---\n{raw['questionText']}\n\n"
        f"--- EXTRACTED MARKSCHEME TEXT (focus strictly on Question {raw['qnum']}) ---\n{raw.get('markschemeText', '')}\n"
    )
    if prev_errors:
        txt += f"\nPREVIOUS ATTEMPT FAILED VALIDATION WITH THESE ERRORS — FIX EVERY ONE:\n" + "\n".join(f"- {e}" for e in prev_errors)
    parts.append({"text": txt})
    # Attach question PNGs (up to 5 pages) and markscheme PNGs (up to 5 pages)
    for i, ref in enumerate((raw.get("questionRefImages") or [])[:5], 1):
        b = b64_img(ref)
        if b:
            parts.append({"text": f"[Question page image {i}]"})
            parts.append({"inlineData": {"mimeType": "image/png", "data": b}})
    for i, ref in enumerate((raw.get("markschemeRefImages") or [])[:5], 1):
        b = b64_img(ref)
        if b:
            parts.append({"text": f"[Markscheme page image {i} — read rows for Q{raw['qnum']} only]"})
            parts.append({"inlineData": {"mimeType": "image/png", "data": b}})
    return parts


async def call_gemini(client, sem, api_key, model, parts, retries=4):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "temperature": 0.1,
            "maxOutputTokens": 16384,
        },
    }
    if "flash" in model:
        body["generationConfig"]["thinkingConfig"] = {"thinkingBudget": 1024}
    async with sem:
        for attempt in range(retries):
            try:
                r = await client.post(
                    url,
                    json=body,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    timeout=180.0,
                )
                if r.status_code == 200:
                    data = r.json()
                    cands = data.get("candidates") or []
                    if not cands:
                        raise RuntimeError(f"Empty candidates: {str(data)[:300]}")
                    text = "".join(p.get("text", "") for p in cands[0].get("content", {}).get("parts", []) if "text" in p and not p.get("thought"))
                    text = text.strip()
                    if text.startswith("```"):
                        text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.S)
                    return json.loads(text)
                if r.status_code in (429, 500, 502, 503, 504):
                    await asyncio.sleep(min(30.0, 2.0 * (2 ** attempt)))
                    continue
                raise RuntimeError(f"HTTP {r.status_code}: {r.text[:400]}")
            except (httpx.TimeoutException, httpx.ConnectError, httpx.ReadError, json.JSONDecodeError) as e:
                if attempt == retries - 1:
                    raise
                await asyncio.sleep(min(20.0, 2.0 * (2 ** attempt)))
    raise RuntimeError("Gemini call failed")


def katex_check_items(items):
    """Run real katex_check.cjs on a list of items via a temp file; returns dict id -> [errors]."""
    tmp = os.path.join(CACHE_DIR, f"_tmp_katex_{os.getpid()}_{int(time.time()*1000)}.json")
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False)
        res = subprocess.run(
            ["node", os.path.join(ROOT, "tools", "chemistry", "katex_check.cjs"), KATEX, tmp],
            capture_output=True, text=True, encoding="utf-8",
        )
        by_id = {}
        if res.returncode != 0:
            for line in res.stdout.splitlines():
                if line.startswith(("KATEX ERROR ", "MD BOLD WARN ")):
                    toks = line.split(" ", 4)
                    pid = toks[2] if line.startswith("KATEX") else toks[3]
                    by_id.setdefault(pid, []).append(line)
        return by_id
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def cache_path(pid):
    return os.path.join(CACHE_DIR, f"{pid}.json")


async def compile_mcq_chunk(client, sem, api_key, chunk, d2_map, diag_qc):
    tier = "pro" if any(d2_map[r["id"]].get("compilerTier") == "pro" for r in chunk) else "fast"
    model = PRO_MODEL if tier == "pro" else FAST_MODEL
    parts = build_mcq_prompt(chunk, d2_map, diag_qc)
    try:
        arr = await call_gemini(client, sem, api_key, model, parts)
        if not isinstance(arr, list):
            raise ValueError("Expected JSON array")
    except Exception as e:
        # Fall back to compiling each MCQ individually with PRO_MODEL
        arr = []
        for raw in chunk:
            p_single = build_mcq_prompt([raw], d2_map, diag_qc)
            res = await call_gemini(client, sem, api_key, PRO_MODEL, p_single)
            arr.append(res[0] if isinstance(res, list) else res)

    by_id = {x.get("id"): x for x in arr if isinstance(x, dict) and x.get("id")}
    # Fallback positional match if ids were omitted
    if len(by_id) < len(chunk) and len(arr) == len(chunk):
        for raw, obj in zip(chunk, arr):
            if raw["id"] not in by_id and isinstance(obj, dict):
                by_id[raw["id"]] = obj

    compiled = []
    for raw in chunk:
        pid = raw["id"]
        obj = by_id.get(pid)
        if obj is None:
            res = await call_gemini(client, sem, api_key, PRO_MODEL, build_mcq_prompt([raw], d2_map, diag_qc))
            obj = res[0] if isinstance(res, list) else res
        obj = enforce_contract(obj, raw, d2_map[pid], diag_qc)
        compiled.append((raw, obj))

    # Validate + KaTeX check
    k_errs = katex_check_items([o for _, o in compiled])
    for raw, obj in compiled:
        pid = raw["id"]
        errs = quick_item_errors(obj, raw) + k_errs.get(pid, [])
        if errs:
            # Repair this single MCQ with PRO_MODEL
            for attempt in range(2):
                p_fix = build_mcq_prompt([raw], d2_map, diag_qc)
                p_fix[0]["text"] += "\nPREVIOUS ERRORS TO FIX:\n" + "\n".join(f"- {e}" for e in errs)
                res = await call_gemini(client, sem, api_key, PRO_MODEL, p_fix)
                cand = res[0] if isinstance(res, list) else res
                obj = enforce_contract(cand, raw, d2_map[pid], diag_qc)
                errs = quick_item_errors(obj, raw) + katex_check_items([obj]).get(pid, [])
                if not errs:
                    break
        with open(cache_path(pid), "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=1)
    return len(compiled)


async def compile_structured_one(client, sem, api_key, raw, d2_map, diag_qc):
    pid = raw["id"]
    d2 = d2_map[pid]
    model = PRO_MODEL if d2.get("compilerTier") == "pro" or raw["level"] == "HL" or raw["paper"] == "P2" else FAST_MODEL
    errs = None
    obj = None
    for attempt in range(3):
        use_model = model if attempt == 0 else PRO_MODEL
        parts = build_structured_prompt(raw, d2, diag_qc, prev_errors=errs)
        cand = await call_gemini(client, sem, api_key, use_model, parts)
        if isinstance(cand, list) and cand:
            cand = cand[0]
        obj = enforce_contract(cand, raw, d2, diag_qc)
        errs = quick_item_errors(obj, raw) + katex_check_items([obj]).get(pid, [])
        if not errs:
            break
    with open(cache_path(pid), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    return 1


async def main_async(batch_filter=None, concurrency=25):
    api_key = get_api_key()
    d2_map = json.load(open(META_PATH, encoding="utf-8"))
    diag_qc = json.load(open(DIAG_PATH, encoding="utf-8"))

    raw_files = sorted(glob.glob(os.path.join(RAW_DIR, "[a-z]*.json")))
    if batch_filter:
        raw_files = [f for f in raw_files if batch_filter in os.path.basename(f)]

    # Gather all uncached items across target batches
    mcq_todo = []
    struct_todo = []
    total_items = 0
    for rf in raw_files:
        for raw in json.load(open(rf, encoding="utf-8")):
            total_items += 1
            if not os.path.exists(cache_path(raw["id"])):
                if raw["paper"] in ("P1", "P1A"):
                    mcq_todo.append(raw)
                else:
                    struct_todo.append(raw)

    print(f"Target batches: {len(raw_files)} | Total Qs: {total_items} | Cached: {total_items - len(mcq_todo) - len(struct_todo)} | To compile: {len(mcq_todo)} MCQs + {len(struct_todo)} structured")

    t0 = time.time()
    sem = asyncio.Semaphore(concurrency)
    async with httpx.AsyncClient() as client:
        tasks = []
        # Group MCQs in chunks of 5 (same tier) for speed
        fast_mcqs = [r for r in mcq_todo if d2_map[r["id"]].get("compilerTier") != "pro"]
        pro_mcqs = [r for r in mcq_todo if d2_map[r["id"]].get("compilerTier") == "pro"]
        for pool in (fast_mcqs, pro_mcqs):
            for i in range(0, len(pool), 5):
                tasks.append(compile_mcq_chunk(client, sem, api_key, pool[i : i + 5], d2_map, diag_qc))
        for raw in struct_todo:
            tasks.append(compile_structured_one(client, sem, api_key, raw, d2_map, diag_qc))

        done_tasks = 0
        done_qs = 0
        failed_tasks = 0
        for fut in asyncio.as_completed(tasks):
            try:
                n = await fut
                done_qs += n
            except Exception as e:
                failed_tasks += 1
                print(f"  TASK ERROR: {e}", flush=True)
            done_tasks += 1
            if done_tasks % 20 == 0 or done_tasks == len(tasks):
                print(f"  progress: {done_tasks}/{len(tasks)} jobs | {done_qs} Qs compiled | errors={failed_tasks} ({time.time() - t0:.1f}s)", flush=True)

    # Assemble all compiled batches from cache and validate!
    ok_b, fail_b = 0, 0
    for rf in raw_files:
        bname = os.path.basename(rf)
        raws = json.load(open(rf, encoding="utf-8"))
        compiled = []
        missing = []
        for r in raws:
            cp = cache_path(r["id"])
            if os.path.exists(cp):
                compiled.append(json.load(open(cp, encoding="utf-8")))
            else:
                missing.append(r["id"])
        if missing:
            print(f"  INCOMPLETE {bname}: missing {len(missing)} items ({missing[:3]})")
            fail_b += 1
            continue
        out_fp = os.path.join(OUT_DIR, bname)
        with open(out_fp, "w", encoding="utf-8") as f:
            json.dump(compiled, f, ensure_ascii=False, indent=1)
        errs = validate(out_fp, rf)
        if errs:
            print(f"  FAIL {bname} ({len(errs)} issues): {errs[:3]}")
            fail_b += 1
        else:
            ok_b += 1
    print(f"\nAssembled {len(raw_files)} batches in {time.time() - t0:.1f}s: {ok_b} OK, {fail_b} FAIL")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--filter", help="Substring filter for batch filename (e.g. for pilot)")
    ap.add_argument("--concurrency", type=int, default=25)
    args = ap.parse_args()
    asyncio.run(main_async(batch_filter=args.filter, concurrency=args.concurrency))
