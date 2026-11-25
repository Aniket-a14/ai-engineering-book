stages_ms = {"vad": 35, "stt": 210, "llm": 340, "tts": 120}
total = sum(stages_ms.values())
for stage, ms in stages_ms.items():
    print(f"{stage}={ms}ms")
print(f"simulated_total={total}ms")
