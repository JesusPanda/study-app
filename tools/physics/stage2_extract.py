#!/usr/bin/env python3
"""Stage 2 deterministic extractor & batcher for IB Physics SL & HL (2020-2026, both syllabi).

Outputs
  raw_batches/physics/<batch>.json         raw question + markscheme items for compilers
  raw_batches/physics/_ref/*.png           reference renders (question crops / full pages / MS pages), NOT deployed
  raw_batches/physics/_extract_report.json
  assets/pages/physics/*.png               cropped figures referenced by diagramImages (deployed)
"""
import difflib
import json
import os
import re
import sys
from collections import defaultdict

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "physics")
REF_DIR = os.path.join(RAW_DIR, "_ref")
IMG_DIR = os.path.join(ROOT, "assets", "pages", "physics")
for d in (RAW_DIR, REF_DIR, IMG_DIR):
    os.makedirs(d, exist_ok=True)

TOP = 62          # below running header
BOTTOM_PAD = 48   # above footer barcode text
MCQ_PAPERS = ("P1", "P1A")

DROP_LINE_RE = re.compile(
    r"^(\(This question continues.*\)|\(Question \d+ continued\)|\(Option [A-D] continue[sd].*\)|"
    r"Turn over|Please do not write on this page\.?|Answers written on this page|will not be marked\.|"
    r"\d{2}EP\d{2}|[–—-]\s*\d+\s*[–—-]|\d{4}\s*[–—-]\s*\d{4}M?|End of Option [A-D]|"
    r"Answer all questions\..*|Answer all of the questions from one of the options\..*|provided\.|"
    r"References?:.*)$")


# --------------------------------------------------------------------------- text helpers
def span_lines(page, clip):
    """Return list of (y, text) lines inside clip, marking super/subscripts as ^{..} / _{..}."""
    out = []
    d = page.get_text("dict", clip=clip)
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for ln in b["lines"]:
            spans = [s for s in ln["spans"] if s["text"].strip() or s["text"] == " "]
            if not spans:
                continue
            base = max(s["size"] for s in spans)
            base_y = max(s["origin"][1] for s in spans if s["size"] >= base - 0.5)
            buf = ""
            for s in spans:
                t = s["text"]
                if s["size"] < base * 0.82 and t.strip():
                    dy = s["origin"][1] - base_y
                    if dy < -1.0:
                        t = "^{" + t.strip() + "}"
                    elif dy > 0.6:
                        t = "_{" + t.strip() + "}"
                buf += t
            buf = buf.replace("}^{", "").replace("}_{", "")
            out.append((round(ln["bbox"][1], 1), round(ln["bbox"][0], 1), buf))
    out.sort(key=lambda r: (r[0], r[1]))
    return out


def clean_lines(lines):
    res = []
    for _, _, t in lines:
        t = t.replace("\u2009", " ").replace("\xa0", " ").replace("\t", " ")
        t = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\ufffd]", "", t)
        t = re.sub(r"(\s*\.\s*){8,}", " ", t)
        s = t.strip()
        if not s or DROP_LINE_RE.match(s):
            continue
        if re.fullmatch(r"[_\.\s]+", s):
            continue
        res.append(s)
    txt = "\n".join(res)
    return re.sub(r"\n{3,}", "\n\n", txt).strip()


def is_blank_page(page):
    t = page.get_text("text").lower()
    return ("please do not write on this page" in t and len(t.strip()) < 220) or len(t.strip()) < 40


# --------------------------------------------------------------------------- question splitting
def find_question_starts(doc, max_q=80):
    starts, want = [], 1
    for pi in range(1, len(doc)):
        page = doc[pi]
        if is_blank_page(page):
            continue
        words = sorted(page.get_text("words"), key=lambda w: (round(w[1]), w[0]))
        for w in words:
            if w[0] < 60 and w[1] > TOP - 8 and re.fullmatch(r"\d{1,2}\.", w[4]) and int(w[4][:-1]) == want:
                starts.append((want, pi, w[1]))
                want += 1
                if want > max_q:
                    return starts
    return starts


def option_headings(doc):
    """[(page, y, 'A')] for 'Option X — ...' section headings (pre-2025 Paper 3)."""
    heads = []
    for pi in range(1, len(doc)):
        for b in doc[pi].get_text("blocks"):
            m = re.match(r"^\s*Option ([A-D])\s*[—–-]", b[4])
            if m and "continued" not in b[4] and b[0] < 120:
                heads.append((pi, b[1], m.group(1)))
    return heads


