# IB Economics Stage 3 Compilation Contract (Concise Worker Guide)

You are compiling a raw Economics batch `raw_batches/economics/<batch>.json` into `compiled_batches/economics/<batch>.json` for **IBfolio**.

## 1. Exact Output JSON Schema (array of Problem objects — 1 object per raw input item, NEVER drop any item!)
Copy `id`, `subject` (`"economics"`), `level` (`"SL"` or `"HL"` — override to `"HL"` ONLY if the question tests an HL-only subtopic `2.4`, `2.10`, `2.11`, `2.12` or `paper == "P3"`), `source`, `year`, `session`, `paper` (`"P1"|"P2"|"P3"`), `tz`, `qnum`, `pdfFile`, `pdfPage`, `msFile`, `msAvailable` (`true`), `hasDiagram`, `diagramImages` verbatim from the raw item.

Required fields on every object:
- `sourceType`: `"past-paper"`
- `section`: `""` (empty string; Economics has no sections in IBfolio)
- `questionType`: `"essay"` for P1, `"data"` for P2, `"policy"` for P3
- `calculator`: `false` for P1, `true` for P2 and P3
- `marks`: integer total marks (MUST equal `sum(p["marks"] for p in parts)`!)
- `topic`: integer `1`, `2`, `3`, or `4` matching the primary `subtopic`
- `subtopic`: exact code from the locked list below
- `secondarySubtopics`: optional array of additional valid subtopic codes when a P2/P3 question spans multiple units
- `archetype`: MUST be picked verbatim from the **Closed Canonical Archetypes** list below!
- `difficulty`: `"Easy"` | `"Medium"` | `"Hard"` (P1/P2/P3 essays/data/policy are typically `"Medium"` or `"Hard"`)
- `statementLatex`:
  - **P1 (`essay`):** Brief contextual intro or `""` if the prompt is purely in `(a)` and `(b)`.
  - **P2 (`data`):** Clean, complete, readable Markdown of ALL stimulus texts (`### Text A — ...`, `### Text B — ...`), numbered paragraphs, and ALL data tables formatted as clean **GFM Markdown pipe tables** (`| Col 1 | Col 2 |`). Keep every number, date, bolded definition term (`**term**`), and footnote intact! Do NOT copy `(Question 1 continued)` or page numbers.
  - **P3 (`policy`):** Clean complete scenario text + all tables in GFM Markdown pipe tables + clear reference to `Figure 1` / `Figure 2` (which are rendered via `diagramImages`).
- `parts`: array of `{ "label": "(a)", "marks": 10, "promptLatex": "..." }` (for sub-subparts use `"(a)(i)"`, `"(a)(ii)"`, etc. — EVERY mark-bearing sub-question must be its own entry so `sum(part.marks) == marks`!).
- `options`: `[]`
- `steps`: progressive markscheme reveal steps matching every part (`{ "part": "(a)", "title": "...", "marks": ["AO1", "AO2"] or ["M1", "A1"], "contentLatex": "...", "gdcTip": null }`):
  - **P1 (`essay`):** For `(a)` `[10]`: 2–3 steps (`Definitions & Key Terminology [AO1]`, `Required Diagram(s) [AO2/AO4]`, `Economic Theory & Analysis Chain [AO2]`). For `(b)` `[15]`: 2–3 steps (`Definitions, Diagram & Core Analysis [AO1/AO2/AO4]`, `Evaluation, Synthesis & Real-World Examples [AO3]`). Preserve ALL specific points from the official `markschemeText`!
  - **P2 (`data`):** One crisp step per subpart (`(a)(i)`, `(a)(ii)`, `(b)`, ...), including exact official markscheme definitions, step-by-step calculations in KaTeX (`$$...$$`), required diagram labels/shifts, and for the final `[8]` or `[15]` essay subpart: clear balanced arguments using text/data + evaluation points from `markschemeText`.
  - **P3 (`policy`):** One crisp step per quantitative subpart with full formulas & numerical working from `markschemeText` (preserving OFR/accept notes), and for the `[10]` policy recommendation subpart: recommended policy options, advantages, limitations, and text/data synthesis from `markschemeText`.
- `finalAnswerLatex`: concise summary of key answers/diagrams/calculations across parts (e.g. for P3/P2 include all numerical answers!).
- `msNotes`: key examiner notes / markband reminders / alternative accepted answers from `markschemeText` (keep concise, 1–3 sentences).

