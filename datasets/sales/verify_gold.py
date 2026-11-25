#!/usr/bin/env python3
"""Independently recompute every gold answer in questions.jsonl with plain csv code (stdlib only)."""
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent


def norm_region(s):
    k = "".join(ch for ch in s.lower() if ch.isalpha())
    table = {"nwest": "northwest", "neast": "northeast", "seast": "southeast", "swest": "southwest"}
    k = table.get(k, k)
    return {"northwest": "North West", "northeast": "North East", "southeast": "South East",
            "southwest": "South West", "london": "London", "midlands": "Midlands",
            "scotland": "Scotland", "wales": "Wales"}[k]


def parse_date(s):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    raise ValueError(s)


with open(HERE / "orders.csv", newline="", encoding="utf-8") as f:
    raw = list(csv.DictReader(f))
with open(HERE / "customers.csv", newline="", encoding="utf-8") as f:
    customers = list(csv.DictReader(f))

seen, clean = set(), []
for r in raw:
    if r["order_id"] in seen:
        continue
    seen.add(r["order_id"])
    q = int(r["quantity"])
    if q <= 0:
        continue
    price = float(r["unit_price"])
    disc = float(r["discount"]) if r["discount"] != "" else 0.0
    clean.append({
        "region": norm_region(r["region"]), "product": r["product"], "qty": q,
        "disc": disc, "seg": r["customer_segment"] or "Unknown",
        "ret": r["returned"] == "yes", "date": parse_date(r["order_date"]),
        "rev": q * price * (1 - disc),
    })

ids = [r["order_id"] for r in raw]
rev_region, units, seg_n, seg_ret, rev_month = (defaultdict(float), defaultdict(int),
                                                 defaultdict(int), defaultdict(int), defaultdict(float))
for c in clean:
    rev_region[c["region"]] += c["rev"]
    units[c["product"]] += c["qty"]
    seg_n[c["seg"]] += 1
    seg_ret[c["seg"]] += c["ret"]
    rev_month[c["date"].strftime("%Y-%m")] += c["rev"]
rates = {s: 100 * seg_ret[s] / seg_n[s] for s in seg_n if s != "Unknown"}
top_seg = max(rates, key=rates.get)
top_region = max(rev_region, key=rev_region.get)
top_product = max(units, key=units.get)
disc_pos = [c["disc"] for c in clean if c["disc"] > 0]
ent = [c["rev"] for c in clean if c["seg"] == "Enterprise"]
pub = [float(c["credit_limit"]) for c in customers if c["segment"] == "Public Sector" and c["credit_limit"] != ""]

expected = {
    "s01": len(raw),
    "s02": sum(1 for v in __import__("collections").Counter(ids).values() if v > 1),
    "s03": len(clean),
    "s04": len({r["region"] for r in raw}),
    "s05": sum(1 for r in raw if r["customer_segment"] == ""),
    "s06": round(sum(c["rev"] for c in clean), 2),
    "s07": {"region": top_region, "revenue": round(rev_region[top_region], 2)},
    "s08": {"product": top_product, "units": units[top_product]},
    "s09": round(sum(disc_pos) / len(disc_pos), 4),
    "s10": round(100 * sum(c["ret"] for c in clean) / len(clean), 2),
    "s11": {"segment": top_seg, "return_rate_percent": round(rates[top_seg], 2)},
    "s12": max(rev_month, key=rev_month.get),
    "s13": round(sum(c["rev"] for c in clean if c["date"] >= datetime(2025, 10, 1).date()), 2),
    "s14": round(sum(ent) / len(ent), 2),
    "s15": round(sum(pub) / len(pub), 2),
}


def close(a, b, tol):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(close(a[k], b[k], tol) for k in a)
    if isinstance(a, (int, float)) and not isinstance(a, bool):
        return abs(a - b) <= tol + 1e-9
    return a == b


bad = 0
questions = [json.loads(l) for l in open(HERE / "questions.jsonl", encoding="utf-8") if l.strip()]
assert len(questions) == 15, f"expected 15 questions, got {len(questions)}"
for q in questions:
    ok = close(q["gold_answer"], expected[q["id"]], q["tolerance"])
    print(f"{q['id']}: {'OK ' if ok else 'MISMATCH'} gold={q['gold_answer']} independent={expected[q['id']]}")
    bad += not ok
print("all gold answers verified" if not bad else f"{bad} mismatches")
sys.exit(1 if bad else 0)
