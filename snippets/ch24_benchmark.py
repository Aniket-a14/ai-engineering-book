import sqlite3, statistics, time
import numpy as np
import chromadb
from qdrant_client import QdrantClient, models

ids = ["leave", "remote", "hours"]
vecs = [[1., 0.], [0., 1.], [.7, .7]]
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE v (id TEXT, team TEXT, x REAL, y REAL)")
db.executemany("INSERT INTO v VALUES (?, ?, ?, ?)", [(i, "office" if i == "hours" else "people", *v) for i, v in zip(ids, vecs)])
def scan():
    rows = db.execute("SELECT id, x, y FROM v WHERE team='people'").fetchall()
    return rows[int(np.argmax(np.array([r[1:] for r in rows]) @ [0., 1.]))][0]
c = chromadb.Client(); col = c.create_collection("bench", embedding_function=None)
col.add(ids=ids, embeddings=vecs, metadatas=[{"team":"people"}, {"team":"people"}, {"team":"office"}])
def chroma(): return col.query(query_embeddings=[[0., 1.]], n_results=1, where={"team":"people"})["ids"][0][0]
q = QdrantClient(":memory:"); q.create_collection("bench", vectors_config=models.VectorParams(size=2, distance=models.Distance.COSINE))
q.upsert("bench", points=[models.PointStruct(id=n, vector=v, payload={"team":"office" if i == "hours" else "people"}) for n, (i, v) in enumerate(zip(ids, vecs), 1)])
def qdrant(): return q.query_points("bench", query=[0., 1.], query_filter=models.Filter(must=[models.FieldCondition(key="team", match=models.MatchValue(value="people"))]), limit=1).points[0].id
for name, fn in (("SQLite+NumPy", scan), ("Chroma", chroma), ("Qdrant-local", qdrant)):
    times = []
    for _ in range(100):
        start = time.perf_counter(); fn(); times.append((time.perf_counter() - start) * 1000)
    print(f"{name}: p50={statistics.median(times):.3f} ms, p95={sorted(times)[94]:.3f} ms")
