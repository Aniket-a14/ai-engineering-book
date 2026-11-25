"""A small, safe grouped-mean program using a fixed CSV fixture."""
import csv
import io

DATA = """region,minutes
North,20
South,25
North,24
South,15
"""
rows = list(csv.DictReader(io.StringIO(DATA)))
if not rows or len(rows) > 10000:
    raise ValueError("CSV must contain 1 to 10000 rows")
groups = {}
for row in rows:
    if row["region"] not in {"North", "South"}:
        raise ValueError("unknown region")
    groups.setdefault(row["region"], []).append(float(row["minutes"]))
means = {key: round(sum(values) / len(values), 1)
         for key, values in sorted(groups.items())}
highest = max(means, key=means.get)
print(f"rows: {len(rows)}")
print(f"means: {means}")
print(f"highest: {highest} ({means[highest]} minutes)")
print("chart: " + " | ".join(f"{key}: {value}" for key, value in means.items()))
