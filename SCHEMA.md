# IBfolio Multi-Subject Study Platform — Shared Data Contract (`SCHEMA.md`)

IBfolio unifies **8 IB Diploma subjects** (each supporting **SL** base + **HL** extensions layered on top) under a single Cloudflare Pages deployment (`mathfolio-k7x4m9.pages.dev`).

## Compiled Outputs

Running `python build_bundle.py` (or `python build_bundle.py --subject <id>`) merges `compiled_batches/<subject-id>/*.json` (plus legacy root `compiled_batches/*.json` for `math-aa`) into:

- `subjects.js` — synced from `data/subjects.json` (canonical metadata, papers, SL/HL syllabus trees, grade boundaries).
- `data/catalog.json` & `data/catalog.js` (`window.IBFOLIO_CATALOG`) — lightweight problem counts per subject × level for the Landing Page.
- `data/<subject-id>/all_problems.json` & `data/<subject-id>/bundle.js` (`window.IBFOLIO_BUNDLES[subjectId]`) — lazy-loaded per-subject questionbank bundles, compatible with both HTTP(S) and `file://`.
- `data/all_problems.json` & `data/bundle.js` — backwards-compatible Math AA bundle (`window.IB_MATH_PLATFORM_DATA`).

## Supported Subject IDs

| Subject ID | Course | Syllabus Structure | Papers (SL / HL) |
| --- | --- | --- | --- |
| `math-aa` | Mathematics: Analysis & Approaches | Topics 1–5 (`SL 1.1`–`5.11` + `AHL 1.10`–`5.19`) | P1 (No GDC), P2 (GDC), P3 (HL Investigation) |
| `math-ai` | Mathematics: Applications & Interpretation | Topics 1–5 (`SL 1.1`–`5.8` + `AHL 1.9`–`5.18`) | P1 (Short GDC), P2 (Extended GDC), P3 (HL Investigation) |
| `physics` | Physics (Pre-2025 Numbered) | Topics 1–8 Core + 9–12 AHL + Options A–D | P1 (MCQ · No Calc), P2 (Structured), P3 (Practical & Option) |
| `chemistry` | Chemistry (Pre-2025 Numbered) | Topics 1–11 Core + 12–21 AHL + Options A–D | P1 (MCQ · No Calc), P2 (Structured), P3 (Practical & Option) |
| `biology` | Biology (Pre-2025 Numbered) | Topics 1–6 Core + 7–11 AHL + Options A–D | P1 (MCQ), P2 (Data & Extended), P3 (Practical & Option) |
| `ess` | Environmental Systems and Societies (first assessment 2026) | Topics 1–8, plus HL lenses (`HL.a`–`HL.c`) | P1 (Case Study), P2 (Short Answer, Data & Structured Essays) |
| `economics` | Economics (2022 Syllabus) | Units 1–4 (`1.1`–`4.10`, HL subtopics marked) | P1 (Essay), P2 (Data Response), P3 (HL Policy & Quant) |
| `business-management` | Business Management | Units 1–5 (`1.1`–`5.9`, HL subtopics marked) | P1 (Case Study), P2 (Structured & Quant), P3 (HL Social Enterprise) |

For ESS, the compiler uses 9 as an internal key for the unnumbered HL lenses group. Use `HL.a` for law, `HL.b` for economics and `HL.c` for ethics. Tag HL extensions within topics 2–8 with `"level": "HL"` and their usual numeric subtopic code.

## Preserving Progress & Custom Study Scopes Across Releases

- Keep the existing Cloudflare Pages hostname (`mathfolio-k7x4m9.pages.dev`) and preserve every published `id` globally across all subjects. Never recycle IDs.
- Existing Math AA SL IDs (`2025-May-P2-1-Q4`, `QB-...`) remain untouched. **All newly compiled questions for Math AA HL and the other subjects MUST prefix their ID with a short subject/level tag** (e.g., `phys-2023-May-P2-TZ1-Q4`, `chem-hl-2022-Nov-P1-Q12`, `bio-2021-May-P2-TZ2-Q3`, `econ-2023-May-P3-Q1`, `bm-2024-May-P2-Q2`, `math-ai-2024-May-P1-TZ1-Q5`, `math-aa-hl-2024-May-P3-TZ1-Q1`).
- IDs and `progressId` values must be globally unique across ALL subjects and match `^[A-Za-z0-9._-]{1,128}$`.
- Browser storage preserves legacy `mathfolio.saved` / `mathfolio.done`, individual marks `mathfolio.progress.v1.<saved|done>.<progressId>`, and compact custom study scopes `mathfolio.progress.v1.scope.<scopeId>`.
- Custom study scopes encode into compact URL-safe tokens (`s1.<base64url>`, ≤ 512 chars) via `scopes.js`. Only that compact link token is synced to Cloudflare D1 (`scope.<scopeId>`), and the same token can be shared as a URL (`#/<subject>/<level>?scope=<token>`) between any accounts.

