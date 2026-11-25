import httpx
url = "http://localhost:11434/api/chat"
body = {"model": "llama3.2:1b", "stream": False, "think": False,
        "messages": [{"role": "user", "content": "Reply with exactly the word OK."}],
        "options": {"temperature": 0, "num_predict": 20}}
r = httpx.post(url, json=body, timeout=90)
r.raise_for_status()
data = r.json()
print("reply:", data["message"]["content"].strip())
print(f"model: {data['model']}")
print(f"tokens: {data['prompt_eval_count']} in, {data['eval_count']} out")
print("provider: local Ollama")
