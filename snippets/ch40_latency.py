stages = {"stt": 0.42, "llm_first_token": 0.31, "tts_first_audio": 0.18}
spent = 0.0
for name, seconds in stages.items():
    spent += seconds
    print(f"{name}={seconds:.2f}s cumulative={spent:.2f}s")
print(f"first_audio={spent:.2f}s")