## Cloudflare Pages & Worker Deployment

- Source Worker: `server/worker.mjs` (compiled to `../_worker.js` via `cd server && npm ci && npm run build`).
- Supports `saved.*`, `done.*` (boolean), `scope.*` (compact token string ≤ 512 chars or `false` deletion tombstone) `flash.*` (packed flash question and drill progress, merged per question) and `review.*` (one packed exam question result), up to 25,000 keys per account.
- Deploy all static frontend files (`index.html`, `privacy.html`, `app.js`, `styles.css`, `sync.js`, `subjects.js`, `scopes.js`, `flash.js`, `study/**`, `data/**`, `assets/pages/**`) plus `_worker.js`, `_routes.json`, and `_headers`.

## Flash Questions

Flash questions (`#/flash`) are short theory questions answered on a phone without pen, paper or calculator. They are original, not taken from past papers. Each subject has one file, `data/flash/<subject-id>.json`, with one question per line:

```json
{"subject":"physics","topics":{
"A.4":[
{"n":1,"l":"HL","d":1,"t":"recall","k":"torque-definition","q":"...","a":"...","e":"..."},
{"n":2,"l":"HL","d":2,"t":"choice","k":"moment-of-inertia","q":"...","o":["right","wrong","wrong","wrong"],"e":"..."}
]
}}
```

| Field | Meaning |
| :--- | :--- |
| `n` | Permanent number inside the subtopic. Progress is stored against it, so **never renumber or reuse one**, even after deleting a question. |
| `l` | `SL` (shown to SL and HL) or `HL` (HL only). |
| `d` | 1 easy (recall), 2 medium (understanding), 3 hard (deeper knowledge and reasoning, never longer working). |
| `t` | `choice` (tap an option) or `recall` (think, reveal, mark yourself). |
| `k` | Short name of the idea tested. |
| `q`, `e` | Question and explanation, with `$...$` for math. |
| `o` | For `choice`: the options, **with the right one first**. The app shuffles them. True or false questions use exactly two and keep a fixed order. |
| `a` | For `recall`: the model answer. |

- To add a subject, create its file, then add its id to `subjects` in `flash.js`. The server accepts the key without changes if the subject and codes follow the existing pattern.
- Run `node tools/check_flash.cjs` and `node tests/flash.cjs` afterwards. The validator checks the format, not whether an answer is right. Have someone (or another model) answer every question without seeing the key and look at each disagreement.
- Progress is packed per subtopic under `flash.<subject-id>.<code>` (spaces become `_`). The format and the merge rule live in `flash.js` and are repeated in `server/worker.mjs`, so change both together.

## Question Results

Every exam question can record how it went. Results live under `review.<progressId>` as one packed row, described in `study/review.js`, and sync like bookmarks (the newest one wins). `server/worker.mjs` checks the same format, so change both together.

## Study Pages

`study/` holds pages that plug into `app.js` without touching it. Each file registers `window.IBfolioPages.<route>` and answers to `#/<route>/...`:

| Member | Meaning |
| :--- | :--- |
| `title` | Used for the browser tab. |
| `init(kit)` | Called once. `kit` (end of `app.js`) holds everything the page may use. |
| `open(args,query,current)` | Draw the page. `args` are the path pieces after the route. After every `await`, stop if `current()` is false. |
| `action(name,value,button)` | A click on `data-action="<route>-<name>"`. |
| `change(el)`, `input(el)`, `key(event)` | Form changes, typing and key presses on the page. |
| `progressChanged()` | Another device, tab or sign-in changed saved progress. Never swap a question being answered. |
| `close()` | The student left. Stop timers. |

## Drills

Drills (`#/drills`) practise one exam skill at a time. Each subject has `data/drills/<subject-id>.json`, shaped like a flash file: `{"subject":"biology","topics":{"B2.1":[ ...one drill per line... ]}}`. They are original, never copied from past papers or markschemes.

Every drill has `n`, `l`, `d` and `k` exactly as flash questions do (**`n` is permanent**), plus `t` (type), `g` (skill), `q` (question) and `e` (explanation).

| `t` | Extra fields | What the student does |
| :--- | :--- | :--- |
| `pick` | `o`: 3 or 4 options, **right one first** | Taps one. The app shuffles them. |
| `mistake` | `lines`: 3 to 8 lines of working, `bad`: position of the first wrong line (from 0), `fix`: that line corrected | Taps the wrong line. |
| `order` | `steps`: 3 to 7, in the right order | Puts shuffled steps in order. Only one order may be right. |
| `label` | `fig`, `labels`: label 1 first, optional `x`: 1 to 4 wrong labels | Matches names to the numbers on the figure. |
| `check` | `points`: 2 to 10 things a good answer has; optional `fig` (model diagram), `minutes`, `marks` | Answers on paper, then ticks the points they had. |
| `number` | `gen`: a generator in `study/numbers.js`; no `q` or `e` | Types a number. New values every time. |

