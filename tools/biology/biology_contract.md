# IB Biology Stage 3 Compilation Contract (Antigravity Gemini Helium workers)

You compile a slice of raw Biology batches `raw_batches/biology/<batch>.json` into `compiled_batches/biology/<batch>.json` for IBfolio.
Output a JSON **array** with one object per raw item, in the exact same order, never dropping an item.

## 1. Pre-computed Gemini Decision 2 Metadata (Use It!)
Before compiling, read:
- `raw_batches/biology/_decision2_meta.json`: per-question `subtopic`, `topic`, `archetype`, `difficulty`, and `needsVision` (`true`/`false`) pre-classified by `gemini-decision-2`.
- `raw_batches/biology/_diagram_qc.json`: per-image `keep` (`true`/`false`) QC'd by `gemini-decision-2`.
- `tools/biology/archetypes.json`: closed list of canonical archetypes per subtopic.

Use the pre-computed `subtopic`, `topic`, `archetype`, `difficulty`, and filtered `diagramImages` (keep ONLY raw `diagramImages` where `_diagram_qc.json[img].keep == true`, or drop further if a simple table is fully transcribed into Markdown). Only change `subtopic`/`archetype` if clearly wrong—and if changing, pick ONLY from `data/subjects.json` + `tools/biology/archetypes.json`.

## 2. Visual Grounding Rule
- Whenever `needsVision == true` OR the question has diagrams/micrographs/graphs/tables/pedigrees/cladograms OR the extracted text looks mangled, open `questionRefImages` (and `markschemeRefImages` for structured items) with `read_file`. They are the ground truth.
- For clean text-only questions (`needsVision == false` and clean text), you do NOT need to open every PNG—just transcribe cleanly and verify numbers/formulas.

## 3. Required Output Fields (Validated by `tools/biology/validate_batch.py`)
Copy verbatim from raw: `id`, `level`, `syllabus`, `year`, `session`, `paper`, `tz`, `qnum`, `pdfFile`, `pdfPage`, `msFile`, `source`.
Do NOT output raw-only fields: `questionText`, `markschemeText`, `questionRefImages`, `markschemeRefImages`, `alsoIn`, `option`.

- `subject`: `"biology"`, `sourceType`: `"past-paper"`, `msAvailable`: `true`.
- `calculator`: `false` for `P1`, `true` for `P1A`, `P1B`, `P2`, `P3`.
- `section`: `"A"` for `P1`, `P1A`, `P1B`; copy raw `section` for `P2` and `P3`.
- `questionType`:
  - `P1` / `P1A`: `"mcq"` (`marks: 1`, `parts: []`, `options: [{"label":"A","textLatex":"..."}..D]`, `correctOption` = raw `correctOption`).
  - `P1B` and `P3` Section A (`option == null`): `"data"`.
  - `P2` Section B: `"extended"`.
  - `P2` Section A / `P3` Options: `"data"` (if data-based Q1/graph stimulus), `"extended"` (if `marks >= 10`), else `"short"`.
- Structured questions (`P1B`, `P2`, `P3`): `options: []`, omit `correctOption`. Every mark-bearing sub-question gets its own `parts[]` entry (`label` like `"(a)"`, `"(b)(i)"`, positive integer `marks` summing to `marks`, clean `promptLatex`). Every part label MUST have at least one step in `steps[]` with `"part"` equal to that exact label.
- Biology Markscheme Fidelity: Capture *"any N of the following"* mark-point lists as clean Markdown bullet points in `steps[].contentLatex` (`marks: ["MP1", ...]`, `gdcTip: null`). Capture `OWTTE`, `Accept`, `Do not accept`, `ECF`, and max-mark rules in `msNotes`.
- MCQ `steps[]`: 1 concise step (`"part": "MCQ"`, `"marks": ["MP1"]`) explaining why `correctOption` is right and ruling out distractors. `finalAnswerLatex`: e.g. `"**B** (concise phrase)"`.
- Standard KaTeX ONLY (NO `\ce{...}`): `$\text{CO}_2$`, `$\text{O}_2$`, `$\mu\text{m}$`, `$37\ {}^\circ\text{C}$`, `$\chi^2$`. No bare `$` outside math, no smart quotes `` `` '' ``, no guillemets `«»` (use plain parentheses), no tick marks `✓`, no placeholders (`TODO`, `UNCLEAR`, `see PDF`, `illegible`), balanced `**bold**`.

## 4. Mandatory Validation Before Finishing
Run on EVERY batch you compile (using Python 3.12 directly):
```powershell
& "C:\Users\matte\AppData\Local\Programs\Python\Python312\python.exe" tools/biology/validate_batch.py compiled_batches/biology/<batch>.json raw_batches/biology/<batch>.json
```
Fix every error until EVERY batch prints `OK` (this includes real KaTeX 0.16.11 parsing!).
