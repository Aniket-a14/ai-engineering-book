def variants(question):
    return [question, question.replace("home", "remote work")]

def keep_scope(rows, team, version):
    return [r for r in rows if r["team"] == team and r["version"] == version]

q = "How many days can I work from home?"
print("queries:", variants(q))
rows = [{"id":"old", "team":"people", "version":1}, {"id":"new", "team":"people", "version":2}]
print("current IDs:", [r["id"] for r in keep_scope(rows, "people", 2)])
print("Inspect retrieved text before changing the model.")
