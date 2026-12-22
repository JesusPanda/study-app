#!/usr/bin/env python3
"""Stage 2 Deterministic Extractor & Batcher for IB Economics SL & HL (2020-2026).

Produces:
  - raw_batches/economics/<batch_name>.json  (compact raw question + MS batches)
  - raw_batches/economics/_extract_report.json
  - assets/pages/economics/<diagram>.png     (cropped figure/graph PNGs)
"""
import hashlib
import json
import os
import re
from collections import defaultdict
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "economics")
IMG_DIR = os.path.join(ROOT, "assets", "pages", "economics")
os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)


def clean_text(text: str) -> str:
    # Strip ASCII control characters except \n and \t
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)
    text = text.replace("\u2009", " ").replace("\xa0", " ")
    # Remove dotted answer lines (P3)
    lines = []
    for line in text.splitlines():
        s = line.strip()
        # Skip IB page header/footer chrome
        if re.fullmatch(r"[–—-]\s*\d+\s*[–—-]", s):
            continue
        if re.fullmatch(r"\d{4}\s*[–—-]\s*\d{4}", s):
            continue
        if re.fullmatch(r"[MN]\d{2}/3/ECONO/\S+", s):
            continue
        if s in ("Turn over", "Blank page", "Please do not write on this page.", "Answers written on this page", "will not be marked."):
            continue
        if re.fullmatch(r"\d{2}EP\d{2}", s):
            continue
        # Skip dotted/empty writing lines
        if re.fullmatch(r"[\.\s_]{8,}", s):
            continue
        lines.append(line.rstrip())
    out = "\n".join(lines)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.strip()


def is_boilerplate_page(text: str) -> bool:
    low = text.lower()
    if "no part of this product may be reproduced" in low or "all rights reserved" in low:
        return True
    if "instructions to candidates" in low and ("paper 1" in low or "paper 2" in low or "paper 3" in low):
        return True
    if low.strip() in ("", "blank page"):
        return True
    return False


def strip_markband_boilerplate(ms_text: str) -> str:
    """Remove repeated generic IB Assessment Criteria markband tables from P1/P2/P3 markschemes
    to keep raw batches compact without losing any question-specific guidance."""
    # Remove "Assessment Criteria ... Level descriptor ..." blocks up to next question or section
    cleaned = re.sub(
        r"Assessment Criteria\s*\n(?:Part \([ab]\).*?\n)?Marks\s*\nLevel descriptor[\s\S]*?(?=\n(?:[1-4]\.\s|\([a-g]\)\s|---PAGE---|$))",
        "[Standard IB markbands omitted]\n",
        ms_text,
    )
    cleaned = re.sub(
        r"Markbands for part \([ab]\)[\s\S]*?(?=\n(?:[1-4]\.\s|\([a-g]\)\s|---PAGE---|$))",
        "[Standard IB markbands omitted]\n",
        cleaned,
    )
    return cleaned


def split_questions_p1(pages_text: list[tuple[int, str]], expected_n: int) -> list[dict]:
    """Split Paper 1 into individual questions (1..3 or 1..4)."""
    joined_parts = []
    for pno, txt in pages_text:
        if is_boilerplate_page(txt):
            continue
        joined_parts.append((pno, txt))
    full = "\n".join(t for _, t in joined_parts)
    # Remove section banners cleanly while remembering section for pre-2022
    # Match top-level question start: line starting with "1." / "2." / "3." / "4."
    matches = list(re.finditer(r"(?m)^([1-4])\.\s*(?=\n|\(a\)|\S)", full))
    # Filter so qnums appear in strictly increasing 1..expected_n order
    valid = []
    want = 1
    for m in matches:
        qn = int(m.group(1))
        if qn == want:
            valid.append((qn, m.start()))
            want += 1
            if want > expected_n:
                break
    questions = []
    for idx, (qn, start) in enumerate(valid):
        end = valid[idx + 1][1] if idx + 1 < len(valid) else len(full)
        chunk = full[start:end].strip()
        # Strip trailing "Section B..." heading belonging to next question
        chunk = re.sub(r"\nSection [AB]\nAnswer one question.*$", "", chunk, flags=re.S).strip()
        p_indices = [pno for pno, _ in joined_parts]
        questions.append({
            "qnum": qn,
            "questionText": chunk,
            "pageIndices0": p_indices,
            "startPage": (p_indices[0] + 1) if p_indices else 2,
        })
    return questions


