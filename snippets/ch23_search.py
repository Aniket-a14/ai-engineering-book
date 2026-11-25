import json
from pathlib import Path
import httpx
import numpy as np

root = Path(__file__).resolve().parents[2]
records = [json.loads(line) for line in (root / "datasets/semantic_search_40.jsonl").read_text().splitlines()]
question = "How many days can I work from home?"
response = httpx.post("http://localhost:11434/api/embed", json={
    "model": "nomic-embed-text", "input": [r["text"] for r in records] + [question]
}, timeout=60)
response.raise_for_status()
vectors = np.asarray(response.json()["embeddings"], dtype=np.float32)
passages, query = vectors[:-1], vectors[-1]
scores = passages @ query / (np.linalg.norm(passages, axis=1) * np.linalg.norm(query))
for i in np.argsort(scores)[::-1][:3]:
    print(f"{scores[i]:.3f} | {records[i]['id']} | {records[i]['text']}")
