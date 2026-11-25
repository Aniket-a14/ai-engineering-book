cases = [("password reset", "access"), ("charged twice", "billing"), ("hello", "other")]
replies = ["access", "billing", "billing"]
passed = [actual == expected for (_, expected), actual in zip(cases, replies)]
print(f"cases={len(cases)} passed={sum(passed)}/{len(cases)}")
print("failed_ids=" + ",".join(str(i + 1) for i, ok in enumerate(passed) if not ok))
