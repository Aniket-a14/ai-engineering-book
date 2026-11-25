import httpx
url = "http://localhost:11434/v1/chat/completions"
body = {"model": "llama3.2:1b", "stream": False,
        "messages": [{"role": "user", "content": "Reply with exactly the word OK."}],
        "temperature": 0, "max_tokens": 20}
r = httpx.post(url, json=body, timeout=90)
r.raise_for_status()
data = r.json()
print("reply:", data["choices"][0]["message"]["content"].strip())
print("model:", data.get("model", "llama3.2:1b"))
print("provider: local Ollama OpenAI-compatible endpoint")
