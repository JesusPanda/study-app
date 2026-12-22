# Past Papers → IBfolio Data: Conversion Playbook

> **What this guide is for:** IBfolio's 8-subject frontend, routing, SL/HL layering, custom study scopes, and compiler (`build_bundle.py`) are already built. This playbook explains the exact **4-stage pipeline, techniques, and hard-won lessons** used to convert raw IB past papers + official markschemes (hundreds of questions) into **clean, verified, schema-compliant JSON batches + diagram PNGs** ready to compile into IBfolio—for **any IB subject**, using **any AI coding agent** (Claude, Codex, Gemini, Cursor, etc.).
>
> **Important IBfolio Contract Alignment:** Before writing a single question, ALWAYS read [`data/subjects.json`](data/subjects.json) and [`SCHEMA.md`](SCHEMA.md). In this repository:
> - **IDs must match `^[A-Za-z0-9._-]{1,128}$`** (use hyphens like `phys-hl-2023-May-P2-TZ1-Q4`, **never colons `:`**).
> - **Physics, Chemistry, and Biology use the Pre-2025 numbered topics** (`1–12`, `1–21`, `1–11` + `Opt A`–`Opt D`) as locked in `data/subjects.json`.
> - **Paper 1 MCQs use `options` + `correctOption`** (see [`SCHEMA.md`](SCHEMA.md)).

---

## High-Level Architecture

Don't throw 50 raw PDFs straight at an AI and ask for JSON—it will hallucinate formulas, drop questions, lose diagrams, and run out of context. Split the conversion into **4 clean stages**, combining deterministic scripts with batched AI compilation:

```text
Raw Exam & Markscheme PDFs (Google Drive IB Bank)
   │
   ▼  STAGE 1: Audit & Lock Taxonomy ("Buckets")
Clean paired PDFs + Official Topic / Subtopic codes from data/subjects.json + Archetype list
   │
   ▼  STAGE 2: Deterministic Extraction & Batching (Scripts, NOT AI)
raw_batches/<subject>/batch_01.json … batch_NN.json  +  assets/pages/<subject>/*.png
   │
   ▼  STAGE 3: Batched Compilation (sequential by default)
compiled_batches/<subject>/batch_01.json … batch_NN.json
   │
   ▼  STAGE 4: Merge, Normalize & 6 Automated Quality Gates (Scripts)
python build_bundle.py --subject <subject>  →  data/<subject>/bundle.js + data/catalog.js
```

---

## Stage 1 — Source Audit & Syllabus Taxonomy ("Buckets")

Do this **before** extracting or compiling a single question.

### 1.1 Clean and Pair the PDFs First
- **Inventory every file** by `(year, session, paper, timezone, level, language, is_markscheme)`.
- **Drop language duplicates early.** Past-paper archives often include German/Spanish/French copies saved under generic filenames (e.g., `…-TZ0.pdf`). Keep one clean English copy per paper.
- **Isolate translation-only papers.** If a specific paper *only* exists in another language while its official markscheme is in English, don't mix it with English papers—put those papers in their own dedicated translation batch (e.g., `batch_de_to_en.json`) with explicit translation rules.
- **Pair every exam with its exact markscheme.**
- **Never fabricate missing answers.** Report any exam missing a markscheme up front. If you still include those questions, set `"msAvailable": false` and `"steps": []` so IBfolio honestly tells the student the markscheme isn't available.

### 1.2 Lock the Subject's "Buckets" Before Compiling
Every IB subject in IBfolio already has its official **Topics → Subtopics** locked in [`data/subjects.json`](data/subjects.json). Before compiling batches for a new subject, verify three things:
1. **Top-level Topics / Units** from `data/subjects.json` (e.g., Math AA/AI `1–5`; Physics `1–12 + Options`; Chemistry `1–21 + Options`; Biology `1–11 + Options`; Economics Units `1–4`; Business Management Units `1–5`).
2. **Exact Subtopic Codes** from `data/subjects.json` (e.g., `SL 1.1`–`SL 5.11`, `AHL 1.10`–`AHL 5.19`, `1.1`–`12.2`, `Opt A`–`Opt D`). Every compiled question MUST map to one of these exact codes—never invent free-text codes.
3. **A Closed List of Canonical Archetypes (~40–65 patterns per subject).** An *archetype* is the recurring question style inside a subtopic (e.g., `"Compound Interest & Doubling Time (TVM)"`, `"Projectile Motion & Kinematics Graphs"`, `"Born-Haber Cycles"`).
   - **Lesson learned:** If you let compilers invent archetype names freely across batches, they will create 200+ slightly different labels (`"Binomial expansion"`, `"Binomial coefficients"`, `"Binomial theorem"`), breaking the Archetype Guide grouping. Lock a canonical archetype list before the first batch (and add a normalization map in `build_bundle.py` if needed).

