from collections import Counter
from math import log

docs = {"leave": "Annual leave needs manager approval", "remote": "Remote work is allowed two days", "hours": "Office closes at five Friday"}
query = "How many days can staff work from home"
tokens = {k: v.lower().split() for k, v in docs.items()}
terms = query.lower().split(); avg = sum(map(len, tokens.values())) / len(tokens)
def bm25(key):
    score = 0.0
    for term in terms:
        df = sum(term in row for row in tokens.values()); tf = tokens[key].count(term)
        if tf:
            idf = log(1 + (len(docs)-df+0.5)/(df+0.5))
            score += idf * tf * 2.2 / (tf + 1.2*(0.25 + 0.75*len(tokens[key])/avg))
    return score
lex = sorted(docs, key=bm25, reverse=True)
semantic = ["remote", "leave", "hours"]
fused = Counter()
for ranking in (lex, semantic):
    for rank, key in enumerate(ranking, 1): fused[key] += 1/(60+rank)
print("BM25:", ", ".join(lex))
print("RRF:", ", ".join(k for k, _ in fused.most_common()))
