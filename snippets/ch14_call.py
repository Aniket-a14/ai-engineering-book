import json
import httpx
url = "http://localhost:11434/api/chat"
while True:
    try:
        question = input("you> ").strip()
    except EOFError:
        break
    if question == "/quit":
        break
    body = {"model": "qwen3:1.7b", "stream": True, "think": False,
            "messages": [{"role": "user", "content": question}],
            "options": {"temperature": 0, "num_predict": 100}}
    prompt_tokens = output_tokens = 0
    model = "qwen3:1.7b"
    print("assistant> ", end="", flush=True)
    with httpx.stream("POST", url, json=body, timeout=httpx.Timeout(60, connect=3)) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            if line:
                item = json.loads(line)
                model = item.get("model", model)
                print(item.get("message", {}).get("content", ""), end="", flush=True)
                prompt_tokens = item.get("prompt_eval_count", prompt_tokens)
                output_tokens = item.get("eval_count", output_tokens)
    print(f"\nmodel: {model}")
    print(f"usage: {prompt_tokens} in, {output_tokens} out; cost: not priced (local)")
