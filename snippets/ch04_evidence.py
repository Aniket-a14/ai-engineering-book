claims = [
    {"claim": "SQLite needs no server", "url": "https://sqlite.org/", "kind": "official docs"},
    {"claim": "Option A is fastest", "url": "", "kind": "benchmark"},
]
for item in claims:
    status = "CHECK" if not item["url"].startswith("https://") else "LINKED"
    print(f"{status}: {item['claim']} ({item['kind']})")
print(f"claims checked: {len(claims)}")
