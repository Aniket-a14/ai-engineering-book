import time, httpx
cases = [("math", "What is 19 + 23? Give the number only.", "42"), ("code", "Write Python code that prints 4.", "print"), ("JSON", "Return JSON with key ok and value true.", '"ok"'), ("translation", "Translate yes to French. One word.", "oui"), ("steps", "Name three steps in making tea. Use a numbered list.", "3")]
print("tasks per mode:", len(cases))
for think in (False, True):
    passed = tokens = 0; start = time.perf_counter()
    for _, prompt, expected in cases:
        r = httpx.post("http://localhost:11434/api/chat", json={"model":"qwen3:1.7b","stream":False,"think":think,"messages":[{"role":"user","content":prompt}],"options":{"temperature":0,"num_predict":80}}, timeout=120)
        r.raise_for_status(); data = r.json(); text = data["message"]["content"].lower()
        passed += expected.lower() in text; tokens += data.get("eval_count", 0)
    print(f"think={str(think).lower()}: {passed}/5 checks, {tokens} output tokens, {time.perf_counter()-start:.1f}s")
