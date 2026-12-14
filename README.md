# IBfolio

An interactive multi-subject **IB Diploma Programme** study platform deployed on Cloudflare Pages, evolving Mathfolio into a unified hub for **7 IB subjects** (SL + HL), custom shareable study scopes, archetype drills, Focus Mode, timed mock exams with PDF export, and optional cross-device sync via Google Sign-In + Cloudflare D1.

## Links

- **Live Website (IBfolio):** https://mathfolio-k7x4m9.pages.dev/
- **Backup Branch (Original Mathfolio v1):** `backup/mathfolio-v1` (tag `v1-mathfolio-backup`)
- **IB Resource Archive (Google Drive):** https://drive.google.com/drive/u/0/folders/1mumAS6odjeGVxRTsAGyfSkufXbTac98J

## Subjects Supported (SL Core + HL Layer)

1. **Mathematics: Analysis & Approaches** (`math-aa`) — **460 SL problems live**, HL skeleton ready
2. **Mathematics: Applications & Interpretation** (`math-ai`) — SL & HL skeleton ready
3. **Physics** (`physics`) — Pre-2025 Topics 1–8 Core + 9–12 AHL + Options A–D skeleton ready
4. **Chemistry** (`chemistry`) — Pre-2025 Topics 1–11 Core + 12–21 AHL + Options A–D skeleton ready
5. **Biology** (`biology`) — Pre-2025 Topics 1–6 Core + 7–11 AHL + Options A–D skeleton ready
6. **Economics** (`economics`) — Units 1–4 SL & HL skeleton ready
7. **Business Management** (`business-management`) — Units 1–5 SL & HL skeleton ready

## Key Features

- **Unified Landing Page & Subject Workspaces:** Browse all 7 IB subjects from `/` with live problem counts, paper breakdowns, SL/HL quick launch, and saved custom study scopes.
- **SL Base + HL Toggle:** Enable HL mode in any subject to layer HL-only topics, HL-only papers (e.g., Paper 3), and HL problems on top of the SL base—with a distinct HL accent theme.
- **Custom Study Scopes (`+ Create`) & Shareable Links:** Build custom test/exam focus scopes by selecting specific topics, subtopics, papers, and filters directly in the UI. Each scope encodes into a tiny shareable URL token (`#/<subject>/<level>?scope=...`) stored locally and synced via Cloudflare D1 without duplicating question data.
- **Subject-Specific Paper & Question Characteristics:** Adapts filters, badges (GDC/No GDC, MCQ, Data Booklet, Essay, Case Study, Policy Paper), MCQ choice cards, and mock exam presets per subject.
- **Parallel Sub-Agent Ingestion Pipeline:** Isolated `compiled_batches/<subject-id>/` and `assets/pages/<subject-id>/` folders plus `build_bundle.py` and `AGENT_GUIDE.md` so contributors and sub-agents can populate all 1,500+ past papers in parallel.

## Repository Structure

```text
├── index.html              # IBfolio SPA entry point (Landing Page + Subject Workspaces)
├── privacy.html            # Privacy policy (/privacy)
├── subjects.js             # Canonical 7-subject registry (synced from data/subjects.json)
├── scopes.js               # Compact custom study scope link codec & matcher
├── app.js                  # Routing, Landing Page, Subject Workspace, Custom Scopes, Mock Builder
├── sync.js                 # Optional Google Sign-In & Cloudflare D1 progress + scope link sync
├── styles.css              # Light/dark + SL/HL theme tokens, responsive & print styles
├── _worker.js              # Bundled Cloudflare Pages Worker (built from server/)
├── _routes.json            # Routes /api/* to _worker.js; serves static assets directly
├── _headers                # X-Robots-Tag: noindex, nofollow
├── data/
│   ├── subjects.json       # Single source of truth for all 7 IB subjects
│   ├── catalog.js/.json    # Lightweight landing-page problem counts
│   ├── <subject-id>/       # Per-subject lazy-loaded bundle.js & all_problems.json
│   └── bundle.js/.json     # Backwards-compatible Math AA bundle
├── compiled_batches/       # Per-subject validated JSON batches (plus legacy Math AA SL batches)
├── assets/pages/           # Rendered official IB diagram PNGs (per-subject subfolders + legacy)
├── build_bundle.py         # Multi-subject compiler & validator
├── SCHEMA.md               # Multi-subject Problem JSON schema & deployment contract
├── AGENT_GUIDE.md          # Step-by-step guide for sub-agents & friends ingesting past papers
├── server/                 # Cloudflare Worker source (worker.mjs), D1 schema & tests
└── tests/                  # Client-side progress storage & upgrade tests
```

## Local Commands (Run Manually)

### Compile question bundles after adding batches
```bash
python build_bundle.py
# Or for a single subject:
python build_bundle.py --subject physics
```

### Rebuild Cloudflare Worker & run tests
```bash
cd server
npm ci
npm run build
npm test
```
