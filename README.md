# IBfolio

An interactive multi-subject **IB Diploma Programme** study platform deployed on Cloudflare Pages, evolving Mathfolio into a unified hub for **8 IB subjects** (SL + HL), custom shareable study scopes, archetype drills, Focus Mode, timed mock exams with PDF export, and optional cross-device sync via Google Sign-In + Cloudflare D1.

## Links

- **Live Website (IBfolio):** https://ibfolio.pages.dev/
- **Backup Branch (Original Mathfolio v1):** `backup/mathfolio-v1` (tag `v1-mathfolio-backup`)
- **Rolling Backup Branch (Pre-Merge `main`):** `backup/previous-main` (automatically updated on every `main` push by GitHub Actions)
- **IB Resource Archive (Google Drive):** https://drive.google.com/drive/folders/1gAtiXRnqy_wGXg-dBhtZ12BHP7S_x_4k?usp=sharing

## Subjects Supported (SL Core + HL Layer)

1. **Mathematics: Analysis & Approaches** (`math-aa`) — **807 problems live** (524 SL + 283 HL-only, including 40 HL Paper 3 questions, 2020–2026)
2. **Mathematics: Applications & Interpretation** (`math-ai`) — SL & HL skeleton ready
3. **Physics** (`physics`) — **1,486 SL & HL problems live** (2020–2026): 2016 syllabus Topics 1–12 + Options A–D (P1/P2/P3) and 2025 syllabus Themes A–E (P1A/P1B/P2), 1,096 cropped diagrams
4. **Chemistry** (`chemistry`) — **1,589 SL & HL problems live** (2020–2026): 2016 syllabus Topics 1–21 + Options A–D (P1/P2/P3) and 2025 syllabus Structure 1–3 & Reactivity 1–3 (P1A/P1B/P2), 796 cropped diagrams
5. **Biology** (`biology`) — **1,977 SL & HL problems live** (2020–2026): 2016 syllabus Topics 1–11 + Options A–D (P1/P2/P3) and 2025 syllabus Themes A–D (P1A/P1B/P2), 1,270 cropped diagrams
6. **Economics** (`economics`) — **228 SL & HL problems live** (Units 1–4, 2020–2026 P1/P2/P3)
7. **Business Management** (`business-management`) — Units 1–5 SL & HL skeleton ready
8. **Environmental Systems and Societies** (`ess`) — [2026 syllabus](https://ibo.org/globalassets/new-structure/university-admission/pdfs/subject-guides/environmental-systems-societies-guide.pdf) ready for SL and HL, with eight shared topics and three HL lenses.

---

## Study Modes

All of these reuse the past-paper questions, methods and solution steps already in the bank.

- **Today** (`#/today`): a daily plan from saved results, exam dates and the time available.
- **Practice** (`#/practice`): mixed sets, mistakes that come back on a schedule, learning a method with fewer steps shown each time, and naming the method.
- **Flash questions** (`#/flash`): short theory questions with spaced repetition.

Exam questions can be marked anywhere with **No idea**, **Lost marks** or **Got it**. The code lives in `study/`, and `SCHEMA.md` describes how pages plug in.

---

## Adding Past Papers or New Subjects (Start Here for Contributors & AI Agents)

> **Instructions for AI Coding Agents (Claude, Codex, Gemini, Cursor, etc.):**
> If a user asks you to populate **Physics, Chemistry, Biology, Math AI, Math AA HL, Economics, Business Management, or ESS** (or any additional IB past papers) into IBfolio, **do NOT throw raw PDFs directly at an LLM and ask for JSON**, and **do NOT invent your own schema or syllabus codes**.
>
> Follow the exact 4-stage pipeline established for Math AA SL:
> 1. Read **[`IB_STUDY_PLATFORM_PLAYBOOK.md`](IB_STUDY_PLATFORM_PLAYBOOK.md)** — the complete end-to-end conversion playbook, batching guidelines, verification gates, and hard-won lessons.
> 2. Read **[`AGENT_GUIDE.md`](AGENT_GUIDE.md)** and **[`SCHEMA.md`](SCHEMA.md)** — exact folder layout, ID prefix rules, and JSON/MCQ schemas.
> 3. Read **[`data/subjects.json`](data/subjects.json)** — the locked official syllabus subtopic codes, papers, and SL/HL splits for all 8 subjects (note: Chemistry and Biology intentionally use **Pre-2025 numbered Topics 1–21 / 1–11 + Options** to match the IB Questionbank archive; Physics carries both taxonomies: Topics 1–12 + Options for 2016-syllabus papers and Themes A–E for 2025-syllabus papers).

### The 4-Stage Conversion Pipeline (How Math AA SL's 460 Problems Were Built)

```text
Raw Exam & Markscheme PDFs
   │
   ▼  STAGE 1: Audit & Lock Taxonomy ("Buckets")
Pair clean English exam + MS PDFs (drop TZ0 language duplicates, isolate translation-only papers).
Lock exact subtopic codes from data/subjects.json + a closed list of ~40–65 canonical archetypes.
   │
   ▼  STAGE 2: Deterministic Extraction & Batching (Python Scripts, NOT AI)
Extract text page-by-page (pymupdf / pdfplumber), split via `\[Maximum marks?:\s*\d+\]`,
assert exact question counts per paper, render/crop diagram PNGs into assets/pages/<subject-id>/,
and slice into raw_batches/<subject-id>/ (35–55 structured Qs or 80–120 MCQs per batch).
   │
   ▼  STAGE 3: Batched AI Compilation (Parallel or Sequential Workers)
Compile each raw batch into compiled_batches/<subject-id>/<batch>.json matching SCHEMA.md:
clean KaTeX LaTeX, progressive markscheme steps[], exact subtopic + canonical archetype,
cross-checked against both the official markscheme and rendered page PNGs.
   │
   ▼  STAGE 4: Merge, Normalize & 6 Mandatory Quality Gates
Run `python build_bundle.py --subject <subject-id>` + real katex.min.js parse check +
diagram/placeholder/live spot-checks → generates data/<subject-id>/bundle.js & data/catalog.js.
```

### Per-Subject Quick Reference

| Subject (`id`) | Batch Folder | Required ID Prefix | Syllabus Numbering (`data/subjects.json`) | Subject-Specific Notes |
| :--- | :--- | :--- | :--- | :--- |
| `math-aa` (HL) | `compiled_batches/math-aa/` | `math-aa-hl-...` | `SL 1.1`–`5.11` + `AHL 1.10`–`5.19` | Keep existing 460 SL IDs untouched; add Paper 3 (`"level": "HL"`). |
| `math-ai` | `compiled_batches/math-ai/` | `math-ai-<sl\|hl>-...` | `SL 1.1`–`5.8` + `AHL 1.9`–`5.18` | GDC allowed on all papers; include `gdcTip` steps & Markdown tables. |
| `physics` | `compiled_batches/physics/` | `phys-<sl\|hl>-...` | 2016 syllabus `1.1`–`8.2` (SL), `9.1`–`12.2` (HL), `Opt A`–`D`; 2025 syllabus `A.1`–`E.5` (`syllabus` field) | P1/P1A `mcq`, P1B and P3 Section A `data`, P2/P3 options `short`/`extended`. Pipeline in `tools/physics/` (`physics_contract.md`, `validate_batch.py`, `run_gates.py`). |
| `chemistry` | `compiled_batches/chemistry/` | `chem-<sl\|hl>-...` | 2016 syllabus `1.1`–`11.3` (SL), `12.1`–`21.1` (HL), `Opt A`–`D`; 2025 syllabus `S1.1`–`S3.2` & `R1.1`–`R3.4` (`syllabus` field) | P1/P1A `mcq`, P1B and P3 Section A `data`, P2/P3 options `short`/`extended`; standard KaTeX (`\text{H}_2\text{O}`, `\rightleftharpoons`). Pipeline in `tools/chemistry/`. |
| `biology` | `compiled_batches/biology/` | `bio-<sl\|hl>-...` | Pre-2025 `1.1`–`6.6` (SL), `7.1`–`11.4` (HL), `Opt A`–`D` | Same P1 MCQ format; capture *"any N of the following"* & `OWTTE`/`Accept` in `steps[]`/`msNotes`. |
| `ess` | `compiled_batches/ess/` | `ess-<sl\|hl>-...` | Topics 1–8 and HL lenses `HL.a`–`HL.c` | P1 case study with resource booklet, P2 short answers, data and structured essays. |
| `economics` | `compiled_batches/economics/` | `econ-<sl\|hl>-...` | Units `1–4` (`1.1`–`4.10`, HL subtopics marked) | P1 `essay` (AO1–AO4 rubric steps), P2 `data` (stimulus in `statementLatex`), P3 `policy` (HL). |
| `business-management` | `compiled_batches/business-management/` | `bm-<sl\|hl>-...` | Units `1–5` (`1.1`–`5.9`, HL subtopics marked) | `case-study` / `quantitative` / `extended`; financial tables in GFM Markdown; BM Toolkit archetypes. |

### Non-Negotiable Quality Standards (Lessons Learned)
1. **IDs must be globally unique and ASCII-safe** matching `^[A-Za-z0-9._-]{1,128}$` (hyphens only, **never colons `:`**, never recycle published IDs).
2. **Never trust raw PDF text blindly** — PDF extractors silently drop `√`, exponents, minus signs, and Greek symbols; always cross-check against the official markscheme and rendered PNGs, and never leave internal notes (`TODO`, `raw PDF`, `flattened`) in student text.
3. **Never fabricate missing markschemes** — if an official MS is unavailable, set `"msAvailable": false` and `"steps": []`.
4. **Real KaTeX Parse Gate required** — regex `$`-balance checks miss real KaTeX errors like `T\,^\circ\text{C}` (must be `T\,{}^\circ\text{C}`). Validate every `$...$` / `$$...$$` expression with real `katex.min.js` (`throwOnError: true`) and require **0 errors**.
5. **No bare `$` currency symbols in prose** (use `USD 5000`, `EUR 5000`, or `\$` inside math mode) and **no LaTeX `` ``...'' `` quotes** (use standard `"..."`).
6. **Watch for IB PDF typos** (e.g., `[Maximum marks: 7]` plural) and verify exact question counts per paper before compiling.
7. **Classify by actual content, not folder name** — Questionbank folders often mis-file questions; lock a closed canonical archetype list before running parallel batch compilers.
8. **Crop diagrams tightly** into `assets/pages/<subject-id>/` whenever possible and verify 100% of referenced PNGs exist on disk.

See [`IB_STUDY_PLATFORM_PLAYBOOK.md`](IB_STUDY_PLATFORM_PLAYBOOK.md) for the complete detailed guide.

---

## Key Features

- **Mocks 2027:** `#/mocks-2027` asks which subjects you take at SL or HL, then saves one synced study scope per subject from suggested topics or your own choice. **Adding a subject? Add its plans to `data/mocks-2027.js` too** (see `AGENTS.md`).
- **Unified Landing Page & Subject Workspaces:** Browse all 8 IB subjects from `/` with live problem counts, paper breakdowns, bespoke subject artwork, last-course memory across devices, SL/HL quick launch, and saved custom study scopes.
- **SL Base + HL Toggle:** Enable HL mode in any subject to layer HL-only topics, HL-only papers (e.g., Paper 3), and HL problems on top of the SL base—with each subject's complementary HL accent theme.
- **Custom Study Scopes (`+ Create`) & Shareable Links:** Build custom test/exam focus scopes by selecting specific topics, subtopics, papers, and filters directly in the UI. Each scope encodes into a tiny shareable URL token (`#/<subject>/<level>?scope=...`) stored locally and synced via Cloudflare D1 without duplicating question data.
- **Subject-Specific Paper & Question Characteristics:** Adapts filters, badges (GDC/No GDC, MCQ, Data Booklet, Essay, Case Study, Policy Paper), interactive Paper 1 MCQ choices, and mock exam presets per subject.

## Repository Structure

```text
├── index.html                      # IBfolio SPA entry point (Landing Page + Subject Workspaces)
├── privacy.html                    # Privacy policy (/privacy)
├── subjects.js                     # Canonical 8-subject registry (synced from data/subjects.json)
├── scopes.js                       # Compact custom study scope link codec & matcher
├── app.js                          # Routing, Landing Page, Subject Workspace, Custom Scopes, Mock Builder
├── flash.js                        # Flash question schedule (spaced repetition), storage format & merging
├── sync.js                         # Optional Google Sign-In & Cloudflare D1 progress + scope link sync
├── styles.css                      # Light/dark + per-subject SL/HL theme tokens, responsive & print styles
├── _worker.js                      # Bundled Cloudflare Pages Worker (built from server/)
├── _routes.json                    # Routes /api/* to _worker.js; serves static assets directly
├── _headers                        # X-Robots-Tag: noindex, nofollow
├── data/
│   ├── subjects.json               # Single source of truth for all 8 IB subjects
│   ├── catalog.js/.json            # Lightweight landing-page problem counts
│   ├── mocks-2027.js               # Hand-written topic lists for the Mocks 2027 page
│   ├── flash/<subject-id>.json     # Hand-checked flash questions, by subtopic (see SCHEMA.md)
│   ├── <subject-id>/               # Per-subject lazy-loaded bundle.js & all_problems.json
│   └── bundle.js/.json             # Backwards-compatible Math AA bundle
├── compiled_batches/               # Per-subject validated JSON batches (plus legacy Math AA SL batches)
├── raw_batches/                    # Intermediate PDF extraction batches & diagram job manifests
├── assets/pages/                   # Rendered official IB diagram PNGs (per-subject subfolders + legacy)
├── build_bundle.py                 # Multi-subject compiler & validator
├── IB_STUDY_PLATFORM_PLAYBOOK.md   # Full 4-stage PDF → IBfolio conversion playbook & lessons learned
├── AGENT_GUIDE.md                  # Quick-start contributor & sub-agent ingestion guide
├── SCHEMA.md                       # Multi-subject Problem JSON schema & deployment contract
├── tools/check_flash.cjs           # Validator for data/flash
├── server/                         # Cloudflare Worker source (worker.mjs), D1 schema & tests
└── tests/                          # Client-side progress storage & upgrade tests
```

## Automatic Deployment (GitHub Actions → Cloudflare Pages)

Pushes to `main` (excluding docs, `.github/CODEOWNERS`, `raw_batches/**`, and `tests/**`) or manual runs via **Actions → Deploy IBfolio to Cloudflare Pages → Run workflow** run [`.github/workflows/deploy-cloudflare.yml`](.github/workflows/deploy-cloudflare.yml), which:

1. Force-updates the rolling `backup/previous-main` branch to the exact commit `main` was on before the push (leaving `backup/mathfolio-v1` untouched).
2. Rebuilds question bundles (`python build_bundle.py`) and `_worker.js` (`cd server && npm ci && npm run build`) in CI, then stages only production files into `dist/`.
3. Deploys `dist/` to Cloudflare Pages (`ibfolio`, branch `main`) and runs a live smoke check against `/` and `POST /api/session`.

**Required Repository Secrets** (`Settings → Secrets and variables → Actions`):
- `CLOUDFLARE_API_TOKEN` — Cloudflare API token with **Cloudflare Pages: Edit** permission
- `CLOUDFLARE_ACCOUNT_ID` — Cloudflare Account ID

## Local Commands (Run Manually)

### Compile question bundles after adding batches
```bash
python build_bundle.py
# Or for a single subject:
python build_bundle.py --subject physics
```

### Check flash questions after editing them
```bash
node tools/check_flash.cjs        # format, codes, levels and ids
node tests/flash.cjs --data       # the same, plus mock topic coverage and the schedule
```

### Optional: owner planner link

A separate private planner can be linked for its owner. Set both values as Pages environment secrets, never in this repository:

- `OWNER_ACCOUNTS`: comma-separated account hashes that own the planner.
- `OWNER_SCHEDULE_URL`: the planner's address.

Those accounts then see **My Schedule** when signed in. It calls `POST /api/schedule-handoff`, which stores the hash of a 60-second, single-use code in the D1 table `schedule_handoff` and returns the address to open. Everyone else gets a 404 and never sees the button. Leave the values unset to turn the feature off.

### Rebuild Cloudflare Worker & run tests
```bash
cd server
npm ci
npm run build
npm test
```
