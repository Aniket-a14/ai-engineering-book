import json

def validate(record):
    for key, kind in {"merchant": str, "total_pence": int}.items():
        if not isinstance(record.get(key), kind):
            raise ValueError(key)
    if record["total_pence"] < 0:
        raise ValueError("total_pence")
    return record

print(json.dumps(validate({"merchant": "Corner Shop", "total_pence": 425}), sort_keys=True))
