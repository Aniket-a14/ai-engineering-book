"""Safe, read-only CSV analysis with a mock or local Ollama planner."""
import csv
import json
from datetime import date
import os
import sys
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data" / "deliveries.csv"
ALLOWED = {"region", "minutes", "date"}


def plan(question, columns, mode="mock"):
    if mode == "ollama":
        body = json.dumps({"model": os.getenv("OLLAMA_MODEL", "qwen3:1.7b"),
            "stream": False, "format": "json", "messages": [
            {"role": "system", "content": "Return JSON only: {\"operation\":\"mean_by_region\",\"column\":\"minutes\"}. Only these fields and values are allowed."},
            {"role": "user", "content": question + " Columns: " + ",".join(columns)}]}).encode()
        request = urllib.request.Request("http://localhost:11434/api/chat", body,
                                         {"Content-Type": "application/json"})
        result = json.loads(urllib.request.urlopen(request, timeout=60).read())
        proposed = json.loads(result["message"]["content"])
    else:
        proposed = {"operation": "mean_by_region", "column": "minutes"}
    return validate_plan(proposed, columns)


def validate_plan(proposed, columns):
    if proposed != {"operation": "mean_by_region", "column": "minutes"}:
        raise ValueError("unsupported plan")
    if proposed["column"] not in ALLOWED or proposed["column"] not in columns:
        raise ValueError("unknown column")
    return proposed


def analyse(path=DATA, question="Which region has the highest average delivery time in this dataset?", mode="mock"):
    with open(path, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
    columns = reader.fieldnames or []
    if not rows or len(rows) > 10000:
        raise ValueError("CSV must contain 1 to 10000 rows")
    chosen = plan(question, columns, mode)
    groups = {}
    for row in rows:
        if set(row) != set(columns):
            raise ValueError("malformed row")
        try:
            date.fromisoformat(row["date"])
        except (KeyError, ValueError):
            raise ValueError("invalid date") from None
        try:
            groups.setdefault(row["region"], []).append(float(row[chosen["column"]]))
        except (KeyError, ValueError):
            raise ValueError("invalid region or numeric value") from None
    result = {name: round(sum(values) / len(values), 1)
              for name, values in sorted(groups.items())}
    best = max(result, key=result.get)
    return {"rows": len(rows), "means": result, "highest": best,
            "minutes": result[best], "chart": " | ".join(
                f"{name}: {'#' * round(value / 5)} {value}" for name, value in result.items())}


if __name__ == "__main__":
    result = analyse(mode=sys.argv[1] if len(sys.argv) > 1 else "mock")
    output = Path(__file__).parent / "output"
    output.mkdir(exist_ok=True)
    trace = {"question": "Which region has the highest average delivery time in this dataset?", "plan": {"operation": "mean_by_region", "column": "minutes"}, "rows": result["rows"], "verified": result["means"] == {"North": 22.0, "South": 20.0}, "result": result}
    with (output / "trace.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(trace) + "\n")
    print(json.dumps(result, indent=2))
