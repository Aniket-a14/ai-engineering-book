import httpx

url = "http://localhost:11434/api/chat"
model = "qwen3:1.7b"
question = "What is the refund window? Answer with one number of days."
docs = [("policy-2026", "The refund window is 30 days."),
        ("shipping-2026", "Standard shipping takes five days.")]
terms = {"refund", "window"}
source, context = max(docs, key=lambda item: len(terms & set(item[1].lower().replace(".", "").split())))
with httpx.Client(timeout=120) as client:
    for label, prompt in [("prompt-only", question),
                          ("with-retrieval", f"Source {source}: {context}\n{question}")]:
        result = client.post(url, json={"model": model, "stream": False, "think": False,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"temperature": 0, "num_predict": 20}}).raise_for_status().json()
        answer = result["message"]["content"].lower()
        print(label, "mentions 30:", "30" in answer)
        if label == "with-retrieval": print("source:", source)