def split_questions_multi_page(pages_text: list[tuple[int, str]], expected_n: int, paper: str) -> list[dict]:
    """Split Paper 2 or Paper 3 across pages using page-level markers."""
    content_pages = [(pno, txt) for pno, txt in pages_text if not is_boilerplate_page(txt)]
    # Locate which page each top-level question (1..expected_n) begins on
    q_starts = {}
    want = 1
    for idx, (pno, txt) in enumerate(content_pages):
        # Skip pages that explicitly say "(Question N continued)"
        if re.search(r"\(Question\s+\d+\s+continued\)", txt, re.I):
            continue
        # Look for top-level "1." / "2." / "3." / "4." near the start of the page or after "Answer one/two question(s)" / "Section A/B"
        lines = [l.strip() for l in txt.splitlines() if l.strip()]
        for li, line in enumerate(lines[:12]):
            m = re.match(r"^([1-4])\.(?:\s+(.*))?$", line)
            if m and int(m.group(1)) == want:
                # Confirm it's a question start (not a numbered paragraph like "1 Economic reforms..." which has no dot!)
                q_starts[want] = idx
                want += 1
                if want > expected_n:
                    break
        if want > expected_n:
            break

    # Fallback: scan full text with page markers if any question started mid-page
    if len(q_starts) < expected_n:
        # Build character offset map
        full = ""
        page_spans = []
        for pno, txt in content_pages:
            s = len(full)
            full += f"\n<<<PAGE:{pno}>>>\n" + txt + "\n"
            page_spans.append((s, len(full), pno))
        # Find strong question headers: e.g. "\n2.\s+(Read the extracts|Study the following|Text A|Firm |[A-Z])"
        q_char_starts = []
        want = 1
        for m in re.finditer(r"(?m)^([1-4])\.\s*(?:\n|$|\s)", full):
            qn = int(m.group(1))
            if qn != want:
                continue
            after = full[m.end():m.end() + 250]
            # Avoid numbered lists inside texts or markschemes; in P2/P3 questions start with extract/text/scenario or (a)
            if paper == "P2" and not re.search(r"Read the extracts|Study the following|Text A|Extract", after, re.I):
                continue
            q_char_starts.append((qn, m.start()))
            want += 1
            if want > expected_n:
                break
        if len(q_char_starts) == expected_n:
            questions = []
            for idx, (qn, cstart) in enumerate(q_char_starts):
                cend = q_char_starts[idx + 1][1] if idx + 1 < len(q_char_starts) else len(full)
                chunk = full[cstart:cend]
                p_indices = [int(x) for x in re.findall(r"<<<PAGE:(\d+)>>>", chunk)]
                # Also include page containing cstart
                for s, e, pno in page_spans:
                    if s <= cstart < e and pno not in p_indices:
                        p_indices.insert(0, pno)
                chunk = re.sub(r"<<<PAGE:\d+>>>\n?", "", chunk).strip()
                chunk = re.sub(r"\nSection [AB]\nAnswer one question.*$", "", chunk, flags=re.S).strip()
                questions.append({
                    "qnum": qn,
                    "questionText": chunk,
                    "pageIndices0": sorted(set(p_indices)),
                    "startPage": (min(p_indices) + 1) if p_indices else 2,
                })
            return questions

    # Build from page indices
    ordered = sorted(q_starts.items())
    questions = []
    for idx, (qn, start_pi) in enumerate(ordered):
        end_pi = ordered[idx + 1][1] if idx + 1 < len(ordered) else len(content_pages)
        slice_pages = content_pages[start_pi:end_pi]
        p_indices = [pno for pno, _ in slice_pages]
        chunk = "\n\n".join(txt for _, txt in slice_pages).strip()
        chunk = re.sub(r"\nSection [AB]\nAnswer one question.*$", "", chunk, flags=re.S).strip()
        questions.append({
            "qnum": qn,
            "questionText": chunk,
            "pageIndices0": p_indices,
            "startPage": (p_indices[0] + 1) if p_indices else 2,
        })
    return questions


