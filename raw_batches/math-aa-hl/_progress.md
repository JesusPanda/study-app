# Math AA HL ingestion progress

Source: Google Drive folder "Math AA HL" (80 papers, 68 with markscheme; see `_inventory.md`).
Pipeline: `tools/math_aa_hl/` (helpers in `common.py`, one module per paper in `papers/`, one build script per batch,
real KaTeX gate in `katex_gate.cjs`). Run: `python3 tools/math_aa_hl/build_p3_2021_2022.py && python3 build_bundle.py --subject math-aa`
then `NODE_PATH=<dir with katex@0.16.11> node tools/math_aa_hl/katex_gate.cjs data/math-aa/all_problems.json math-aa-hl`.

Conventions: HL IDs `math-aa-hl-<year>-<May|Nov>-<paper>[-TZn]-Q<n>`; P3 `section: "B"`; `calculator: true` for P2/P3;
AHL archetype = subtopic name (closed list); step titles must be raw strings (`r"..."`) so `\f` etc. are not mangled.

## Done (gates 1-6 passed)
- compiled_batches/math-aa/hl_p3_2021_2022.json - P3 2021 May TZ1/TZ2, 2021 Nov, 2022 May TZ1/TZ2, 2022 Nov (12 questions, 330 marks)

- compiled_batches/math-aa/hl_p1_2020.json - P1 2020 Nov Section A only (Q1-Q9, 50 marks). **Q10-Q12 (Section B, 50 marks) still to do.**

## To do (paired papers)
- P3: Nov 2020 (4 option papers: Calculus, Discrete, Sets/relations/groups, Stats - old syllabus), 2023 May TZ1/TZ2, 2023 Nov, 2024 May TZ1/TZ2, 2024 Nov, 2025 May TZ1-3, 2025 Nov TZ1/TZ3, 2026 May TZ1-3
- P1 and P2: all paired sessions Nov 2020 - May 2026 (batches of 35-55 questions)
- Exam-only (no markscheme -> msAvailable:false, steps:[]): 2025 May P1/P2 TZA/TZB/TZC, 2025 May P3 (no TZ), 2025 Nov P1/P2 TZA, 2024 May P2 (no TZ)
- Verify before extracting: Nov 2022 P1/P2 `TZ0` files may be duplicates of plain Nov 2022 files


## Cost note (measured)
P1/P2 papers are 12 questions each (P1 Nov 2020 = 100 marks, later P1 = 110) with 13-25 page markscheme.
Text layer drops roots, exponents and inequality signs, so exam pages must be read as images (stack question regions with PIL to save tokens) and each answer re-derived. Estimate: ~50-60k tokens per paper; ~55 P1/P2 papers remain.

Follow the [sub-agent rule](../../AGENT_GUIDE.md#sub-agent-use). Keep one module per paper using `tools/math_aa_hl/common.py`. Work through related papers in the same session, saving the last verified question and the next unfinished one before switching context.
