#!/usr/bin/env python3
"""Validate one or more compiled Economics JSON batches against all IBfolio quality gates."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUBJECTS_JSON = os.path.join(ROOT, "data", "subjects.json")

CANONICAL_ARCHETYPES = {
    "Scarcity, Opportunity Cost & PPC",
    "Economic Methodology & Circular Flow",
    "Demand & Determinants of Demand",
    "Supply & Determinants of Supply",
    "Market Equilibrium, Consumer/Producer Surplus & Allocative Efficiency",
    "Behavioural Economics, Biases & Nudges",
    "Price & Income Elasticity of Demand (PED / YED)",
    "Price Elasticity of Supply (PES)",
    "Indirect Taxes, Subsidies & Price Controls",
    "Externalities & Market Failure Intervention",
    "Public Goods & Common Pool Resources",
    "Asymmetric Information, Adverse Selection & Moral Hazard",
    "Market Power, Perfect Competition, Monopoly & Oligopoly",
    "Costs, Revenues & Profit Maximization",
    "Market Inability to Achieve Equity",
    "National Income Accounting (GDP, GNI & Business Cycle)",
    "AD/AS Equilibrium & Keynesian vs Monetarist Views",
    "Economic Growth, Unemployment & Inflation",
    "Phillips Curve & Macroeconomic Trade-Offs",
    "Income Inequality, Poverty & Gini / Lorenz Curve",
    "Monetary Policy & Interest Rates",
    "Fiscal Policy, Multiplier & Government Debt",
    "Market-Based & Interventionist Supply-Side Policies",
    "Comparative Advantage & Gains from Free Trade",
    "Tariffs, Quotas & Export Subsidies",
    "Arguments For & Against Trade Protection",
    "Economic Integration & Trading Blocs",
    "Exchange Rates (Floating, Fixed & Managed)",
    "Balance of Payments, Current Account & Marshall-Lerner",
    "Sustainable Development & Environmental Goals",
    "Measuring Economic Development (HDI & Multidimensional)",
    "Barriers to Economic Growth & Development",
    "Growth & Development Strategies (Aid, FDI, Trade & Debt)",
}

PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|UNCLEAR|raw PDF|flattened|missing table|see PDF)\b", re.I)
CURRENCY_DOLLAR_RE = re.compile(r"(?<!\\)(?:US|AU|NZ|HK|CA|S|C|A)?\$\d")
SMART_QUOTE_RE = re.compile(r"``|''")
CTRL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def load_econ_subtopics():
    with open(SUBJECTS_JSON, encoding="utf-8") as f:
        subjects = json.load(f)
    econ = next(s for s in subjects if s["id"] == "economics")
    valid = {}
    for t in econ["topics"]:
        for s in t["subtopics"]:
            valid[s["code"]] = (int(t["topic"]), s["level"])
    return valid


def check_balanced_dollar(text: str) -> bool:
    s = text.replace(r"\$", "")
    if s.count("$$") % 2 != 0:
        return False
    return s.replace("$$", "").count("$") % 2 == 0


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{path}.{k}" if path else k)


def validate_file(compiled_path: str, raw_path: str | None = None) -> list[str]:
    errors = []
    valid_subs = load_econ_subtopics()
    try:
        with open(compiled_path, encoding="utf-8") as f:
            items = json.load(f)
    except Exception as e:
        return [f"JSON parse error: {e}"]

    if not isinstance(items, list) or not items:
        return ["Root must be a non-empty JSON array"]

    expected_ids = None
    if raw_path and os.path.exists(raw_path):
        with open(raw_path, encoding="utf-8") as f:
            raw_items = json.load(f)
        expected_ids = [r["id"] for r in raw_items]
        got_ids = [x.get("id") for x in items if isinstance(x, dict)]
        missing = [i for i in expected_ids if i not in got_ids]
        extra = [i for i in got_ids if i not in expected_ids]
        if missing:
            errors.append(f"Missing {len(missing)} raw IDs: {missing[:5]}")
        if extra:
            errors.append(f"Unexpected {len(extra)} extra IDs: {extra[:5]}")

    seen_ids = set()
    for idx, p in enumerate(items):
        if not isinstance(p, dict):
            errors.append(f"[{idx}] not a dict")
            continue
        pid = p.get("id", f"idx-{idx}")
        if not isinstance(pid, str) or not re.fullmatch(r"econ-[A-Za-z0-9._-]{1,120}", pid):
            errors.append(f"[{idx}] invalid ID: {pid!r}")
        if pid in seen_ids:
            errors.append(f"{pid}: duplicate ID")
        seen_ids.add(pid)

        if p.get("subject") != "economics":
            errors.append(f"{pid}: subject must be 'economics'")
        if p.get("level") not in ("SL", "HL"):
            errors.append(f"{pid}: invalid level {p.get('level')!r}")
        if p.get("paper") not in ("P1", "P2", "P3"):
            errors.append(f"{pid}: invalid paper {p.get('paper')!r}")
        if p.get("questionType") not in ("essay", "data", "policy"):
            errors.append(f"{pid}: invalid questionType {p.get('questionType')!r}")

        sub = p.get("subtopic")
        if sub not in valid_subs:
            errors.append(f"{pid}: invalid subtopic {sub!r}")
        else:
            exp_topic, sub_lvl = valid_subs[sub]
            if p.get("topic") != exp_topic:
                errors.append(f"{pid}: topic {p.get('topic')} != expected {exp_topic} for subtopic {sub}")
            if (sub_lvl == "HL" or p.get("paper") == "P3") and p.get("level") != "HL":
                errors.append(f"{pid}: HL subtopic/P3 must have level='HL'")

        if p.get("archetype") not in CANONICAL_ARCHETYPES:
            errors.append(f"{pid}: non-canonical archetype {p.get('archetype')!r}")

        parts = p.get("parts")
        if not isinstance(parts, list) or not parts:
            errors.append(f"{pid}: parts must be a non-empty list")
        else:
            pm = sum(int(pt.get("marks") or 0) for pt in parts)
            if pm != int(p.get("marks") or 0):
                errors.append(f"{pid}: marks={p.get('marks')} != sum(part.marks)={pm}")

        steps = p.get("steps")
        if p.get("msAvailable", True) and (not isinstance(steps, list) or not steps):
            errors.append(f"{pid}: steps must be non-empty when msAvailable=true")

        for img in p.get("diagramImages") or []:
            full_img = os.path.join(ROOT, img)
            if not os.path.isfile(full_img) or os.path.getsize(full_img) == 0:
                errors.append(f"{pid}: missing/empty diagram {img}")

        # String hygiene checks
        for fpath, text in walk_strings(p):
            if CTRL_CHAR_RE.search(text):
                errors.append(f"{pid}.{fpath}: control character found")
            if SMART_QUOTE_RE.search(text):
                errors.append(f"{pid}.{fpath}: LaTeX smart quote (`` or '') found")
            if PLACEHOLDER_RE.search(text):
                m = PLACEHOLDER_RE.search(text)
                errors.append(f"{pid}.{fpath}: placeholder/meta note {m.group(0)!r}")
            if not check_balanced_dollar(text):
                errors.append(f"{pid}.{fpath}: unbalanced $ delimiter")
            # Detect bare currency $ outside math mode (strip $$...$$ and $...$ first)
            stripped = re.sub(r"\$\$[\s\S]*?\$\$", "", text.replace(r"\$", ""))
            stripped = re.sub(r"\$[^$\n]+?\$", "", stripped)
            if "$" in stripped:
                errors.append(f"{pid}.{fpath}: stray bare $ outside math")
            # Also catch US$1.90 or $500 mistakenly paired into fake math or prose
            if re.search(r"(?:US|AU|NZ|HK|CA|S)\$\d", text):
                errors.append(f"{pid}.{fpath}: bare currency prefix like US$1.90 found — replace with USD 1.90")
            # Catch KaTeX \,^ error
            if re.search(r"\\[,;!]\^", text):
                errors.append(f"{pid}.{fpath}: KaTeX spacing-superscript error (use \\,{{}}^)")

    return errors


def main():
    if len(sys.argv) < 2:
        print("Usage: validate_batch.py <compiled.json> [raw.json]")
        sys.exit(2)
    compiled = sys.argv[1]
    raw = sys.argv[2] if len(sys.argv) > 2 else None
    errs = validate_file(compiled, raw)
    if errs:
        print(f"FAIL ({len(errs)} errors) in {compiled}:")
        for e in errs[:40]:
            print("  -", e)
        sys.exit(1)
    with open(compiled, encoding="utf-8") as f:
        n = len(json.load(f))
    print(f"OK: {compiled} ({n} problems, 0 errors)")


if __name__ == "__main__":
    main()
