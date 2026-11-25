"""Compare fixed local prompts; raw records are kept as JSON Lines."""
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
CASES = [{"id": "one", "prompt": 'Return JSON with {"label":"ok"}.', "expected": {"label": "ok"}},
         {"id": "two", "prompt": 'Return JSON with {"label":"ready"}.', "expected": {"label": "ready"}}]


def ask(model, prompt, mode="mock"):
    if mode == "mock":
        label = "ready" if "ready" in prompt else "ok"
        return json.dumps({"label": label}), None
    body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                       "format": "json"}).encode()
    req = urllib.request.Request("http://localhost:11434/api/generate", body,
                                 {"Content-Type": "application/json"})
    result = json.loads(urllib.request.urlopen(req, timeout=120).read())
    tokens = result.get("eval_count")
    duration = result.get("eval_duration")
    rate = round(tokens / (duration / 1_000_000_000), 2) if tokens and duration else None
    return result["response"], rate


def write_report(records, path=None):
    path = path or ROOT / "report.md"
    run_id = records[0]["run_id"] if records else "no run"
    versions = sorted({row["mode"] for row in records})
    ollama_version = "n/a"
    if "ollama" in versions:
        try:
            version_data = json.loads(urllib.request.urlopen("http://localhost:11434/api/version", timeout=2).read())
            ollama_version = version_data.get("version", "unknown")
        except Exception:
            ollama_version = "unavailable"
    lines = ["# Local benchmark report", "", f"Run: {run_id}", f"Python: {sys.version.split()[0]}", f"Platform: {platform.platform()}", f"Ollama: {ollama_version}", "", "This report summarises one invocation. Raw JSONL records are append-only.", "", "| Mode | Model | Score | Valid | Median seconds | Tokens/s | Memory |", "|---|---|---:|---:|---:|---:|---:|"]
    for mode, model in sorted({(row["mode"], row["model"]) for row in records}):
        group = [row for row in records if row["mode"] == mode and row["model"] == model]
        times = sorted(row["seconds"] for row in group)
        median = times[len(times) // 2] if len(times) % 2 else sum(times[len(times)//2-1:len(times)//2+1]) / 2
        rates = [row["tokens_per_second"] for row in group if row["tokens_per_second"] is not None]
        tokens = round(sum(rates) / len(rates), 2) if rates else "n/a"
        valid = sum(row["valid"] for row in group)
        score = sum(row["task_score"] for row in group)
        lines.append(f"| {mode} | {model} | {score}/{len(group)} | {valid}/{len(group)} | {median:.4f} | {tokens} | n/a |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(models, mode="mock", output=ROOT / "runs.jsonl"):
    records = []
    run_id = datetime.now(timezone.utc).isoformat()
    for model in models:
        for case in CASES:
            start = time.perf_counter()
            raw, tokens_per_second = ask(model, case["prompt"], mode)
            seconds = 0.0 if mode == "mock" else time.perf_counter() - start
            value = None
            try:
                value = json.loads(raw)
                valid = isinstance(value, dict) and isinstance(value.get("label"), str)
            except (json.JSONDecodeError, TypeError):
                valid = False
            record = {"schema_version": 1, "run_id": run_id, "mode": mode, "model": model, "case": case["id"],
                     "prompt": case["prompt"], "raw": raw, "valid": valid,
                     "seconds": round(seconds, 4), "tokens_per_second": tokens_per_second, "memory_mb": None}
            record["task_score"] = bool(valid and value == case["expected"]) if "value" in locals() else False
            records.append(record)
    with open(output, "a", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, sort_keys=True) + "\n")
    write_report(records)
    return records


if __name__ == "__main__":
    mode = os.getenv("BENCH_MODE", "mock")
    models = os.getenv("BENCH_MODELS", "mock-a,mock-b").split(",")
    for row in run(models, mode):
        print(json.dumps({k: row[k] for k in ("mode", "model", "case", "task_score", "valid", "tokens_per_second", "memory_mb")}))
