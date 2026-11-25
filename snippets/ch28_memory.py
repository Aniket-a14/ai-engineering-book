import sqlite3
from pathlib import Path

path = Path("chat-memory-demo.sqlite")
with sqlite3.connect(path) as db:
    db.execute("CREATE TABLE IF NOT EXISTS messages(session TEXT, role TEXT, body TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS facts(fact TEXT, source TEXT)")
    db.execute("INSERT INTO messages VALUES ('s1','user','I prefer concise replies')")
    db.execute("INSERT INTO facts VALUES ('Prefers concise replies','s1 user message')")
with sqlite3.connect(path) as db:
    fact, source = db.execute("SELECT fact, source FROM facts").fetchone()
    print("new session recalled:", fact)
    print("source:", source)
path.unlink()
