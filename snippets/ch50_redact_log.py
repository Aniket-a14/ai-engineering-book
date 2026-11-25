def safe_event(request_id, model, token):
    return {"request_id": request_id, "model": model, "token": "[REDACTED]" if token else None}
print(safe_event("r-8", "local-small", "sk-secret"))