def split_markscheme_by_question(ms_path: str, expected_n: int) -> dict[int, str]:
    doc = pymupdf.open(ms_path)
    pages = []
    for i in range(len(doc)):
        txt = clean_text(doc[i].get_text("text"))
        if not txt or "no part of this product" in txt.lower() or "all rights reserved" in txt.lower():
            continue
        # Skip pure cover page
        if i == 0 and len(txt) < 250 and "markscheme" in txt.lower():
            continue
        pages.append(txt)
    doc.close()
    full = "\n---PAGE---\n".join(pages)
    full = strip_markband_boilerplate(full)

    # Locate question starts 1., 2., ..., expected_n.
    # Prefer lines matching "^N\.\s*$" or "^N\.\s+(?:\(a\)|Text|Read|Study|Explain|Distinguish|Using|Evaluate|Discuss|[A-Z])"
    positions = []
    want = 1
    # Skip general intro / markband preamble before Q1 (usually after "Question 1" or "^1\.")
    for m in re.finditer(r"(?m)^([1-4])\.(?:\s+|$)", full):
        qn = int(m.group(1))
        if qn != want:
            continue
        # Avoid numbered instructions in MS preamble (e.g. "1. Mark positively...")
        before = full[max(0, m.start() - 120):m.start()].lower()
        after = full[m.end():m.end() + 180].lower()
        if "notes for examiners" in before or "mark positively" in after or "follow the markscheme" in after:
            continue
        if re.match(r"\s*(award|do not|candidates|the markscheme|examiners)", after):
            continue
        positions.append((qn, m.start()))
        want += 1
        if want > expected_n:
            break

    if len(positions) == expected_n:
        out = {}
        for idx, (qn, s) in enumerate(positions):
            e = positions[idx + 1][1] if idx + 1 < len(positions) else len(full)
            out[qn] = full[s:e].strip()
        return out
    # Fallback: attach full stripped MS to every question so nothing is lost
    return {qn: full for qn in range(1, expected_n + 1)}


def crop_figures_on_page(doc, page_idx: int, out_prefix: str) -> list[str]:
    """Detect real figures/graphs/diagrams on a PDF page and crop them cleanly into PNGs.
    Skips cover pages, pure text pages, and plain tables (which belong in GFM Markdown)."""
    page = doc[page_idx]
    txt = page.get_text("text")
    # Only crop pages that explicitly reference a Figure/Diagram/Graph OR have embedded non-logo images
    has_fig_label = bool(re.search(r"(?m)^\s*Figure\s+\d+", txt))
    imgs = page.get_images(full=True)
    # Ignore tiny header/logo images
    real_img_rects = []
    for im in imgs:
        for rect in page.get_image_rects(im[0]):
            if rect.width > 90 and rect.height > 70 and rect.y0 > 50:
                real_img_rects.append(rect)

    if not has_fig_label and not real_img_rects:
        return []

    saved = []
    if has_fig_label:
        # Find each "Figure N" heading and capture the graphic region below it
        blocks = page.get_text("blocks")
        fig_blocks = [b for b in blocks if re.match(r"^\s*Figure\s+\d+", b[4].strip())]
        drawings = page.get_drawings()
        # Filter out page border/header/dotted answer lines (very wide thin rects or answer boxes)
        for fi, fb in enumerate(fig_blocks):
            fig_y0 = max(40, fb[1] - 6)
            # Determine lower bound: next Figure or next "(a)"/"(b)"/"(c)" question part or bottom of page
            next_y = page.rect.height - 45
            for b in blocks:
                if b[1] > fb[3] + 20:
                    bt = b[4].strip()
                    if re.match(r"^(Figure\s+\d+|\([a-g]\)|Text\s+[A-Z]|Table\s+\d+|\[Source:)", bt):
                        # If [Source: ...], include it in crop!
                        if bt.startswith("[Source:"):
                            next_y = min(next_y, b[3] + 6)
                        else:
                            next_y = min(next_y, b[1] - 4)
                        break
            # Check if there are actual vector drawings or images in [fig_y0, next_y]
            region_has_visual = False
            min_x, max_x = page.rect.width, 0
            max_vis_y = fb[3]
            for rect in real_img_rects:
                if rect.y1 >= fig_y0 and rect.y0 <= next_y:
                    region_has_visual = True
                    min_x = min(min_x, rect.x0)
                    max_x = max(max_x, rect.x1)
                    max_vis_y = max(max_vis_y, rect.y1)
            for d in drawings:
                r = d["rect"]
                if r.y0 >= fig_y0 - 5 and r.y1 <= next_y + 5 and r.width > 12 and r.height > 12:
                    # Skip huge full-page answer boxes
                    if r.width > page.rect.width * 0.85 and r.height > 140:
                        continue
                    region_has_visual = True
                    min_x = min(min_x, r.x0)
                    max_x = max(max_x, r.x1)
                    max_vis_y = max(max_vis_y, r.y1)
            if not region_has_visual:
                continue
            # Also include axis labels inside [fig_y0, max_vis_y + 30]
            y1 = min(next_y, max(max_vis_y + 24, fb[3] + 80))
            for b in blocks:
                if fig_y0 <= b[1] <= y1 and b[3] <= next_y:
                    min_x = min(min_x, b[0])
                    max_x = max(max_x, b[2])
                    y1 = max(y1, b[3] + 4)
            clip = pymupdf.Rect(
                max(28, min(fb[0], min_x) - 10),
                fig_y0,
                min(page.rect.width - 28, max(fb[2], max_x) + 12),
                min(page.rect.height - 35, y1 + 8),
            )
            if clip.width < 80 or clip.height < 60:
                continue
            fname = f"{out_prefix}_p{page_idx + 1}_fig{fi + 1}.png"
            out_path = os.path.join(IMG_DIR, fname)
            pix = page.get_pixmap(dpi=170, clip=clip)
            pix.save(out_path)
            saved.append(f"assets/pages/economics/{fname}")
    elif real_img_rects:
        for ri, rect in enumerate(real_img_rects):
            clip = pymupdf.Rect(
                max(28, rect.x0 - 12),
                max(40, rect.y0 - 24),
                min(page.rect.width - 28, rect.x1 + 12),
                min(page.rect.height - 35, rect.y1 + 16),
            )
            fname = f"{out_prefix}_p{page_idx + 1}_img{ri + 1}.png"
            out_path = os.path.join(IMG_DIR, fname)
            pix = page.get_pixmap(dpi=170, clip=clip)
            pix.save(out_path)
            saved.append(f"assets/pages/economics/{fname}")
    return saved


