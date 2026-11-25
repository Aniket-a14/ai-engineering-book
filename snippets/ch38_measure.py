import subprocess
import httpx

base = "http://localhost:11434"
models = ["qwen3:1.7b", "qwen3:1.7b-q8_0"]
questions = [("2 + 2? Answer with the number.", "4"),
             ("Name the colour of a clear daytime sky in one word.", "blue"),
             ("What is 3 times 3? Answer with the number.", "9")]
with httpx.Client(timeout=180) as client:
    for model in models:
        show = client.post(base + "/api/show", json={"model": model}).raise_for_status().json()
        details = show.get("details", {})
        warmup = client.post(base + "/api/chat", json={"model": model, "keep_alive": "5m",
            "messages": [{"role": "user", "content": "Say ready."}], "stream": False,
            "think": False, "options": {"num_predict": 2}}).raise_for_status().json()
        valid, seconds, tokens, eval_ns = 0, 0.0, 0, 0
        for prompt, expected in questions:
            result = client.post(base + "/api/chat", json={"model": model, "keep_alive": "5m",
                "messages": [{"role": "user", "content": prompt}], "stream": False,
                "think": False, "options": {"num_predict": 16}}).raise_for_status().json()
            valid += expected in result["message"]["content"].lower()
            seconds += result.get("total_duration", 0) / 1e9
            tokens += result.get("eval_count", 0)
            eval_ns += result.get("eval_duration", 0)
        listing = subprocess.run(["ollama", "ps"], capture_output=True, text=True, check=True).stdout
        memory = next((" ".join(line.split()[2:4]) for line in listing.splitlines()[1:] if line.startswith(model)), "not resident")
        rate = tokens / (eval_ns / 1e9) if eval_ns else 0
        print(model, details.get("quantization_level", "unknown"), "memory:", memory)
        print("  warm-up: complete", "valid:", valid, "/3", "tokens/s:", round(rate, 1),
              "elapsed:", round(seconds, 2))