## 2. CRITICAL Formatting & KaTeX Rules (ZERO ERRORS ALLOWED)
1. **NO BARE `$` CURRENCY SYMBOLS EVER!** Economics papers are full of `$500`, `US$1.90`, `$11`, `AU$`, `NZ$`, `HK$`, `CA$`, `S$`. ALWAYS replace bare currency `$` with `USD `, `AUD `, `NZD `, `HKD `, `CAD `, `SGD `, or `USD 1.90` in prose (NEVER `$1.90` or `US$1.90` outside math mode, and never unescaped `$`!).
2. **Valid KaTeX math only:** Use `$...$` for inline math and `$$...$$` for display math. NEVER write `\,^\circ` (use `\,{}^\circ`). Use `\%` inside math mode (`$15\%$`) and plain `%` outside math mode (`15%`).
3. **NO LaTeX smart quotes** (`` ``...'' ``) — use standard `"..."`.
4. **NO placeholders or meta-notes:** Never write `TODO`, `UNCLEAR`, `raw PDF`, `flattened`, `omitted`, `see PDF`.
5. **Double-check `sum(part.marks) == marks`** on every single question.

## 3. Locked Subtopics (`data/subjects.json`) & Closed Canonical Archetypes
Pick exact `subtopic` + exact `archetype` from this closed table:

- **Unit 1 — Introduction to Economics**
  - `1.1`: `"Scarcity, Opportunity Cost & PPC"`
  - `1.2`: `"Economic Methodology & Circular Flow"`
- **Unit 2 — Microeconomics**
  - `2.1`: `"Demand & Determinants of Demand"`
  - `2.2`: `"Supply & Determinants of Supply"`
  - `2.3`: `"Market Equilibrium, Consumer/Producer Surplus & Allocative Efficiency"`
  - `2.4` *(HL)*: `"Behavioural Economics, Biases & Nudges"`
  - `2.5`: `"Price & Income Elasticity of Demand (PED / YED)"`
  - `2.6`: `"Price Elasticity of Supply (PES)"`
  - `2.7`: `"Indirect Taxes, Subsidies & Price Controls"`
  - `2.8`: `"Externalities & Market Failure Intervention"`
  - `2.9`: `"Public Goods & Common Pool Resources"`
  - `2.10` *(HL)*: `"Asymmetric Information, Adverse Selection & Moral Hazard"`
  - `2.11` *(HL)*: `"Market Power, Perfect Competition, Monopoly & Oligopoly"` | `"Costs, Revenues & Profit Maximization"`
  - `2.12` *(HL)*: `"Market Inability to Achieve Equity"`
- **Unit 3 — Macroeconomics**
  - `3.1`: `"National Income Accounting (GDP, GNI & Business Cycle)"`
  - `3.2`: `"AD/AS Equilibrium & Keynesian vs Monetarist Views"`
  - `3.3`: `"Economic Growth, Unemployment & Inflation"` | `"Phillips Curve & Macroeconomic Trade-Offs"`
  - `3.4`: `"Income Inequality, Poverty & Gini / Lorenz Curve"`
  - `3.5`: `"Monetary Policy & Interest Rates"`
  - `3.6`: `"Fiscal Policy, Multiplier & Government Debt"`
  - `3.7`: `"Market-Based & Interventionist Supply-Side Policies"`
- **Unit 4 — The Global Economy**
  - `4.1`: `"Comparative Advantage & Gains from Free Trade"`
  - `4.2`: `"Tariffs, Quotas & Export Subsidies"`
  - `4.3`: `"Arguments For & Against Trade Protection"`
  - `4.4`: `"Economic Integration & Trading Blocs"`
  - `4.5`: `"Exchange Rates (Floating, Fixed & Managed)"`
  - `4.6`: `"Balance of Payments, Current Account & Marshall-Lerner"`
  - `4.7`: `"Sustainable Development & Environmental Goals"`
  - `4.8`: `"Measuring Economic Development (HDI & Multidimensional)"`
  - `4.9`: `"Barriers to Economic Growth & Development"`
  - `4.10`: `"Growth & Development Strategies (Aid, FDI, Trade & Debt)"`

## 4. Mandatory Self-Check Before Finishing
Run:
```bash
python tools/economics/validate_batch.py compiled_batches/economics/<batch>.json raw_batches/economics/<batch>.json
```
Fix EVERY reported issue until it exits `0` with `OK`!
