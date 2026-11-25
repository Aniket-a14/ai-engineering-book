import json
from pathlib import Path
import httpx

root = Path(__file__).resolve().parents[2]
passages = [json.loads(x) for x in (root / "datasets/semantic_search_40.jsonl").read_text().splitlines()]
cases = [json.loads(x) for x in (root / "datasets/rag_eval_40.jsonl").read_text().splitlines()]
def embed(texts):
    r = httpx.post("http://localhost:11434/api/embed", json={"model":"nomic-embed-text", "input":texts}, timeout=120)
    r.raise_for_status(); return r.json()["embeddings"]
def cosine(a,b):
    return sum(x*y for x,y in zip(a,b))/((sum(x*x for x in a)*sum(y*y for y in b))**0.5)
texts = [p["text"] for p in passages]
vectors = embed(texts + [c["question"] for c in cases])
found = 0; lexical_hits = 0; ranked = []
for i, case in enumerate(cases):
    qv = vectors[len(texts)+i]
    order = sorted(range(len(texts)), key=lambda j:cosine(qv,vectors[j]), reverse=True)
    if case["relevant_id"]:
        found += case["relevant_id"] == passages[order[0]]["id"]
        words = set(case["question"].lower().split())
        lexical = max(range(len(texts)), key=lambda j:len(words & set(texts[j].lower().split())))
        lexical_hits += case["relevant_id"] == passages[lexical]["id"]
    ranked.append(order)
print(f"answerable questions: {sum(c['relevant_id'] is not None for c in cases)}")
print(f"vector recall@1: {found/30:.2f}")
print(f"keyword recall@1: {lexical_hits/30:.2f}")
print(f"unanswerable questions: {sum(c['relevant_id'] is None for c in cases)}")
print("Review abstention and citation support separately.")