def expected_q_count(paper: str, year: int) -> int:
    if paper == "P1":
        return 4 if year <= 2021 else 3
    if paper == "P2":
        return 4 if year <= 2021 else 2
    if paper == "P3":
        return 3 if year <= 2021 else 2
    raise ValueError(paper)


def main():
    with open(os.path.join(RAW_DIR, "_inventory.json"), encoding="utf-8") as f:
        inv = json.load(f)

    # Filter out missing-MS pairs (verified all 8 are duplicates/un-OCR'd scans of existing TZ papers)
    valid_pairs = [p for p in inv["pairs"] if p["qp"] and p["ms"]]

    # Deduplicate identical SL==HL papers (keep SL so HL mode inherits automatically!)
    seen_body_md5 = {}
    selected_pairs = []
    skipped_dups = []
    # Sort SL before HL so SL wins on ties
    valid_pairs.sort(key=lambda x: (0 if x["level"] == "SL" else 1, x["year"], x["session"], x["paper"], x["tz"]))
    for pair in valid_pairs:
        bhash = pair["qp"]["bodyMd5"]
        if bhash in seen_body_md5:
            skipped_dups.append((
                f"{pair['level']} {pair['year']} {pair['session']} {pair['paper']} {pair['tz']}",
                seen_body_md5[bhash],
            ))
            continue
        seen_body_md5[bhash] = f"{pair['level']} {pair['year']} {pair['session']} {pair['paper']} {pair['tz']}"
        selected_pairs.append(pair)

    all_questions = []
    anomalies = []
    seen_q_text_hashes = {}
    q_level_dups = 0
    total_diagrams = 0

    for pair in selected_pairs:
        level = pair["level"]
        year = pair["year"]
        session = pair["session"]
        paper = pair["paper"]
        tz = pair["tz"]
        qp_path = pair["qp"]["path"]
        ms_path = pair["ms"]["path"]
        exp_n = expected_q_count(paper, year)

        doc = pymupdf.open(qp_path)
        pages_text = [(i, clean_text(doc[i].get_text("text"))) for i in range(len(doc))]

        if paper == "P1":
            qs = split_questions_p1(pages_text, exp_n)
        else:
            qs = split_questions_multi_page(pages_text, exp_n, paper)

        if len(qs) != exp_n:
            anomalies.append({
                "paper": f"{level} {year} {session} {paper} {tz}",
                "expected": exp_n,
                "got": len(qs),
                "file": pair["qp"]["file"],
            })

        ms_slices = split_markscheme_by_question(ms_path, exp_n)
        slug = f"econ-{level.lower()}-{year}-{session}-{paper}-{tz}"

        for q in qs:
            qn = q["qnum"]
            # Check individual question text dedup (e.g. if a P1 question appeared identically in SL and HL)
            norm_q = re.sub(r"\s+", " ", q["questionText"]).strip().lower()
            qhash = hashlib.md5(norm_q.encode("utf-8")).hexdigest()
            if qhash in seen_q_text_hashes:
                q_level_dups += 1
                continue
            seen_q_text_hashes[qhash] = f"{slug}-Q{qn}"

            # Render diagrams for P2/P3
            diagrams = []
            if paper in ("P2", "P3"):
                for pno in q["pageIndices0"]:
                    diagrams.extend(crop_figures_on_page(doc, pno, f"{slug}_Q{qn}"))
            total_diagrams += len(diagrams)

            qid = f"econ-{level.lower()}-{year}-{session}-{paper}-{tz}-Q{qn}"
            all_questions.append({
                "id": qid,
                "subject": "economics",
                "level": level,
                "year": year,
                "session": session,
                "paper": paper,
                "tz": tz,
                "qnum": qn,
                "syllabusEra": "pre-2022" if year <= 2021 else "2022+",
                "source": f"{year} {session} {paper} {tz} ({level}) · Q{qn}",
                "pdfFile": pair["qp"]["file"],
                "pdfPage": q["startPage"],
                "msFile": pair["ms"]["file"],
                "msAvailable": True,
                "hasDiagram": len(diagrams) > 0,
                "diagramImages": diagrams,
                "questionText": q["questionText"],
                "markschemeText": ms_slices.get(qn, ""),
            })
        doc.close()

    # Slice into clean compact batches by paper & year group
    batches = defaultdict(list)
    for item in all_questions:
        p = item["paper"]
        y = item["year"]
        lvl = item["level"].lower()
        if p == "P1":
            if y <= 2021:
                bname = f"p1_{lvl}_2020_2021"
            elif y <= 2023:
                bname = f"p1_{lvl}_2022_2023"
            elif y == 2024:
                bname = f"p1_{lvl}_2024"
            elif y == 2025:
                bname = f"p1_{lvl}_2025"
            else:
                bname = f"p1_{lvl}_2026"
        elif p == "P2":
            if y <= 2021:
                bname = f"p2_{lvl}_2020_2021"
            elif y <= 2023:
                bname = f"p2_{lvl}_2022_2023"
            elif y == 2024:
                bname = "p2_shared_2024"
            elif y == 2025:
                bname = "p2_shared_2025_may" if item["session"] == "May" else "p2_shared_2025_nov"
            else:
                bname = "p2_shared_2026"
        else:  # P3 HL
            if y <= 2021:
                bname = "p3_hl_2020_2021"
            elif y <= 2023:
                bname = "p3_hl_2022_2023"
            elif y == 2024:
                bname = "p3_hl_2024"
            elif y == 2025:
                bname = "p3_hl_2025"
            else:
                bname = "p3_hl_2026"
        batches[bname].append(item)

    batch_manifest = []
    for bname in sorted(batches.keys()):
        items = batches[bname]
        bpath = os.path.join(RAW_DIR, f"{bname}.json")
        with open(bpath, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
        kb = round(os.path.getsize(bpath) / 1024, 1)
        batch_manifest.append({"batch": bname, "count": len(items), "kb": kb})

    report = {
        "selectedPapers": len(selected_pairs),
        "skippedPaperDups": skipped_dups,
        "skippedQuestionDups": q_level_dups,
        "totalQuestionsExtracted": len(all_questions),
        "totalDiagramPngs": total_diagrams,
        "anomalies": anomalies,
        "batches": batch_manifest,
    }
    with open(os.path.join(RAW_DIR, "_extract_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"Selected papers: {len(selected_pairs)} (skipped {len(skipped_dups)} SL==HL paper dups, {q_level_dups} identical Q dups)")
    print(f"Total unique Economics questions extracted: {len(all_questions)}")
    print(f"Total cropped diagram PNGs: {total_diagrams}")
    print(f"Anomalies: {len(anomalies)}")
    for a in anomalies:
        print("  ANOMALY:", a)
    print(f"\nBatches ({len(batch_manifest)}):")
    for b in batch_manifest:
        print(f"  {b['batch']:22s} : {b['count']:3d} Qs | {b['kb']:6.1f} KB")


if __name__ == "__main__":
    main()
