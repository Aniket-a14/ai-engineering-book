"""Compare four prompt styles. Use --mock for repeatable offline checking."""
import sys
import httpx

FUNCTION = "def overdue(days, due): return days > due"
PROMPTS = [
    ("bare", "Explain this function."),
    ("context", "Explain this invoice function in plain English: " + FUNCTION),
    ("limits", "Use only this code and mention its comparison: " + FUNCTION),
    ("acceptance", "Say it marks invoices late only when days exceed due. Code: " + FUNCTION),
]
mock = "It marks an invoice overdue when days are greater than due."
for name, task in PROMPTS:
    if "--mock" in sys.argv:
        answer = mock
    else:
        response = httpx.post("http://localhost:11434/api/chat", json={
            "model": "qwen3:1.7b",
            "messages": [{"role": "user", "content": task}],
            "stream": False,
            "think": False,
            "options": {"num_predict": 60, "temperature": 0},
        }, timeout=60)
        response.raise_for_status()
        answer = response.json()["message"]["content"]
    score = int("overdue" in answer.lower() and ("greater" in answer.lower() or "exceed" in answer.lower()))
    print(f"{name}: {'PASS' if score else 'CHECK'}")
