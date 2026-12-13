# IB Math AA SL Study Platform — Shared Data Contract (`SCHEMA.md`)

All compiled backend data merges into:
- `data/all_problems.json` (array of Problem objects + metadata)
- `data/bundle.js` (`window.IB_MATH_PLATFORM_DATA = { meta, topics, archetypes, problems, mockPresets }`) — so the app works seamlessly both via `file://` (double-clicking `index.html`) AND via HTTP!

## Preserving progress across releases

Keep the same production hostname and preserve each published `id` across edits, reordering, scope changes, and temporary removals. Never recycle IDs. For an unavoidable rename, set the optional `progressId` to the original published ID and retain it on every subsequent release. Both fields must be unique within their respective sets and use 1–128 ASCII letters, digits, dots, underscores or hyphens. The compiler rejects missing or duplicate IDs.

The browser reads legacy `mathfolio.saved` and `mathfolio.done` arrays. Each new mark is stored separately as `mathfolio.progress.v1.<saved|done>.<progressId>`. A stored zero overrides legacy marks. Keep these keys independent of the dataset and release version. Backup format v1 stores both lists including temporarily absent questions. Import adds to the current lists.

Run `node tests/progress.cjs` with Chrome and `playwright-core` available. For the first upgrade, an optional argument points to the legacy `app.js` so the test uses its actual save buttons. When deploying through the Pages API, supply the existing `_headers` as its own multipart file field and verify `X-Robots-Tag: noindex, nofollow` on production. The asset manifest alone does not apply the header.

## Google sign-in and Pages releases

The live site uses the existing Cloudflare Pages project `mathfolio-k7x4m9` on branch `main`. Its production D1 binding `DB` points to `mathfolio-progress`. The public web client ID is the Pages environment variable `GOOGLE_CLIENT_ID`. Keep the site's exact HTTPS origin authorized in Google Auth Platform. No Google client secret belongs in this project.

- In `server/`, run `npm ci`, `npm test` and `npm run build` with Node 24+ and Chrome. Use `worker.mjs` as source. The build creates `../_worker.js` with the production verifier. `schema.sql` initializes new databases. Keep the existing database across deployments.
- Publish only `index.html`, `privacy.html`, `app.js`, `sync.js`, `styles.css`, `data/bundle.js`, `data/all_problems.json` and the images under `assets/pages/` in the asset manifest. Include `_worker.js` (module), `_routes.json` and `_headers` as separate multipart files on **every** Pages deployment. Omitting the Worker disables sign-in. Never publish the server source, packages or tests.
- Run `node live.cjs` from `server/` after deployment. It uses a fresh browser profile and checks the Google button and guest paths without granting Google access. `test.mjs` runs the full application with two isolated Chrome contexts, a local SQLite database and locally signed test identities.
- `sync.js` loads Google Identity Services only when the sign-in dialog opens. Signed-in edits persist in a separate per-account outbox until acknowledged. A revision-checked update merges individual edits and keeps explicit removals. The latest client timestamp adjusted to server time wins for each flag. Switching accounts does not move outstanding edits into a new account. Guests can opt out of seeding their new account with local marks.
- The standalone file and local ZIP keep local progress only. Use the hosted URL on each device for sync.
- Only bookmarks and completed questions sync. The theme lives in `mathfolio.theme` in each browser. The server ignores legacy theme edits so older tabs can still submit mixed batches. Progress loads on sign-in or page load and refreshes on tab return, reconnect and **Sync now**. Edits are batched after 300 ms. Failed edits remain queued for the next event. There is no periodic polling.

## Problem Object Schema
Every item in `problems` MUST follow this exact JSON shape:

```json
{
  "id": "2025-May-P2-1-Q4",
  "source": "2025 May P2 TZ1 · Q4",
  "sourceType": "past-paper",
  "year": 2025,
  "session": "May",
  "paper": "P2",
  "tz": "TZ1",
  "qnum": 4,
  "section": "A",
  "marks": 6,
  "calculator": true,
  "topic": 1,
  "topicName": "Number & Algebra",
  "subtopic": "SL 1.4",
  "subtopicName": "Financial Applications",
  "archetype": "Compound Interest & Doubling Time",
  "difficulty": "Medium",
  "pdfFile": "2025-May-P2-1.pdf",
  "pdfPage": 6,
  "msFile": "2025-May-P2-1-MS.pdf",
  "msAvailable": true,
  "hasDiagram": false,
  "diagramImages": [],
  "statementLatex": "Introductory problem text with clean KaTeX math ($...$ inline, $$...$$ display).",
  "parts": [
    { "label": "(a)", "marks": 3, "promptLatex": "Find the value of $r$." },
    { "label": "(b)", "marks": 3, "promptLatex": "Find the year in which..." }
  ],
  "steps": [
    {
      "part": "(a)",
      "title": "Set up effective annual multiplier",
      "marks": ["M1", "A1"],
      "contentLatex": "Substitute $k=4$ into $r = \\left(1 + \\frac{5.5}{400}\\right)^4 = 1.05614\\dots$",
      "gdcTip": "Optional GDC tip (or null)"
    }
  ],
  "finalAnswerLatex": "(a) $r = 1.056$ &nbsp; (b) $2032$",
  "msNotes": "Optional official IB markscheme note (FT, AG, N2, domain check, etc.) or empty string"
}
```

