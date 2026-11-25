roles = {"search": "embedding", "rerank": "reranker",
         "image": "multimodal", "transcribe": "speech recognition",
         "code": "coding capable"}
for task, role in roles.items():
    print(f"{task}: {role}")
