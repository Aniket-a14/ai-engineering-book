import json
import math
import re
import sqlite3
import sys
from pathlib import Path

DOCS = {
    "policy#1": "Project files are retained for 90 days after project closure.",
    "security#1": "Only project members may read project files.",
    "backup#1": "Backups are retained for 30 days.",
}

def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def hash_embed(text, size=64):
    """Offline deterministic demo encoder; replace with Ollama for real semantics."""
    vector = [0.0] * size
    for token in tokens(text):
        vector[sum(token.encode()) % size] += 1.0
    norm = math.sqrt(sum(x*x for x in vector)) or 1.0
    return [x / norm for x in vector]

def cosine(a, b):
    return sum(x*y for x, y in zip(a, b))

def lexical(query, text):
    q, d = set(tokens(query)), set(tokens(text))
    return len(q & d) / max(1, len(q))

def connect(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS chunks (id TEXT PRIMARY KEY, revision TEXT NOT NULL, access_scope TEXT NOT NULL, body TEXT NOT NULL, vector TEXT NOT NULL)")
    db.commit()
    return db

def ingest(db, docs=DOCS, embed=hash_embed, scope="public"):
    for source, body in docs.items():
        document_id, revision = source.rsplit("#", 1) if "#" in source else (source, "unknown")
        db.execute("INSERT OR REPLACE INTO chunks VALUES (?, ?, ?, ?, ?)", (source, revision, scope, body, json.dumps(embed(body))))
    db.commit()

def search(db, query, embed=hash_embed, limit=3, scope="public"):
    rows = db.execute("SELECT id, body, vector FROM chunks WHERE access_scope=?", (scope,)).fetchall()
    qv = embed(query)
    ranked = []
    for source, body, vector_json in rows:
        semantic = cosine(qv, json.loads(vector_json))
        keyword = lexical(query, body)
        score = 0.5 * semantic + 0.5 * keyword
        ranked.append((score, source, body))
    return [(source, body, round(score, 3)) for score, source, body in sorted(ranked, reverse=True)[:limit] if score > 0]

def answer(query, hits):
    if not hits:
        return "I do not know from these documents.", []
    source, body, _ = hits[0]
    return f"{body} [{source}]", [source]

def ollama_embed(text, model="nomic-embed-text", url="http://localhost:11434/api/embed"):
    import httpx
    response = httpx.post(url, json={"model": model, "input": text}, timeout=30)
    response.raise_for_status()
    return response.json()["embeddings"][0]

def main():
    db = connect(Path(__file__).with_name("knowledge.db"))
    embed = ollama_embed if "--real" in sys.argv else hash_embed
    ingest(db, embed=embed)
    query = input("Question: ")
    hits = search(db, query, embed=embed)
    print(answer(query, hits)[0])

if __name__ == "__main__":
    main()