def regions_for(doc, starts, idx):
    q, pi, y = starts[idx]
    if idx + 1 < len(starts):
        _, npi, ny = starts[idx + 1]
    else:
        npi, ny = None, None
    regs = []
    last_page = len(doc) - 1
    end_pi = npi if npi is not None else last_page
    for p in range(pi, end_pi + 1):
        page = doc[p]
        if is_blank_page(page):
            continue
        h = page.rect.height
        y0 = (y - 4) if p == pi else TOP
        y1 = (ny - 4) if (npi is not None and p == npi) else h - BOTTOM_PAD
        if y1 - y0 < 20:
            continue
        regs.append((p, pymupdf.Rect(30, max(TOP - 4, y0), page.rect.width - 28, y1)))
    return regs


# --------------------------------------------------------------------------- figures
def figure_clusters(page, clip):
    W = page.rect.width
    rects = []
    for dr in page.get_drawings():
        r = pymupdf.Rect(dr["rect"])
        if r.x1 < 50 or r.x0 > W - 48 or r.height > page.rect.height * 0.7:
            continue  # crop marks / margin hatching / page rules
        dash = str(dr.get("dashes") or "").strip()
        if dash and dash not in ("[] 0", "[ ] 0") and dr.get("type") == "s" and (r.height < 2 or r.width < 2):
            continue  # dotted / dashed answer lines
        r = pymupdf.Rect(r.x0 - 0.8, r.y0 - 0.8, r.x1 + 0.8, r.y1 + 0.8)
        if not r.intersects(clip):
            continue
        if r.width < 5 and r.height < 5:
            continue  # dotted answer lines are made of tiny dots
        if r.width > W * 0.80:
            continue  # answer boxes / rules spanning the page
        if r.height < 1.2 and r.width > W * 0.5:
            continue
        rects.append(pymupdf.Rect(r) & clip)
    for im in page.get_images(full=True):
        for r in page.get_image_rects(im[0]):
            if r.intersects(clip) and r.width > 25 and r.height > 18:
                rects.append(pymupdf.Rect(r) & clip)
    rects = [r for r in rects if not r.is_empty]
    if not rects:
        return []
    rects.sort(key=lambda r: r.y0)
    clusters = []
    for r in rects:
        for ci, c in enumerate(clusters):
            if r.y0 <= c.y1 + 22 and r.y1 >= c.y0 - 22:
                clusters[ci] = pymupdf.Rect(c) | r
                break
        else:
            clusters.append(pymupdf.Rect(r))
    merged = True
    while merged:
        merged = False
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                a, b = clusters[i], clusters[j]
                if b.y0 <= a.y1 + 22 and b.y1 >= a.y0 - 22:
                    clusters[i] = a | b
                    del clusters[j]
                    merged = True
                    break
            if merged:
                break
    out = []
    words = page.get_text("words", clip=clip)
    for c in clusters:
        if c.width < 40 or c.height < 30:
            continue
        g = pymupdf.Rect(c)
        for w in words:
            wr = pymupdf.Rect(w[:4])
            if wr.intersects(pymupdf.Rect(c.x0 - 14, c.y0 - 12, c.x1 + 14, c.y1 + 12)):
                if not re.fullmatch(r"\[\d+\]|\(\w{1,4}\)", w[4]):
                    g = g | wr
        g = pymupdf.Rect(g.x0 - 6, g.y0 - 6, g.x1 + 6, g.y1 + 6) & clip
        if g.width >= 45 and g.height >= 32:
            out.append(g)
    return out


def save_png(page, clip, path, dpi):
    if not os.path.exists(path):
        page.get_pixmap(dpi=dpi, clip=clip).save(path)


