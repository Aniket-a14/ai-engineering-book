#!/usr/bin/env python3
"""Validate the Northwind dataset (stdlib only). Run: python validate.py"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
REQUIRED = ["id", "title", "category", "effective_date", "owner"]
CATEGORIES = {"HR", "IT", "Finance", "Operations", "Support", "Legal"}
TYPES = ["lookup", "numeric", "negation", "multi_doc", "vocabulary_mismatch",
         "rare_identifier", "contradiction", "unanswerable"]
errors = []


def err(msg):
    errors.append(msg)


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        err(f"{path.name}: no front matter")
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text


docs, texts = {}, {}
for p in sorted(DOCS.glob("*.md")):
    meta, text = parse(p)
    for k in REQUIRED:
        if not meta.get(k):
            err(f"{p.name}: missing front matter '{k}'")
    if meta.get("category") not in CATEGORIES:
        err(f"{p.name}: unknown category {meta.get('category')!r}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta.get("effective_date", "")):
        err(f"{p.name}: bad effective_date")
    did = meta.get("id", "")
    if did in docs:
        err(f"duplicate id {did}")
    words = len(text.split("---", 2)[2].split())
    if not 150 <= words <= 450:
        err(f"{p.name}: {words} words (need 150-450)")
    if not re.search(r"^# ", text, re.M):
        err(f"{p.name}: no H1 heading")
    docs[did] = {"meta": meta, "words": words, "file": p.name}
    texts[did] = text

# cross references must resolve; supersedes must resolve
for did, text in texts.items():
    for ref in set(re.findall(r"\bNW-(?:HR|IT|FIN|OPS|SUP|LEG)-\d{3}\b", text)):
        if ref not in docs:
            err(f"{did}: dangling cross-reference {ref}")
    sup = docs[did]["meta"].get("supersedes")
    if sup and sup.split()[0] not in docs:
        err(f"{did}: supersedes unknown doc {sup}")

# questions
qs = []
qpath = ROOT / "eval_questions.jsonl"
for n, line in enumerate(qpath.read_text(encoding="utf-8").splitlines(), 1):
    if not line.strip():
        continue
    try:
        qs.append(json.loads(line))
    except json.JSONDecodeError as e:
        err(f"eval_questions line {n}: bad JSON {e}")

if len(qs) != 48:
    err(f"expected 48 questions, found {len(qs)}")
ids = [q.get("id") for q in qs]
if len(set(ids)) != len(ids):
    err("duplicate question ids")
KEYS = {"id", "question", "type", "gold_answer", "gold_doc_ids", "gold_snippet"}
for q in qs:
    qid = q.get("id")
    if set(q) != KEYS:
        err(f"{qid}: keys {sorted(q)} != {sorted(KEYS)}")
        continue
    if q["type"] not in TYPES:
        err(f"{qid}: bad type {q['type']}")
    if q["type"] == "unanswerable":
        if q["gold_answer"] or q["gold_doc_ids"] or q["gold_snippet"]:
            err(f"{qid}: unanswerable must have empty answer/ids/snippet")
        continue
    if not q["gold_answer"] or not q["gold_snippet"] or not q["gold_doc_ids"]:
        err(f"{qid}: answerable question has empty gold fields")
        continue
    for d in q["gold_doc_ids"]:
        if d not in docs:
            err(f"{qid}: unknown doc id {d}")
    if q["type"] in ("multi_doc", "contradiction") and len(q["gold_doc_ids"]) < 2:
        err(f"{qid}: {q['type']} needs >= 2 gold docs")
    # snippet parts are separated by newlines; each part must be verbatim in a
    # gold doc, and every gold doc must support at least one part.
    parts = [s for s in q["gold_snippet"].split("\n") if s.strip()]
    used = set()
    for part in parts:
        hit = [d for d in q["gold_doc_ids"] if d in texts and part in texts[d]]
        if not hit:
            err(f"{qid}: snippet not verbatim in gold docs: {part[:70]!r}")
        used.update(hit)
    for d in q["gold_doc_ids"]:
        if d in texts and d not in used:
            err(f"{qid}: gold doc {d} supports no snippet part")

counts = Counter(q.get("type") for q in qs)
if counts["unanswerable"] < 8:
    err(f"need >= 8 unanswerable, found {counts['unanswerable']}")
for t in TYPES:
    if counts[t] == 0:
        err(f"no questions of type {t}")

# summary
print(f"documents: {len(docs)}")
print("by category:", dict(Counter(d['meta'].get('category') for d in docs.values())))
w = [d["words"] for d in docs.values()]
if w:
    print(f"words per doc: min {min(w)}, max {max(w)}, mean {sum(w)/len(w):.0f}")
print(f"questions: {len(qs)}")
for t in TYPES:
    print(f"  {t:20s} {counts[t]}")
if errors:
    print(f"\nFAILED with {len(errors)} problem(s):")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nOK: all checks passed")
