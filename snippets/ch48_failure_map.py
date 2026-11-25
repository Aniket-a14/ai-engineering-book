def next_check(symptom):
    checks = {
        "wrong answer": "save prompt and retrieved passages; compare each with the claim",
        "slow request": "time retrieval, model, and response transfer separately",
        "missing citation": "inspect source IDs before formatting the answer",
        "tool action": "inspect the validated arguments and authorisation decision",
    }
    return checks.get(symptom, "record one failing input and trace each stage")

for symptom in ("wrong answer", "slow request", "unknown"):
    print(f"{symptom}: {next_check(symptom)}")
