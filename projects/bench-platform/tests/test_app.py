import json
from app import run, write_report


def test_mock_benchmark_persists_raw_output(tmp_path):
    target = tmp_path / "records.jsonl"
    import app
    app.ROOT = tmp_path
    rows = run(["mock-a"], output=target)
    assert len(rows) == 2 and all(row["valid"] and row["task_score"] for row in rows)
    saved = [json.loads(line) for line in target.read_text().splitlines()]
    assert [row["prompt"] for row in saved] == [row["prompt"] for row in __import__("app").CASES]
    assert all(row["mode"] == "mock" and row["raw"] for row in saved)
    assert (tmp_path / "report.md").exists()
