from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples._kit.embeddings import OllamaEmbedder, cosine

ids = ["remote#0", "leave#0", "hours#0"]
docs = ["Staff may work remotely two days each week.", "Annual leave needs manager approval.", "Office hours end at five on Friday."]
cases = [("How often can I work from home?", "remote#0"), ("Who approves time off?", "leave#0")]
vectors = OllamaEmbedder().embed(docs)
scores = {"vector": [], "lexical": []}
for query, relevant in cases:
    qvec = OllamaEmbedder().embed([query])[0]
    rankings = {"vector": sorted(ids, key=lambda i: cosine(qvec, vectors[ids.index(i)]), reverse=True),
                "lexical": sorted(ids, key=lambda i: sum(t in docs[ids.index(i)].lower() for t in query.lower().split()), reverse=True)}
    for name, ranking in rankings.items():
        scores[name].append(float(ranking[0] == relevant))
for name, values in scores.items():
    print(f"{name} recall@1: {sum(values) / len(values):.2f}")
print("n=2 labelled questions; local corpus only")
