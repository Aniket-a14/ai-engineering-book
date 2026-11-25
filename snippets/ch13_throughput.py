import httpx
model = "llama3.2:1b"
r = httpx.post("http://localhost:11434/api/chat", json={"model":model,"stream":False,"think":False,"messages":[{"role":"user","content":"Write a short greeting."}],"options":{"temperature":0,"num_predict":32}}, timeout=90)
r.raise_for_status(); d = r.json(); n = d.get("eval_count", 0); seconds = d.get("eval_duration", 0)/1e9
print("provider: local Ollama")
print(f"{d['model']}: {n} tokens in {seconds:.3f}s")
print(f"decode throughput: {n/seconds:.1f} tokens/s" if seconds else "unavailable")