`g` is one of `method`, `mistake`, `equation`, `predict`, `facts`, `order`, `label`, `answer`, `diagram`, `chain`, `essay`, `numbers`.

Figures are original SVG files in `data/drills/fig/<fig>.svg`, drawn for a white background, with a `viewBox`, plain text and no scripts or links. For `label`, number each part with a visible marker that carries `data-mark="1"`, `data-mark="2"` and so on.

- Progress is packed like flash progress, under `flash.drill-<subject-id>.<code>`, so the server needs no change for a new subject.
- Run `node tools/check_drills.cjs` and `node tests/drills.cjs` afterwards, and have every new drill answered blind by a second model or person.

## Problem Object Schema

Every item in `compiled_batches/<subject-id>/*.json` MUST follow this JSON shape:

```json
{
  "id": "phys-2023-May-P2-TZ1-Q4",
  "subject": "physics",
  "level": "SL",
  "source": "2023 May P2 TZ1 · Q4",
  "sourceType": "past-paper",
  "year": 2023,
  "session": "May",
  "paper": "P2",
  "tz": "TZ1",
  "qnum": 4,
  "section": "A",
  "questionType": "short",
  "marks": 7,
  "calculator": true,
  "topic": 2,
  "subtopic": "2.3",
  "archetype": "Conservation of Mechanical Energy",
  "difficulty": "Medium",
  "pdfFile": "2023-May-P2-TZ1.pdf",
  "pdfPage": 5,
  "msFile": "2023-May-P2-TZ1-MS.pdf",
  "msAvailable": true,
  "hasDiagram": true,
  "diagramImages": ["assets/pages/physics/2023-May-P2-TZ1_p5.png"],
  "statementLatex": "A block of mass $m = 2.0\\text{ kg}$ slides down a frictionless ramp...",
  "parts": [
    { "label": "(a)", "marks": 3, "promptLatex": "Calculate the speed at the bottom." },
    { "label": "(b)", "marks": 4, "promptLatex": "Explain how the motion changes with friction." }
  ],
  "options": [],
  "steps": [
    {
      "part": "(a)",
      "title": "Equate gravitational potential energy to kinetic energy",
      "marks": ["M1", "A1", "A1"],
      "contentLatex": "$$mgh = \\frac{1}{2}mv^2 \\implies v = \\sqrt{2gh}$$",
      "gdcTip": null
    }
  ],
  "finalAnswerLatex": "(a) $v = 6.26\\text{ m s}^{-1}$",
  "msNotes": "Award full credit for energy or SUVAT approach."
}
```

### Optional Multiple-Choice (`options`) Field (Physics, Chemistry, Biology Paper 1)

For Paper 1 MCQ items (`"questionType": "mcq"`, `"marks": 1`), provide `"options"` and omit or leave `"parts": []`:

```json
{
  "id": "phys-2023-May-P1-TZ1-Q12",
  "subject": "physics",
  "level": "SL",
  "paper": "P1",
  "questionType": "mcq",
  "marks": 1,
  "calculator": false,
  "topic": 4,
  "subtopic": "4.2",
  "statementLatex": "A transverse wave travels with speed $340\\text{ m s}^{-1}$ and frequency $170\\text{ Hz}$. What is its wavelength?",
  "parts": [],
  "options": [
    { "label": "A", "textLatex": "$0.50\\text{ m}$" },
    { "label": "B", "textLatex": "$2.0\\text{ m}$" },
    { "label": "C", "textLatex": "$170\\text{ m}$" },
    { "label": "D", "textLatex": "$5.8 \\times 10^4\\text{ m}$" }
  ],
  "correctOption": "B",
  "steps": [
    { "part": "MCQ", "title": "Apply the wave equation", "marks": ["A1"], "contentLatex": "$$\\lambda = \\frac{v}{f} = \\frac{340}{170} = 2.0\\text{ m}$$", "gdcTip": null }
  ],
  "finalAnswerLatex": "**B** ($2.0\\text{ m}$)"
}
```

## Critical Formatting Rules for Compilers & Sub-Agents

1. **Valid JSON escaping:** Double-escape LaTeX backslashes (`\\frac`, `\\ln`, `\\left`, `\\right`, `\\sqrt`, `\\Delta`, `\\theta`).
2. **Never leave bare `$` currency symbols in prose:** Use `USD 5000`, `EUR 5000`, or `\\$` inside math mode so KaTeX never mis-pairs currency `$` with math delimiters.
3. **Never fabricate missing markschemes:** If an official MS is unavailable, set `"msAvailable": false` and `"steps": []`.
4. **SL vs HL tagging:** Set `"level": "SL"` for SL core questions and `"level": "HL"` for HL-only questions (HL subtopics or HL-only Paper 3 automatically default to `"HL"` in `build_bundle.py`).
5. **Diagram paths:** Save rendered diagrams under `assets/pages/<subject-id>/` and reference relative paths in `"diagramImages"`.
