import sys
import httpx

chunks = [("leave#0", "Annual leave needs manager approval."),
          ("remote#0", "Staff may work remotely two days each week.")]
args = [arg for arg in sys.argv[1:] if arg != "--mock"]
question = " ".join(args) or "How many remote days are allowed?"
mock = "--mock" in sys.argv
if mock:
    chosen = 1
    answer = "I do not know." if "wifi" in question.lower() else "Staff may work remotely two days each week. [remote#0]"
else:
    docs = [text for _, text in chunks] + [question]
    r = httpx.post("http://localhost:11434/api/embed", json={"model":"nomic-embed-text", "input":docs}, timeout=60)
    r.raise_for_status(); vectors = r.json()["embeddings"]
    cos = lambda a,b: sum(x*y for x,y in zip(a,b))/((sum(x*x for x in a)*sum(y*y for y in b))**0.5)
    chosen = max(range(len(chunks)), key=lambda i:cos(vectors[i], vectors[-1]))
    confidence = cos(vectors[chosen], vectors[-1])
    if confidence < 0.4:
        print("I do not know. Similarity is below the example threshold.")
        raise SystemExit(0)
    context = f"[{chunks[chosen][0]}] {chunks[chosen][1]}"
    payload = {"model":"qwen3:1.7b", "stream":False, "messages":[
        {"role":"system", "content":"Answer only from the supplied handbook. Cite its exact ID. If unsupported, say I do not know."},
        {"role":"user", "content":f"Handbook:\n{context}\nQuestion: {question}"}]}
    r = httpx.post("http://localhost:11434/api/chat", json=payload, timeout=120)
    r.raise_for_status(); answer = r.json()["message"]["content"].strip()
print(f"[{chunks[chosen][0]}] {chunks[chosen][1]}")
print(answer)