# --------------------------------------------------------------------------- markschemes
def mcq_key(ms_path):
    doc = pymupdf.open(ms_path)
    key = {}
    for pg in doc:
        ws = pg.get_text("words")
        nums = [w for w in ws if re.fullmatch(r"\d{1,2}\.", w[4])]
        lets = [w for w in ws if re.fullmatch(r"[A-D]", w[4])]
        for n in nums:
            cy = (n[1] + n[3]) / 2
            cands = [l for l in lets if abs((l[1] + l[3]) / 2 - cy) < 6 and n[2] < l[0] < n[2] + 70]
            if cands:
                key[int(n[4][:-1])] = min(cands, key=lambda l: l[0])[4]
    if key:
        doc.close()
        return key
    txt = "\n".join(doc[i].get_text("text") for i in range(len(doc)))
    doc.close()
    key = {}
    for m in re.finditer(r"(?m)^\s*(\d{1,2})\.\s*\n\s*([A-D]|–|-)\s*$", txt):
        if m.group(2) in "ABCD":
            key[int(m.group(1))] = m.group(2)
    # Some keys list multiple accepted answers like "B or C"
    for m in re.finditer(r"(?m)^\s*(\d{1,2})\.\s*\n\s*([A-D](?:\s*(?:or|/|and)\s*[A-D])+)\s*$", txt):
        key[int(m.group(1))] = re.sub(r"\s+", " ", m.group(2))
    return key


def _ms_header_y(words):
    """Bottom of the 'Question Answers Notes Total' table header row, or None."""
    canon = {"Answers": "A", "Answer": "A", "Total": "T"}
    rows = defaultdict(set)
    for w in words:
        if w[4] in canon:
            rows[round(w[1] / 4)].add(canon[w[4]])
    for k in sorted(rows):
        if rows[k] == {"A", "T"}:
            return max(w[3] for w in words if w[4] in canon and round(w[1] / 4) == k)
    return None


def _content_words(words, y_top, y_bot):
    """Words of real markscheme rows between y_top and y_bot (no headings or furniture)."""
    lines = defaultdict(list)
    for w in words:
        if max(y_top, 60) < w[1] and w[3] < y_bot:
            lines[(w[5], w[6])].append(w)
    out = []
    for ln in lines.values():
        first = sorted(ln, key=lambda w: w[0])[0][4]
        if first in ("Section", "Option", "Question", "Q", "Answers", "Answer") or re.fullmatch(r"[MN]\d\d/.*", first):
            continue
        out.extend(ln)
    return out


def ms_segments(ms_doc):
    """{q: [(page, Rect)]} using the left 'Question' column numbers.

    Pages before the first markscheme table (general instructions) are skipped; a page
    with no question number continues the question still open, as do rows above the
    first number on a page."""
    segs = defaultdict(list)
    carry = None  # question still open from the previous page
    in_table = False
    for pi in range(len(ms_doc)):
        page = ms_doc[pi]
        t = page.get_text("text")
        if "no part of this product may be reproduced" in t.lower():
            continue
        W, H = page.rect.width, page.rect.height
        words = page.get_text("words")
        hy = _ms_header_y(words)
        if hy is not None:
            in_table = True
        if not in_table:
            continue
        toks = []
        for w in words:
            if w[0] < 75 and re.fullmatch(r"\d{1,2}\.?", w[4]) and w[1] > 40 and w[1] < H - 30:
                toks.append((w[1], int(w[4].rstrip("."))))
        if not toks:
            # continuation page: belongs wholly to the question still open
            if carry is not None and len(_content_words(words, 40, H - 30)) >= 4:
                segs[carry].append((pi, pymupdf.Rect(20, 40, W - 15, H - 25)))
            continue
        toks.sort()
        # collapse consecutive tokens of same number into runs
        runs = []
        for y, q in toks:
            if runs and runs[-1][1] == q:
                continue
            runs.append((y, q))
        # rows above the first number on the page continue the previous question
        first_y, first_q = runs[0]
        if carry is not None and carry != first_q:
            if len(_content_words(words, 40, first_y - 3)) >= 4:
                segs[carry].append((pi, pymupdf.Rect(20, 40, W - 15, first_y - 2)))
        for i, (y, q) in enumerate(runs):
            y_end = runs[i + 1][0] - 2 if i + 1 < len(runs) else H - 25
            y_start = y - 3 if (i > 0 or q != carry) else 40
            segs[q].append((pi, pymupdf.Rect(20, y_start, W - 15, y_end)))
        carry = runs[-1][1]
    return segs


# --------------------------------------------------------------------------- main extraction
def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s.=+\-×/]", "", s.lower())).strip()


