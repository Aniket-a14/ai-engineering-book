import httpx

facts = ["The user prefers remote work.", "The user prefers a hybrid work schedule.", "The user likes concise replies."]
r = httpx.post("http://localhost:11434/api/embed", json={
    "model":"nomic-embed-text", "input":facts+["What is the user's current work mode?"]
}, timeout=60)
r.raise_for_status(); vectors = r.json()["embeddings"]
cos = lambda a,b: sum(x*y for x,y in zip(a,b))/((sum(x*x for x in a)*sum(y*y for y in b))**0.5)
ages = [90, 2, 8]; importance = [0.7, 0.6, 0.4]
scores = [0.7*cos(v, vectors[-1]) + 0.2/(1+age/30) + 0.1*imp for v,age,imp in zip(vectors,ages,importance)]
for i in sorted(range(len(facts)), key=lambda j:scores[j], reverse=True)[:2]:
    print(f"{scores[i]:.3f} | {facts[i]}")
print("Filter inactive and private records before scoring.")
