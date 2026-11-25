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

note = "Customer needs CSV export. Delivery date is not decided."
extract = chat("qwen3:4b", f"Copy the facts from this note as two short bullet points. No explanation. Do not add facts.\n{note}",
               num_predict=50)["message"]["content"].strip()
facts = [line for line in extract.splitlines() if line.startswith("- ")]
print("stages=extract, validate, assemble")
print("input=customer request note")
if len(facts) == 2:
    print(f"validated_facts={facts}")
    print("unknown=delivery date")
else:
    print("extraction rejected; assembly skipped")
