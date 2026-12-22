# Math AA HL ingestion progress

Source: Google Drive folder "Math AA HL" (80 papers, 68 with markscheme; see `_inventory.md`).
Pipeline: `tools/math_aa_hl/` (helpers in `common.py`, one module per paper in `papers/`, one build script per batch,
real KaTeX gate in `katex_gate.cjs`). Run: `python3 tools/math_aa_hl/build_p3_2021_2022.py && python3 build_bundle.py --subject math-aa`
then `NODE_PATH=<dir with katex@0.16.11> node tools/math_aa_hl/katex_gate.cjs data/math-aa/all_problems.json math-aa-hl`.

Conventions: HL IDs `math-aa-hl-<year>-<May|Nov>-<paper>[-TZn]-Q<n>`; P3 `section: "B"`; `calculator: true` for P2/P3;
AHL archetype = subtopic name (closed list); step titles must be raw strings (`r"..."`) so `\f` etc. are not mangled.

## Done (gates 1-6 passed)
- compiled_batches/math-aa/hl_p3_2021_2022.json - P3 2021 May TZ1/TZ2, 2021 Nov, 2022 May TZ1/TZ2, 2022 Nov (12 questions, 330 marks)

- compiled_batches/math-aa/hl_p1_2020.json - P1 2021 Nov is done (12 questions, 110 marks); P1 2020 Nov complete (12 questions, 100 marks)

## To do (paired papers)
- P3: Nov 2020 (4 option papers: Calculus, Discrete, Sets/relations/groups, Stats - old syllabus), 2023 May TZ1/TZ2, 2023 Nov, 2024 May TZ1/TZ2, 2024 Nov, 2025 May TZ1-3, 2025 Nov TZ1/TZ3, 2026 May TZ1-3
- P1 and P2: all paired sessions Nov 2020 - May 2026 (batches of 35-55 questions)
- Exam-only (no markscheme -> msAvailable:false, steps:[]): 2025 May P1/P2 TZA/TZB/TZC, 2025 May P3 (no TZ), 2025 Nov P1/P2 TZA, 2024 May P2 (no TZ)
- Verify before extracting: Nov 2022 P1/P2 `TZ0` files may be duplicates of plain Nov 2022 files


