# IBfolio Sub-Agent & Contributor Ingestion Guide (`AGENT_GUIDE.md`)

Use this guide with the [conversion playbook](IB_STUDY_PLATFORM_PLAYBOOK.md) and [data contract](SCHEMA.md) when adding subjects, past papers or IB Questionbank material.

## Sub-agent use

**Start solo.** For a large import, validate one representative batch before deciding whether to delegate. Use scripts for repetitive extraction, counting and validation.

- **Delegate only substantial, independent work.** Start with one helper. Add a second only if it can own separate files and enough usage remains for integration and verification. Unless the user requests more, use at most two helpers over the entire job, including replacements. Helpers must not spawn more agents.
- **Reuse the same conversation.** Give each helper a queue of related papers or batches, including fixes and rechecks. Keep the syllabus, schema and examples in context. Pass file paths and only what changed on follow-up. Read the next batch as needed instead of loading the whole queue at once.
- **Save progress after each batch.** Write the output to disk, check it and report the paths, counts, failed checks and next unfinished item. If context runs short, resume from that checkpoint. If usage runs low, finish and verify work in progress before starting more.
- **Keep integration with the main agent.** It handles subject registration, shared files, the final bundle build and all six quality gates. Helpers edit only their assigned files.

For example, one helper can compile successive SL Paper 2 batches across several years while the main agent handles HL. Send corrections back to the same helper. There is no need for a new session per year, paper, question or review.

## 1. Where Files Go

Each subject has its own batch and diagram folders. Even single-subject builds write shared files such as `subjects.js` and `data/catalog.js`, so run builds one at a time.

```text
compiled_batches/
├── math-aa/              # Add Math AA HL batches (or new SL batches) here
├── math-ai/              # Math AI SL & HL batches
├── physics/              # Physics SL & HL batches (Pre-2025 Topics 1–12 + Options)
├── chemistry/            # Chemistry SL & HL batches (Pre-2025 Topics 1–21 + Options)
├── biology/              # Biology SL & HL batches (Pre-2025 Topics 1–11 + Options)
├── ess/                  # Environmental Systems and Societies SL & HL (first assessment 2026)
├── economics/            # Economics SL & HL batches (Units 1–4)
└── business-management/  # Business Management SL & HL batches (Units 1–5)

assets/pages/<subject-id>/ # Cropped diagram PNGs for that subject
```

> Existing Math AA SL batches in `compiled_batches/*.json` and diagrams in `assets/pages/*.png` remain untouched so all 460 existing Math AA SL questions and user progress IDs stay 100% preserved.

## 2. Batch Naming & Global ID Convention

- Name each batch file descriptively by subject, level, paper, and year range, e.g.:
  - `compiled_batches/physics/sl_p1_2021_2023.json`
  - `compiled_batches/physics/hl_p2_2022_2024.json`
  - `compiled_batches/math-aa/hl_p3_2021_2025.json`
  - `compiled_batches/economics/sl_hl_p2_2022_2024.json`
- Prefix every new question `id` with its subject slug so IDs are **globally unique** across all 8 subjects:
  - `math-aa-hl-<year>-<session>-<paper>-<tz>-Q<n>`
  - `math-ai-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
  - `phys-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
  - `chem-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
  - `bio-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
  - `ess-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
  - `econ-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
  - `bm-<level>-<year>-<session>-<paper>-<tz>-Q<n>`
- For IB Questionbank items, use `<prefix>-QB-<code_safe_id>`.

## 3. SL + HL Layering Rule

IBfolio renders **HL mode** as **SL Core + HL Extensions on top**:
- Tag shared SL/Core questions with `"level": "SL"` — they automatically appear in **both** SL and HL modes.
- Tag HL-only questions (AHL subtopics, HL-only Paper 3, or HL-only Paper 1/2 questions) with `"level": "HL"` — they appear only when HL mode is enabled.
- Check exact valid `subtopic` codes for your subject in `data/subjects.json`.

## 4. Subject-Specific Fields

- **Math AA / Math AI:** `paper` (`P1`, `P2`, `P3`), `calculator` (`true`/`false`), `section` (`A`/`B` for Math AA), `gdcTip` in steps where helpful.
- **Physics / Chemistry / Biology:** `paper` (`P1`, `P2`, `P3`), `questionType` (`mcq`, `short`, `data`, `extended`), `options` array (`A`–`D`) + `correctOption` for Paper 1 MCQs, `section` (`A`/`B`), `subtopic` (`1.1`–`12.2` / `21.1` / `Opt A`–`Opt D`).
- **ESS** uses `case-study` for P1 (no section), `short` or `data` for P2 section A and `essay` for P2 section B. Tag HL-only content in shared topics and lenses `HL.a`–`HL.c` as `HL`.
- **Economics:** `paper` (`P1`, `P2`, `P3`), `questionType` (`essay`, `data`, `policy`), `subtopic` (`1.1`–`4.10`).
- **Business Management:** `paper` (`P1`, `P2`, `P3`), `section` (`A`/`B`), `questionType` (`case-study`, `quantitative`, `extended`), `subtopic` (`1.1`–`5.9`).

## 5. Compile & Validate

After adding or updating JSON batches in `compiled_batches/<subject-id>/`:

```bash
# Compile and validate a single subject (and refresh landing page catalog counts)
python build_bundle.py --subject physics

# Or compile and validate all 8 subjects at once
python build_bundle.py
```

The compiler automatically:
- Validates globally unique `id` and `progressId` values
- Normalizes subtopics against `data/subjects.json`
- Verifies referenced `diagramImages` exist on disk
- Checks balanced KaTeX `$` / `$$` delimiters
- Generates `data/<subject-id>/bundle.js`, `data/<subject-id>/all_problems.json`, and updates `data/catalog.js` so the landing page cards reflect live counts immediately!
