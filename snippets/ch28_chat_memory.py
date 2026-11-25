import sqlite3
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from examples._kit.embeddings import HashingEmbedder, cosine

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE messages (session TEXT, role TEXT, text TEXT)")
db.execute("CREATE TABLE facts (fact TEXT)")
db.executemany("INSERT INTO messages VALUES (?, ?, ?)", [
    ("s1", "user", "I prefer concise answers."),
    ("s1", "assistant", "I will keep replies concise."),
])
db.execute("INSERT INTO facts VALUES (?)", ("The user prefers concise answers.",))
embed = HashingEmbedder()
query = embed.embed(["How should replies be written?"])[0]
fact = db.execute("SELECT fact FROM facts").fetchone()[0]
score = cosine(query, embed.embed([fact])[0])
print("raw history rows:", db.execute("SELECT COUNT(*) FROM messages").fetchone()[0])
print(f"recalled fact (similarity {score:.2f}): {fact}")