## Valid Topic & Subtopic Codes (Ms Wilson's Official `AA Standards 2021.pdf`)
- **Topic 1 — Number & Algebra:**
  - `SL 1.1` Scientific Notation & Standard Form
  - `SL 1.2` Arithmetic Sequences & Series
  - `SL 1.3` Geometric Sequences & Series
  - `SL 1.4` Financial Applications (Compound Interest & Depreciation)
  - `SL 1.5` Introduction to Exponents & Logarithms
  - `SL 1.6` Simple Deductive Proof
  - `SL 1.7` Laws of Exponents & Logarithms
  - `SL 1.8` Sum of Infinite Geometric Sequences
  - `SL 1.9` Binomial Theorem
- **Topic 2 — Functions:**
  - `SL 2.1` Straight Lines
  - `SL 2.2` Functions, Domain & Range
  - `SL 2.3` Graphs of Functions
  - `SL 2.4` Key Features of Graphs & Intersections
  - `SL 2.5` Composite & Inverse Functions
  - `SL 2.6` Quadratic Functions
  - `SL 2.7` Quadratic Equations, Inequalities & Discriminant
  - `SL 2.8` Reciprocal & Simple Rational Functions (Asymptotes)
  - `SL 2.9` Exponential & Logarithmic Functions
  - `SL 2.10` Solving Equations Graphically & Analytically
  - `SL 2.11` Transformations of Graphs
- **Topic 3 — Geometry & Trigonometry:**
  - `SL 3.1` 3D Geometry, Distance, Midpoint & Solids
  - `SL 3.2` Sine Rule, Cosine Rule & Area of a Triangle
  - `SL 3.3` Applications of Trigonometry (Bearings, Elevation/Depression)
  - `SL 3.4` Radians, Arc Length & Sector Area
  - `SL 3.5` Unit Circle, Exact Trig Values & Ambiguous Case
  - `SL 3.6` Trigonometric Identities & Double-Angle Formulae
  - `SL 3.7` Circular Functions & Sinusoidal Modelling
  - `SL 3.8` Solving Trigonometric Equations
- **Topic 4 — Statistics & Probability:**
  - `SL 4.1` Sampling, Populations & Outliers
  - `SL 4.2` Histograms, Cumulative Frequency & Box Plots
  - `SL 4.3` Mean, Median, Variance, Standard Deviation & Shifts
  - `SL 4.4` Linear Correlation & Regression ($y$ on $x$)
  - `SL 4.5` Basic Probability & Expected Occurrences
  - `SL 4.6` Venn Diagrams, Tree Diagrams & Combined Events
  - `SL 4.7` Discrete Random Variables & Expected Value
  - `SL 4.8` Binomial Distribution
  - `SL 4.9` Normal Distribution & Inverse Normal
  - `SL 4.10` Regression Line $x$ on $y$
  - `SL 4.11` Formal Conditional Probability & Independence
  - `SL 4.12` Standardization ($z$-scores) & Unknown $\mu, \sigma$
  - `SL 4.13` Bayes' Theorem (up to 3 events)
- **Topic 5 — Calculus:**
  - `SL 5.1` Limits & Derivative as Gradient
  - `SL 5.2` Increasing & Decreasing Functions
  - `SL 5.3` Differentiation of Polynomials
  - `SL 5.4` Tangents & Normals
  - `SL 5.5` Introduction to Integration & Definite Integrals
  - `SL 5.6` Differentiation Rules (Chain, Product, Quotient; $\sin, \cos, e^x, \ln x$)
  - `SL 5.7` Second Derivative & Graphical Behaviour ($f, f', f''$)
  - `SL 5.8` Local Extrema, Optimization & Points of Inflection
  - `SL 5.9` Kinematics ($s, v, a$, Displacement & Total Distance)
  - `SL 5.10` Indefinite Integration & Substitution / Inspection
  - `SL 5.11` Definite Integrals & Area Under / Between Curves

## Critical Formatting Rules for Backend Compilers
1. **Valid JSON escaping:** Double-escape LaTeX backslashes in JSON (`\\frac`, `\\ln`, `\\left`, `\\right`, `\\sqrt`, `\\sum`, `\\int`, `\\binom`, `\\le`, `\\ge`, `\\ne`, `\\theta`, `\\pi`).
2. **Never leave bare `$` currency symbols in prose:** Write `USD 5000` or `€5000` or `\\$` inside math mode so KaTeX never mis-pairs currency `$` with math delimiters!
3. **Never fabricate missing answers:** Only write official markscheme steps when the MS is provided. If any question lacks an official MS, set `"msAvailable": false` and `"steps": []`.
4. **Diagram paths:** If the raw batch entry lists `"diagramImages": ["assets/pages/..."]`, preserve that exact array and set `"hasDiagram": true`!
