#!/usr/bin/env python3
"""Chemistry Stage 4: per-batch validation (gates 1-3, 5), orphan diagram cleanup (gate 4),
bundle build and real-KaTeX + VM load of the built bundle (gates 2 and 6).

Usage: python tools/chemistry/run_gates.py [--clean-orphans] [--build]
"""
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "chemistry"))
from validate_batch import validate  # noqa: E402

KATEX = os.path.join(ROOT, "raw_batches", "chemistry", "_katex.min.js")


def main():
    raws = sorted(glob.glob(os.path.join(ROOT, "raw_batches", "chemistry", "[a-z]*.json")))
    missing, failed, total = [], [], 0
    for r in raws:
        b = os.path.basename(r)
        c = os.path.join(ROOT, "compiled_batches", "chemistry", b)
        if not os.path.exists(c):
            missing.append(b)
            continue
        errs = validate(c, r)
        if errs:
            failed.append((b, errs[:3]))
        else:
            total += len(json.load(open(c, encoding="utf-8")))
    print(f"Gate 1: {len(raws)} raw batches | compiled+valid {len(raws) - len(missing) - len(failed)} | missing {len(missing)} | failing {len(failed)} | problems {total}")
    for b in missing:
        print("  MISSING", b)
    for b, e in failed:
        print("  FAIL", b, e)

    used = set()
    for c in glob.glob(os.path.join(ROOT, "compiled_batches", "chemistry", "*.json")):
        for p in json.load(open(c, encoding="utf-8")):
            used.update(p.get("diagramImages") or [])
    img_dir = os.path.join(ROOT, "assets", "pages", "chemistry")
    on_disk = {f"assets/pages/chemistry/{f}" for f in os.listdir(img_dir) if f.endswith(".png")} if os.path.isdir(img_dir) else set()
    orphans = sorted(on_disk - used)
    print(f"Gate 4: referenced {len(used)} | missing {len(used - on_disk)} | orphans {len(orphans)}")
    if "--clean-orphans" in sys.argv:
        if missing or failed:
            sys.exit("Refusing to delete orphans while batches are missing or failing.")
        for o in orphans:
            os.remove(os.path.join(ROOT, o))
        print(f"  removed {len(orphans)} orphan PNGs")

    if "--build" in sys.argv:
        if missing or failed:
            sys.exit("Refusing to build while batches are missing or failing.")
        subprocess.run([sys.executable, os.path.join(ROOT, "build_bundle.py"), "--subject", "chemistry"], check=True, cwd=ROOT)
        res = subprocess.run(
            ["node", os.path.join(ROOT, "tools", "chemistry", "katex_check.cjs"), KATEX,
             os.path.join(ROOT, "data", "chemistry", "all_problems.json")],
            cwd=ROOT,
        )
        if res.returncode:
            sys.exit("Gate 2/3 failed on the built bundle")
        js = (
            "const fs=require('fs'),vm=require('vm');const c={window:{}};"
            "for(const f of ['subjects.js','data/catalog.js','data/chemistry/bundle.js'])vm.runInNewContext(fs.readFileSync(f,'utf8'),c);"
            "const b=c.window.IBFOLIO_BUNDLES.chemistry,k=c.window.IBFOLIO_CATALOG.subjects.chemistry;"
            "console.log('Gate 6: total',b.meta.totalProblems,'SL',b.meta.slCount,'HL-only',b.meta.hlOnlyCount,'status',k.status,"
            "'papers',JSON.stringify(b.meta.paperCounts),'archetypes',b.archetypes.length,'mocks',b.mockPresets.length,'missingMs',b.meta.missingMsCount)"
        )
        subprocess.run(["node", "-e", js], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
