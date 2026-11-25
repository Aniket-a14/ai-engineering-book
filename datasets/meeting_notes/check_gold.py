#!/usr/bin/env python3
"""Check meeting_notes: 12 notes of 200-500 words, gold evidence quotes verbatim (stdlib only)."""
import json, sys
from pathlib import Path
root = Path(__file__).resolve().parent
notes = sorted(root.glob("[0-9][0-9]_*.txt"))
errs = []
if len(notes) != 12:
    errs.append(f"expected 12 notes, found {len(notes)}")
for p in notes:
    w = len(p.read_text(encoding="utf-8").split())
    if not 200 <= w <= 500:
        errs.append(f"{p.name}: {w} words")
gold = json.loads((root / "gold_requirements.json").read_text(encoding="utf-8"))
ids, total = set(), 0
for fn, block in gold["notes"].items():
    path = root / fn
    if not path.exists():
        errs.append(f"missing note {fn}"); continue
    text = path.read_text(encoding="utf-8")
    for r in block["requirements"]:
        total += 1
        if r["id"] in ids: errs.append(f"duplicate id {r['id']}")
        ids.add(r["id"])
        if r["type"] not in gold["fields"]["type"]: errs.append(f"{r['id']}: bad type")
        if r["priority"] not in gold["fields"]["priority"]: errs.append(f"{r['id']}: bad priority")
        if r["ambiguous"] and not r["ambiguity_reason"]: errs.append(f"{r['id']}: ambiguous without reason")
        if not r["ambiguous"] and r["ambiguity_reason"]: errs.append(f"{r['id']}: reason without flag")
        if r["source"] != "implicit" and r["evidence"] not in text:
            errs.append(f"{r['id']}: evidence not verbatim: {r['evidence'][:60]!r}")
        if r["source"] == "implicit" and r["evidence"] and r["evidence"] not in text:
            errs.append(f"{r['id']}: implicit evidence not verbatim")
print(f"notes: {len(notes)}; gold notes: {len(gold['notes'])}; gold requirements: {total}")
if errs:
    print("FAILED"); [print(" -", e) for e in errs]; sys.exit(1)
print("OK")