### 1.3 Keep SL/HL & Test Scopes Non-Destructive
- **SL + HL layering:** IBfolio renders **HL mode** as **SL Core + HL Extensions on top**. Tag shared SL/Core questions with `"level": "SL"` (they automatically show in both SL and HL modes) and HL-only questions (AHL topics, HL-only Paper 3, or HL-only Paper 1/2 questions) with `"level": "HL"`.
- **Never delete out-of-scope questions** for a specific upcoming exam—IBfolio has built-in custom study scopes (`+ Create study scope`) so students filter dynamically without touching code.

---

## Stage 2 — Deterministic Extraction & Batching (Scripts First)

Use Python (`pymupdf` / `pdfplumber`) or macOS Swift (`PDFKit`) to do all mechanical PDF work before any AI reads the content:

1. **Extract text page-by-page** into intermediate text dumps, keeping the exact 0-based PDF page index (`pageIndices0`) and 1-based `startPage` on every chunk.
2. **Split papers into individual questions:**
   - Match IB question headers carefully—**watch for IB typos!** We hit a real bug where IB printed `[Maximum marks: 7]` (plural) instead of `[Maximum mark: 7]`, causing Q6 to merge into Q5. Always match `\[Maximum marks?:\s*\d+\]`.
   - **Assert expected question counts per paper immediately** (e.g., 9 questions for Math AA SL P1/P2; 10–12 for HL; 30–40 for Science Paper 1 MCQ). Fix any bad split before batching.
   - Pair each question with its matching markscheme slice (or attach the full paper's `markschemeText` separated by `---PAGE---`, matching the existing `raw_batches/batch_01_p2_2021_2022.json` format).
3. **Render official diagram PNGs (`assets/pages/<subject-id>/`):**
   - Detect pages containing diagrams, graphs, tables, or figures (via keywords like `"diagram"`, `"graph"`, `"shown"`, `"sketch"` and/or `pymupdf` image/drawing object detection), write a diagram job list (like `raw_batches/_diagram_jobs.json`), and render them to PNG under `assets/pages/<subject-id>/<paper>_p<page>.png`.
   - **Huge upgrade over full-page PNGs:** Full A4 page renders are fast and lossless, but they include blank dotted answer lines, barcodes, and sometimes non-English headers on translated papers. Where possible, use `pymupdf` bounding-box detection to **crop just the diagram/figure area**—cleaner UI and ~70% smaller files.
   - **Visual fallback for mangled formulas:** Even when `hasDiagram: false`, keep a script or rendered page PNG handy so compilers can inspect the actual image whenever PDF text extraction flattens a fraction, square root, exponent, or table.
4. **Slice into clean, uniform `raw_batches/<subject-id>/`:**
   - **Structured / calculation / essay papers:** **35–55 questions per batch** (~120–180 KB raw JSON), grouped by level + paper + year (e.g., `sl_p2_2021_2022.json`).
   - **Multiple-choice papers (e.g., Physics/Chem/Bio Paper 1):** **80–120 questions per batch**.
   - **Adjust for context size.** These ranges are starting points. If long markschemes or diagrams make a batch too large, process smaller groups in sequence and verify the full batch count.

---

## Stage 3 — Compiling Batches into Platform Data

Each raw batch gets converted into a matching `compiled_batches/<subject-id>/<batch>.json` following [`SCHEMA.md`](SCHEMA.md).

Follow the [sub-agent rule](AGENT_GUIDE.md#sub-agent-use). Start solo, validate a representative batch, then work through the queue in order. If you delegate, keep related batches and fixes with the same helper. Save and check each batch before moving on.

### Core Compilation Rules
1. **Reconstruct mangled PDF text accurately—never guess, never leave notes for students:**
   - PDF text extractors routinely drop square roots (`√`), superscripts (`2x - x^3` becomes `2x - 3x`), minus signs, fraction bars, and Symbol-font Greek letters (`θ, π, μ, σ, ∈, ℝ`).
   - Cross-check every suspicious expression algebraically against the **official markscheme** AND visually inspect the **rendered page PNG**.
   - Never leave internal extraction notes like `"(raw PDF flattened to ...)"` inside student-facing question text. Fix it from the PNG, or flag it in the batch summary for manual review.
2. **Structure worked solutions into progressive `steps[]`:**
   - Break the official markscheme into logical, progressive reveal steps (`part`, `title`, `marks`, `contentLatex`, plus optional `gdcTip` where helpful).
   - Preserve official IB mark codes (`M1`, `A1`, `R1`, `AG`, `FT`, `N2`, or subject rubric tags like `AO1`/`AO2`/`AO3`).
   - For combined sub-part brackets in the paper (e.g., one `[5]` bracket covering `(i)` and `(ii)`), split per-part marks directly from the markscheme's mark count so `sum(part.marks) == marks`.
3. **Classify by actual content, not folder name:**
   - Pre-sorted Questionbank archives frequently mis-file questions (e.g., Probability and Kinematics questions sitting inside Topic 2 folders). Always assign `topic` and `subtopic` from the actual question content.
   - For real IB Section B questions that span multiple topics (e.g., Topic 2 inverse function in `(a)–(b)` + Topic 5 area integral in `(c)–(d)`), assign the primary `subtopic` and optionally list extra subtopics in `secondarySubtopics` so scoped test views stay accurate.
4. **Translation batch rules (non-English exam + English markscheme):**
   - Translate the prompt into clean, idiomatic IB English matching the exact variable names and wording in the English markscheme.
   - Convert European decimal commas (`3,5` → `3.5`) and non-English currency/units consistently.
   - Double-check every number and sign against the English markscheme.
5. **Strict JSON, LaTeX & Markdown hygiene:**
   - **Double-escape all LaTeX backslashes in JSON:** `\\frac`, `\\sqrt`, `\\left`, `\\right`, `\\theta`, `\\ln`, `\\Delta`.
   - **NEVER put bare `$` currency symbols in prose:** `$5000` breaks KaTeX math delimiter pairing! Always write `USD 5000`, `EUR 5000`, `GBP 5000`, or `\\$5000` inside math mode.
   - **NEVER put a superscript right after a spacing command:** `T\\,^\\circ\\text{C}` throws a KaTeX parse error (`Got group of unknown type: 'internal'`). Always use an explicit empty base `T\\,{}^\\circ\\text{C}` or `T^\\circ\\text{C}`.
   - **Use standard GFM pipe tables** (`| Col 1 | Col 2 |`) for data/probability/frequency tables, `**bold**` for emphasis, and single backticks (`` `1-Var Stats` ``) for calculator/code commands.
   - **Avoid LaTeX double-backtick smart quotes** (`` ``text'' ``)—use standard quotes (`"text"` or `“text”`) so Markdown inline code parsers never mis-pair them.
6. **Preserve stable, globally unique IDs and diagram paths:**
   - Every `id` MUST match `^[A-Za-z0-9._-]{1,128}$` (NO colons!) and be **globally unique across all 8 subjects**.
   - Prefix all new subjects/HL IDs with the subject slug:
     - `math-aa-hl-<year>-<session>-<paper>-<tz>-Q<n>` (never modify existing unprefixed Math AA SL IDs!)
     - `math-ai-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
     - `phys-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
     - `chem-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
     - `bio-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
     - `econ-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
     - `bm-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
   - **Never recycle or silently rename published IDs**—student bookmarks and completion states in Cloudflare D1 depend on them!
   - Copy `hasDiagram` and `diagramImages` verbatim from the raw batch (`assets/pages/<subject-id>/...`).

---

## Stage 4 — Merge, Normalize & 6 Automated Verification Gates

After all batches for a subject are compiled into `compiled_batches/<subject-id>/`, run:

```bash
python build_bundle.py --subject <subject-id>
# or compile all 8 subjects at once:
python build_bundle.py
```

Then verify **all 6 mandatory quality gates** before committing / opening a PR:

1. **Schema & ID Integrity Gate (`build_bundle.py`):**
   - Valid JSON, exact expected problem count, every `id` globally unique and matching `^[A-Za-z0-9._-]{1,128}$`.
   - Every `subtopic` matches an exact code in `data/subjects.json`; `archetype` normalized cleanly.
   - `sum(part.marks) == marks` whenever `parts` is non-empty.
   - Zero silent missing markschemes (`missingMsCount` explicitly inspected and confirmed).
2. **Real KaTeX Parse Gate (DO NOT SKIP):**
   - Regex `$`-balance checks are **not enough**—they miss valid-looking LaTeX that KaTeX rejects (like `T\,^\circ\text{C}`).
   - Run actual `katex.min.js` (`throwOnError: true, strict: 'ignore'`) via Node across **every** `$...$` and `$$...$$` expression in `data/<subject-id>/all_problems.json`. Require **0 errors**.
3. **Markdown & Formatting Hygiene Gate:**
   - Verify no raw unrendered pipe tables, no stray `**` or `` ` `` leaks, no bare currency `$` outside math, no LaTeX `` ``...'' `` quotes, and no stray control characters.
4. **Diagram Asset Gate:**
   - Verify 100% of referenced `diagramImages` paths exist on disk under `assets/pages/<subject-id>/` and are valid non-empty PNGs.
5. **Zero-Placeholder Gate:**
   - Scan `compiled_batches/<subject-id>/*.json` for `raw PDF`, `flattened`, `UNCLEAR`, `TODO`, `FIXME`, `missing table`. Fix every hit by reading its source PDF page PNG.
6. **Live Spot-Check Gate:**
   - Open `index.html#/<subject-id>/sl` and `#/<subject-id>/hl` locally (or via headless Chrome) and verify: 0 `.katex-error` nodes, tables render as HTML `<table>`, MCQs click/reveal properly, diagrams load & zoom cleanly, filters/archetype counts match expectations, and print/PDF export looks clean.

---

## Stage 5 — Subject-by-Subject IBfolio Adaptation Matrix

All 8 subjects are pre-configured in [`data/subjects.json`](data/subjects.json). Follow each subject's exact buckets and fields:

| Subject (`id`) | Batch Folder & ID Prefix | Locked Syllabus Buckets (`data/subjects.json`) | Paper & Solution Conventions |
| :--- | :--- | :--- | :--- |
| **Math AA HL** (`math-aa`) | `compiled_batches/math-aa/`<br>`math-aa-hl-...` | Topics `1–5`: `SL 1.1`–`5.11` (460 live!) + `AHL 1.10`–`5.19` | Tag HL-only items `"level": "HL"`. Add **Paper 3** (`"paper": "P3"`, 2 long 25–30 mark investigation questions with extended proof steps). Keep existing SL IDs untouched. |
| **Math AI SL/HL** (`math-ai`) | `compiled_batches/math-ai/`<br>`math-ai-<sl\|hl>-...` | Topics `1–5`: `SL 1.1`–`5.8` + `AHL 1.9`–`5.18` | **All papers allow GDC** (`"calculator": true`). Include explicit `gdcTip` menu steps on GDC problems and GFM pipe tables for data/matrices. |
| **Physics SL/HL** (`physics`) | `compiled_batches/physics/`<br>`phys-<sl\|hl>-...` | **Pre-2025 numbered:** Topics `1–8` Core (`SL`), `9–12` AHL (`HL`), `Opt A`–`Opt D` | - **P1 (MCQ, No Calc):** `questionType: "mcq"`, `marks: 1`, `parts: []`, `options: [{label:"A", textLatex:"..."}...]`, `correctOption: "B"`, concise distractor rationale in `steps[]`.<br>- **P2 & P3:** `questionType: "short" \| "data" \| "extended"`, `section: "A" \| "B"`. Crop circuit/ray/graph diagrams tightly. |
| **Chemistry SL/HL** (`chemistry`) | `compiled_batches/chemistry/`<br>`chem-<sl\|hl>-...` | **Pre-2025 numbered:** Topics `1–11` Core (`SL`), `12–21` AHL (`HL`), `Opt A`–`Opt D` | Same P1 MCQ (`options` + `correctOption`) and P2/P3 setup as Physics. Write chemical formulas cleanly in standard KaTeX (`\text{H}_2\text{SO}_4`, `\rightleftharpoons`, `\Delta H^\circ`) so they parse cleanly without extra KaTeX plugins—verify in the KaTeX CLI gate! |
| **Biology SL/HL** (`biology`) | `compiled_batches/biology/`<br>`bio-<sl\|hl>-...` | **Pre-2025 numbered:** Topics `1–6` Core (`SL`), `7–11` AHL (`HL`), `Opt A`–`Opt D` | Same P1 MCQ (`options` + `correctOption`) and P2/P3 setup. Biology markschemes rely heavily on mark-point lists (*"any 3 of the following"*) and `Accept / Do not accept / OWTTE` rules—capture those cleanly as bulleted lists in `steps[]` and `msNotes`. |
| **ESS SL/HL** (`ess`) | `compiled_batches/ess/`<br>`ess-<sl\|hl>-...` | First assessment 2026, topics 1–8 plus `HL.a`–`HL.c` | Pair P1 with its resource booklet and omit the section. P2 uses section A for short answers and data, section B for structured essays. |
| **Economics SL/HL** (`economics`) | `compiled_batches/economics/`<br>`econ-<sl\|hl>-...` | Units `1–4` (`1.1`–`4.10`; HL subtopics `2.4`, `2.10`–`2.12`) | - **P1 (`questionType: "essay"`):** Structure `steps[]` by rubric: `1. Definitions [AO1]`, `2. Required Diagram(s) [AO2/AO4]`, `3. Analysis Chain [AO2]`, `4. Real-World Example & Evaluation [AO3]`, plus markband summary in `msNotes`.<br>- **P2 (`questionType: "data"`):** Put the news extract/tables cleanly in `statementLatex` (Markdown tables + paragraphs) shared across `parts[]`.<br>- **P3 (`questionType: "policy"`, HL only):** Calculation & policy `steps[]`. |
| **Business Management SL/HL** (`business-management`) | `compiled_batches/business-management/`<br>`bm-<sl\|hl>-...` | Units `1–5` (`1.1`–`5.9`; HL subtopics marked in `data/subjects.json`) | `questionType: "case-study" \| "quantitative" \| "extended"`, `section: "A" \| "B"`. Put case stimulus/financial tables in `statementLatex` using GFM Markdown tables; tag archetypes by BM Toolkit tool/concept (`Break-Even`, `NPV`, `Cash Flow`, `Ansoff`, `Ratio Analysis`). |

---

## Stage 6 — Summary of Lessons Learned (What Actually Broke & How to Avoid It)

1. **PDF text extraction silently drops math symbols.** Square roots, exponents, minus signs, and Greek letters disappear all the time. Always cross-check against the markscheme *and* rendered page PNGs—never trust extracted text blindly.
2. **`$`-balance checks do NOT catch KaTeX errors.** Real red KaTeX parse errors (like `T\,^\circ\text{C}`) pass regex balance checks. Always validate every expression through real `katex.min.js` (`throwOnError: true`).
3. **Currency `$` breaks LaTeX.** Replace bare `$` in money word problems with `USD`, `EUR`, `GBP`, or `\$` inside math mode.
4. **LaTeX smart quotes collide with Markdown code spans.** `` ``box 1'' `` gets misread by single-backtick Markdown parsers. Normalize to standard `"..."` quotes during compilation.
5. **IB has formatting typos in official PDFs.** `[Maximum marks: 7]` (plural) broke a naive question splitter once. Always verify the extracted question count for every paper before compiling.
6. **Unconstrained archetype naming creates chaos.** Lock a canonical archetype list before compiling batches, and normalize in `build_bundle.py`.
7. **Language duplicates hide under `TZ0` filenames.** Audit and filter out non-English duplicate PDFs before extracting, and separate genuine translation-only papers into their own batch.
8. **Questionbank folders contain mis-tagged questions.** Always classify by the problem's actual content, not the folder it came from.
9. **Mixed-topic Section B questions surprise students.** Tag secondary topics (`secondarySubtopics`) so scoped test views stay accurate.
10. **Full-page diagram PNGs work fast, but cropped figures are 10× cleaner.** Cropping trims dotted answer boxes, barcodes, and foreign-language headers while shrinking asset size dramatically.
