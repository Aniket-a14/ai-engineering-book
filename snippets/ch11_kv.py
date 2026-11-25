import httpx
layers, kv_heads, head_dim, bytes_each, context = 28, 4, 128, 2, 4096
cache = 2 * layers * kv_heads * head_dim * bytes_each * context
print(f"KV estimate at {context} tokens: {cache / 1e9:.2f} GB")
r = httpx.post("http://localhost:11434/api/chat", json={
    "model": "qwen3:1.7b", "stream": False, "think": False,
    "messages": [{"role": "user", "content": "Reply with exactly: timing check"}],
    "options": {"temperature": 0, "num_predict": 8}}, timeout=60)
r.raise_for_status(); d = r.json()
print(f"prompt tokens: {d['prompt_eval_count']}; output tokens: {d['eval_count']}")
print(f"prefill ms: {d['prompt_eval_duration'] / 1e6:.1f}; decode ms: {d['eval_duration'] / 1e6:.1f}")
print("Timings are from this Ollama run.")
