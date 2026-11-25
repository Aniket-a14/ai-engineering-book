import httpx

def chat(model, prompt, schema=None, **options):
    body = {"model": model, "stream": False, "think": False,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"temperature": 0, **options}}
    if schema:
        body["format"] = schema
    r = httpx.post("http://localhost:11434/api/chat", json=body, timeout=120)
    r.raise_for_status()
    return r.json()

routes = {"draft": "qwen3:4b", "classify": "llama3.2:1b"}
task, prompt = "classify", "Return one word: billing"
print(f"task={task} fallback=qwen3:4b")
print(f"configured={routes[task]}")
for name in [routes[task], "qwen3:4b"]:
    try:
        answer = chat(name, prompt, num_predict=8)["message"]["content"].strip()
        print(f"route={task} model={name} answer={answer}")
        break
    except httpx.HTTPError as error:
        print(f"fallback after {type(error).__name__}")