def main():
    inv = json.load(open(os.path.join(RAW_DIR, "_inventory.json"), encoding="utf-8"))
    pairs = [p for p in inv["pairs"] if p["qp"] and p["ms"] and p["qp"]["lang"] == "en" and not p["qp"]["scanned"]]
    seen_body, selected, skipped = {}, [], []
    for p in sorted(pairs, key=lambda x: (x["year"], x["session"], x["paper"], x["tz"], x["level"])):
        k = p["qp"]["bodyMd5"]
        tag = f"{p['level']} {p['year']} {p['session']} {p['paper']} {p['tz']}"
        if k in seen_body:
            skipped.append((tag, seen_body[k]))
            continue
        seen_body[k] = tag
        selected.append(p)
    print(f"Selected {len(selected)} papers; skipped dup bodies: {skipped}")

    items, anomalies = [], []
    for p in selected:
        level, year, session, paper, tz = p["level"], p["year"], p["session"], p["paper"], p["tz"]
        syl = "2025" if year >= 2025 else "2016"
        slug = f"phys-{level.lower()}-{year}-{session}-{paper}-{tz}"
        doc = pymupdf.open(p["qp"]["path"])
        starts = find_question_starts(doc)
        heads = option_headings(doc) if paper == "P3" else []
        # page 2 of each Paper 3 lists the options as a contents table: ignore headings before Q1
        heads = [h for h in heads if starts and (h[0], h[1]) > (starts[0][1], starts[0][2])]
        is_mcq = paper in MCQ_PAPERS
        exp = None
        if is_mcq:
            exp = (30 if level == "SL" else 40) if paper == "P1" else (25 if level == "SL" else 40)
            key = mcq_key(p["ms"]["path"])
            if len(starts) != exp:
                anomalies.append(f"{slug}: expected {exp} MCQs, found {len(starts)}")
            if len(key) < len(starts):
                anomalies.append(f"{slug}: answer key has {len(key)} entries for {len(starts)} questions")
            ms_doc, segs = None, {}
        else:
            ms_doc = pymupdf.open(p["ms"]["path"])
            segs = ms_segments(ms_doc)
            if not starts:
                anomalies.append(f"{slug}: no questions found")
        page_refs = {}
        for idx, (qn, spi, sy) in enumerate(starts):
            regs = regions_for(doc, starts, idx)
            qtext = "\n".join(clean_lines(span_lines(doc[pg], r)) for pg, r in regs).strip()
            # strip leading "N." number
            qtext = re.sub(r"(?m)^\s*%d\.\s*$\n?" % qn, "", qtext, count=1)
            qtext = re.sub(r"^\s*%d\.\s*" % qn, "", qtext)
            opt = None
            section = "A"
            if paper == "P3":
                before = [h for h in heads if (h[0], h[1]) <= (spi, sy + 2)]
                if before:
                    opt = before[-1][2]
                    section = "B"
            figs = []
            for k, (pg, r) in enumerate(regs):
                for fi, c in enumerate(figure_clusters(doc[pg], r)):
                    fn = f"{slug}_Q{qn}_p{pg + 1}_fig{fi + 1}.png"
                    save_png(doc[pg], c, os.path.join(IMG_DIR, fn), 170)
                    figs.append(f"assets/pages/physics/{fn}")
            refs = []
            if is_mcq:
                for k, (pg, r) in enumerate(regs):
                    fn = f"{slug}_Q{qn}_{k}.png"
                    save_png(doc[pg], r, os.path.join(REF_DIR, fn), 125)
                    refs.append(f"raw_batches/physics/_ref/{fn}")
            else:
                for pg, _ in regs:
                    fn = f"{slug}_p{pg + 1}.png"
                    if pg not in page_refs:
                        save_png(doc[pg], doc[pg].rect, os.path.join(REF_DIR, fn), 100)
                        page_refs[pg] = f"raw_batches/physics/_ref/{fn}"
                    refs.append(page_refs[pg])
            it = {
                "id": f"{slug}-Q{qn}",
                "subject": "physics",
                "level": level,
                "syllabus": syl,
                "year": year,
                "session": session,
                "paper": paper,
                "tz": tz,
                "qnum": qn,
                "section": section,
                "option": opt,
                "source": f"{year} {session} {paper} {tz} ({level}) · Q{qn}",
                "pdfFile": p["qp"]["file"],
                "pdfPage": regs[0][0] + 1 if regs else spi + 1,
                "msFile": p["ms"]["file"],
                "msAvailable": True,
                "hasDiagram": bool(figs),
                "diagramImages": figs,
                "questionRefImages": refs,
                "questionText": qtext,
            }
            if is_mcq:
                it["correctOption"] = key.get(qn, "")
                if not it["correctOption"]:
                    anomalies.append(f"{it['id']}: no answer key")
            else:
                ms_refs, ms_txt = [], []
                for pg, r in segs.get(qn, []):
                    ms_txt.append(clean_lines(span_lines(ms_doc[pg], r)))
                    fn = f"{slug}_MS_p{pg + 1}.png"
                    save_png(ms_doc[pg], ms_doc[pg].rect, os.path.join(REF_DIR, fn), 90)
                    ref = f"raw_batches/physics/_ref/{fn}"
                    if ref not in ms_refs:
                        ms_refs.append(ref)
                if not ms_txt:
                    anomalies.append(f"{it['id']}: no markscheme rows found")
                it["markschemeText"] = "\n---\n".join(ms_txt)
                it["markschemeRefImages"] = ms_refs
            items.append(it)
        doc.close()
        if ms_doc:
            ms_doc.close()

    # ---------------- SL/HL de-duplication: keep the SL copy, drop identical HL copies
    groups = defaultdict(list)
    for it in items:
        groups[(it["year"], it["session"], it["tz"], it["paper"])].append(it)
    drop = set()
    pairs_found = 0
    for key, grp in groups.items():
        sl = [x for x in grp if x["level"] == "SL"]
        hl = [x for x in grp if x["level"] == "HL"]
        for h in hl:
            nh = norm(h["questionText"])
            best, bs = None, 0.0
            for s in sl:
                ns = norm(s["questionText"])
                sm = difflib.SequenceMatcher(None, nh, ns, autojunk=False)
                if sm.real_quick_ratio() < 0.9 or sm.quick_ratio() < 0.9:
                    continue
                r = sm.ratio()
                if r > bs:
                    best, bs = s, r
            if best and bs >= 0.97 and (h.get("correctOption") == best.get("correctOption")):
                drop.add(h["id"])
                best.setdefault("alsoIn", []).append(h["id"])
                pairs_found += 1
    kept = [x for x in items if x["id"] not in drop]
    print(f"Extracted {len(items)} questions; {pairs_found} HL copies of SL questions merged -> {len(kept)} unique")

    # orphan figure files from dropped HL duplicates
    used = {im for it in kept for im in it["diagramImages"]}
    for it in items:
        if it["id"] in drop:
            for im in it["diagramImages"]:
                if im not in used and os.path.exists(os.path.join(ROOT, im)):
                    os.remove(os.path.join(ROOT, im))

    # ---------------- batching
    batches = defaultdict(list)
    for it in kept:
        y, ses, tz, pap, lvl = it["year"], it["session"][:3].lower(), it["tz"].lower(), it["paper"].lower(), it["level"].lower()
        if pap in ("p1", "p1a"):
            b = f"{pap}_{y}_{ses}_{tz}"
        elif pap == "p1b" or (pap == "p2" and y >= 2025):
            b = f"p1b_p2_{lvl}_{y}_{ses}_{tz}"
        else:
            b = f"{pap}_{lvl}_{y}_{ses}_{tz}"
        batches[b].append(it)
    for f in os.listdir(RAW_DIR):
        if f.endswith(".json") and not f.startswith("_"):
            os.remove(os.path.join(RAW_DIR, f))
    manifest = []
    for b in sorted(batches):
        arr = sorted(batches[b], key=lambda x: (x["paper"], 0 if x["level"] == "SL" else 1, x["qnum"]))
        fp = os.path.join(RAW_DIR, f"{b}.json")
        json.dump(arr, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        nimg = sum(len(x["questionRefImages"]) + len(x.get("markschemeRefImages", [])) for x in arr)
        manifest.append({"batch": b, "count": len(arr), "kb": round(os.path.getsize(fp) / 1024, 1), "refImages": nimg})
    report = {"selected": len(selected), "skippedDupBodies": skipped, "extracted": len(items),
              "mergedHlDuplicates": pairs_found, "unique": len(kept),
              "diagramPngs": len(used), "anomalies": anomalies, "batches": manifest}
    json.dump(report, open(os.path.join(RAW_DIR, "_extract_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Diagram PNGs: {len(used)} | anomalies: {len(anomalies)}")
    for a in anomalies:
        print("  ANOMALY:", a)
    print(f"Batches: {len(manifest)}")
    for m in manifest:
        print(f"  {m['batch']:34s} {m['count']:3d} Qs {m['kb']:7.1f} KB refs={m['refImages']}")


if __name__ == "__main__":
    main()
