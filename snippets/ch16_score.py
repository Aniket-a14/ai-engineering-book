rows = [("a", "billing", "Billing"), ("b", "access", "other"), ("c", "other", "other")]
passed = 0
for key, expected, reply in rows:
    ok = reply.strip().casefold() == expected
    passed += ok
    print(f"{key}: {ok}")
print(f"accuracy={passed}/{len(rows)} ({passed / len(rows):.0%})")
