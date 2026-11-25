import time
import httpx
url = "http://localhost:11434/api/chat"
body = {"model": "qwen3:1.7b", "stream": False, "think": False,
        "messages": [{"role": "user", "content": "Reply with exactly: ready"}],
        "options": {"num_predict": 20}}
for attempt in range(3):
    try:
        response = httpx.post(url, json=body, timeout=20)
        if response.status_code == 429 or response.status_code >= 500:
            if attempt == 2:
                response.raise_for_status()
            time.sleep(0.2 * (2 ** attempt))
            continue
        response.raise_for_status()
        print("status:", response.status_code)
        print("attempts:", attempt + 1)
        print("reply received:", bool(response.json()["message"]["content"].strip()))
        break
    except httpx.TimeoutException:
        if attempt == 2:
            raise
        time.sleep(0.2 * (2 ** attempt))
