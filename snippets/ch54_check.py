import csv
from io import StringIO

text = "team,minutes\nNorth,18\nSouth,25\nNorth,22\n"
rows = list(csv.DictReader(StringIO(text)))
values = [int(row["minutes"]) for row in rows]
assert len(rows) == 3 and all(value >= 0 for value in values)
print("rows:", len(rows))
print("mean minutes:", round(sum(values) / len(values), 1))
print("groups:", ", ".join(sorted({row["team"] for row in rows})))