## Cost note (measured)
P1/P2 papers are 12 questions each (P1 Nov 2020 = 100 marks, later P1 = 110) with 13-25 page markscheme.
Text layer drops roots, exponents and inequality signs, so exam pages must be read as images (stack question regions with PIL to save tokens) and each answer re-derived. Estimate: ~50-60k tokens per paper; ~55 P1/P2 papers remain. Best done as parallel sessions, one paper (or year) each, using tools/math_aa_hl/common.py and a per-paper module.
- P1 2021 Nov: done (12 q, 110 marks)
- P1 2021 May TZ1: done (12 q, 110 marks)
- P1 2021 May TZ2: done (12 q, 110 marks)
- P1 2022 May TZ1: done (12 q, 110 marks)
- P1 2022 May TZ2: done (12 q, 110 marks)
- P1 2022 Nov: done (12 q, 110 marks)
- P1 2023 May TZ1: done (12 q, 110 marks)
- P1 2023 May TZ2: done (12 q, 110 marks)
- P1 2023 Nov TZ1: done (12 q, 110 marks)
- P1 2023 Nov TZ2: SKIPPED, same questions and markscheme as Nov 2023 TZ1 (only the paper code differs: 8823-7111 vs 8823-7106)
- P1 2024 May TZ1: done (12 q, 110 marks)
- P1 2024 May TZ2: done (12 q, 110 marks)
- P1 2024 Nov: done (12 q, 110 marks)
- P1 2025 May TZ1: done (12 q, 110 marks)
- P1 2025 May TZ2: done (12 q, 110 marks)
- P1 2025 May TZ3: done (12 q, 110 marks)
- P1 2025 May TZA/TZB/TZC: SKIPPED, scanned copies of May 2025 TZ1/TZ2/TZ3 (same questions; TZA code 2225-7106 = TZ1)
- P1 2025 Nov TZA: SKIPPED, scanned copy of Nov 2025 TZ1
- P1 2025 Nov TZ1: done (11 q, 110 marks)
- P1 2025 Nov TZ3: done (11 q, 110 marks)
- P1 2026 May TZ1: done (12 q, 110 marks)
- P1 2026 May TZ2: done (12 q, 110 marks)
- P1 2026 May TZ3: done (12 q, 110 marks)
- P1 2022 Nov TZ0: SKIPPED, scanned copy of Nov 2022 P1 (code 8822-7101, already done)
- P2 2020 Nov: done (11 q, 100 marks)
- P2 2021 May TZ1: done (12 q, 110 marks)
- P2 2021 May TZ2: done (12 q, 110 marks)
- P2 2021 Nov: done (11 q, 110 marks)
- P2 2022 May TZ1: done (12 q, 110 marks)
- P2 2022 May TZ2: done (12 q, 110 marks)
- P2 2022 Nov: done (12 q, 110 marks)
- P2 2022 Nov TZ0: skipped (scan of 2022 Nov P2, code 8822-7102)
- P2 2023 May TZ1: done (12 q, 110 marks)
- P2 2023 May TZ2: done (12 q, 110 marks)
- P2 2023 Nov TZ1: done (12 q, 110 marks)
- P2 2023 Nov TZ2: skipped (code 8823-7112 but question content identical to TZ1)
- P2 2024 May TZ1: done (12 q, 110 marks)
- P2 2024 May TZ2: done (12 q, 110 marks)
- P2 2024 May (none): skipped (unofficial retyped copy of TZ2 with answers)
- P2 2024 Nov: done (12 q, 110 marks)
- P2 2025 May TZ1: done (12 q, 110 marks)
- P2 2025 May TZ2: done (12 q, 110 marks)
- P2 2025 May TZ3: done (12 q, 110 marks)
- P2 2025 May TZA: skipped (scan of TZ1, code 2225-7107)
- P2 2025 May TZB: skipped (scan of TZ2)
- P2 2025 May TZC: skipped (scan of TZ3)
- P2 2025 Nov TZ1: done (12 q, 110 marks)
- P2 2025 Nov TZ3: done (12 q, 110 marks)
- P2 2025 Nov TZA: skipped (scan of TZ1)
- P2 2026 May TZ1: done (12 q, 110 marks)
- P2 2026 May TZ2: done (12 q, 110 marks)
- P2 2026 May TZ3: done (12 q, 110 marks)
- P3 2023 May TZ1: done (2 q, 55 marks)
- P3 2023 May TZ2: done (2 q, 55 marks)
- P3 2023 Nov: done (2 q, 55 marks)
- P3 2024 May TZ1: done (2 q, 55 marks)
- P3 2024 May TZ2: done (2 q, 55 marks)
- P3 2024 Nov: done (2 q, 55 marks)
- P3 2025 May TZ1: done (2 q, 55 marks)
- P3 2025 May TZ2: done (2 q, 55 marks)
- P3 2025 May TZ3: done (2 q, 55 marks)
- P3 2025 May (none): skipped (scan of TZ1, polynomial-probability paper)
- P3 2025 Nov TZ1: done (2 q, 55 marks)
- P3 2025 Nov TZ3: done (2 q, 55 marks)
- P3 2026 May TZ1: done (2 q, 55 marks)
- P3 2026 May TZ2: done (2 q, 55 marks)
- P3 2026 May TZ3: done (2 q, 55 marks)

## Decisions API pass (2026-12-22)
All 540 transcribed questions were checked with `gemini-decision-2` (`tools/math_aa_hl/decisions_pass.py`, results in `_decisions.json`)
and the reviewed results applied once with `tools/math_aa_hl/apply_decisions.py`:
- 208 questions are the same as an SL question already in the bank. They are archived with their SL id in `_sl_twins.json`; the SL copy shows in HL mode.
- 332 stay live in `compiled_batches/math-aa/hl_*.json`: 283 HL and 49 tagged SL because SL content is enough.
- 52 subtopics corrected, mostly codes that followed the IB guide's numbering instead of this app's tree (volumes are AHL 5.16 here, separable DEs AHL 5.17).
- 11 questions had a maths or notation error fixed against the official PDFs (one of them is now archived).

Do not rerun the `build_*.py` scripts over these batches: they would bring back the duplicates, old tags and old errors.
