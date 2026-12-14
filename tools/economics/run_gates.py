#!/usr/bin/env python3
"""Run Gates 1, 3, 4, 5, 6 on compiled Economics batches and bundle."""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DIR = os.path.join(ROOT, "raw_batches", "economics")
COMP_DIR = os.path.join(ROOT, "compiled_batches", "economics")
IMG_DIR = os.path.join(ROOT, "assets", "pages", "economics")

raw_files = sorted(glob.glob(os.path.join(RAW_DIR, "p*.json")))
print(f"Checking {len(raw_files)} raw/compiled batch pairs...")

failed = 0
total_q = 0
all_ids = set()
referenced_imgs = set()

for rf in raw_files:
    bname = os.path.basename(rf)
    cf = os.path.join(COMP_DIR, bname)
    if not os.path.exists(cf):
        print(f"MISSING COMPILED BATCH: {cf}")
        failed += 1
        continue
    res = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tools", "economics", "validate_batch.py"), cf, rf],
        capture_output=True, text=True,
    )
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        failed += 1
    else:
        arr = json.load(open(cf, encoding="utf-8"))
        total_q += len(arr)
        for p in arr:
            all_ids.add(p["id"])
            for im in p.get("diagramImages") or []:
                referenced_imgs.add(os.path.normpath(os.path.join(ROOT, im)))

print(f"Gate 1 batch parity: {total_q} total problems, {len(all_ids)} unique IDs, {failed} failed batches")

# Check for orphan PNGs in assets/pages/economics/
disk_imgs = {os.path.normpath(p) for p in glob.glob(os.path.join(IMG_DIR, "*.png"))}
orphans = sorted(disk_imgs - referenced_imgs)
missing_imgs = sorted(p for p in referenced_imgs if not os.path.isfile(p) or os.path.getsize(p) == 0)
print(f"Gate 4 diagrams: referenced={len(referenced_imgs)}, onDisk={len(disk_imgs)}, missing={len(missing_imgs)}, orphans={len(orphans)}")
if missing_imgs:
    print("  MISSING IMGS:", missing_imgs[:10])
if orphans:
    print("  ORPHAN IMGS (will inspect/clean):", [os.path.basename(x) for x in orphans[:10]])

if failed or missing_imgs:
    sys.exit(1)
