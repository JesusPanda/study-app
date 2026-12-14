# Study App (Mathfolio)

An interactive **IB Mathematics: Analysis & Approaches SL** study platform deployed on Cloudflare Pages, featuring 460 compiled past-paper and Questionbank problems, official step-by-step markschemes, archetype drills, a custom mock exam builder with PDF export, and optional cross-device progress sync via Google Sign-In.

## Links

- **Live Website (Mathfolio):** https://mathfolio-k7x4m9.pages.dev/
- **Source Files & PDFs (Google Drive — `study-app`):** https://drive.google.com/drive/folders/1gAtiXRnqy_wGXg-dBhtZ12BHP7S_x_4k?usp=drive_link

## Features

- **460 Real IB Math AA SL Problems:** Compiled from 44 official 2021–2026 Paper 1 & Paper 2 exams (all with official markschemes) plus curated Topic 1 & 2 Questionbank items, with 307 rendered diagram PNGs and KaTeX math rendering.
- **Syllabus & Test Scope Filtering:** Full Topic 1–5 syllabus tree (`SL 1.1`–`5.11`), Monday P2 focused scope, Paper 1/2, Section A/B, year, difficulty, archetype, and instant search filters.
- **Archetype Guides & Mock Exam Builder:** Practice by canonical exercise type or generate timed mocks with ManageBac-style scoring and print/PDF export (exam-only or with markschemes).
- **Resilient Progress & Cross-Device Sync:**
  - Works out of the box in **Guest Mode** (stored locally in the browser with multi-tab sync and JSON backup/restore).
  - Optional **Sign in with Google** syncs bookmarks and completed questions across devices using Cloudflare Pages Functions + Cloudflare D1.

## Architecture

- **Frontend (Cloudflare Pages):** Static HTML/CSS/JS (`index.html`, `styles.css`, `app.js`, `sync.js`, `privacy.html`) + compiled question data (`data/bundle.js`) + diagram images (`assets/pages/`).
- **Backend API (Cloudflare Pages Worker):** `_worker.js` built from `server/worker.mjs` and `server/production.mjs`, routed strictly to `/api/*` via `_routes.json` so static assets incur zero Worker invocations.
- **Database (Cloudflare D1):** Schema defined in `server/schema.sql` (`sessions` and `progress` tables).
- **Authentication:** Google Identity Services ID token verification (`jose` JWKS) with HTTP-only session cookies.

## Repository Structure

```text
├── index.html              # Main application entry point
├── privacy.html            # Privacy policy page (/privacy)
├── app.js                  # Core UI, filtering, KaTeX rendering, mock builder, local progress
├── sync.js                 # Optional Google Sign-In & Cloudflare D1 progress sync client
├── styles.css              # Light/dark theme and print/PDF styles
├── _worker.js              # Bundled Cloudflare Pages Worker (built from server/)
├── _routes.json            # Routes /api/* to _worker.js; serves everything else statically
├── _headers                # Security & indexing headers (X-Robots-Tag: noindex, nofollow)
├── assets/pages/           # Rendered official IB diagram PNGs (307 images)
├── data/                   # Built question bundles (bundle.js, all_problems.json)
├── compiled_batches/       # Validated problem JSON batches merged by build_bundle.py
├── raw_batches/            # Intermediate extraction batches
├── build_bundle.py         # Compiles & validates batches into data/bundle.js
├── SCHEMA.md               # Problem JSON schema documentation
├── server/                 # Cloudflare Worker source, D1 schema, build script & tests
│   ├── worker.mjs          # API routes (/api/google, /api/login, /api/session, /api/progress, /api/logout)
│   ├── production.mjs      # Production worker entry point
│   ├── schema.sql          # Cloudflare D1 SQLite schema
│   ├── test.mjs            # Server & auth/sync integration tests
│   └── live.cjs            # Live production verification script
└── tests/                  # Client-side progress storage & upgrade tests
```

## Local Development & Build

### Rebuild question data bundle
```bash
python3 build_bundle.py
```

### Build Cloudflare Worker & run tests
```bash
cd server
npm ci
npm run build
npm test
```

### Environment Variables (Cloudflare Pages)
- `DB` — Cloudflare D1 database binding initialized with `server/schema.sql`
- `GOOGLE_CLIENT_ID` — Google OAuth 2.0 Web Client ID for Sign in with Google

## Source Archive

All source PDFs and reference materials used to compile this platform (`past-papers/`, `questionbank-topics/`, and `resources/`) are stored in the linked Google Drive folder:
https://drive.google.com/drive/folders/1gAtiXRnqy_wGXg-dBhtZ12BHP7S_x_4k?usp=drive_link
