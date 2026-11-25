import sqlite3
import time

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE memory (
 id INTEGER PRIMARY KEY, subject TEXT, predicate TEXT, value TEXT,
 source TEXT, created REAL, active INTEGER DEFAULT 1, private INTEGER DEFAULT 0)""")
def remember(subject, predicate, value, source, private=0):
    db.execute("UPDATE memory SET active=0 WHERE subject=? AND predicate=? AND active=1", (subject, predicate))
    db.execute("INSERT INTO memory(subject,predicate,value,source,created,private) VALUES (?,?,?,?,?,?)",
               (subject, predicate, value, source, time.time(), private))
remember("user", "work_mode", "remote", "message:42")
remember("user", "work_mode", "hybrid", "message:89")
rows = db.execute("SELECT value,source FROM memory WHERE active=1 AND private=0").fetchall()
print("active non-private memories:", rows)
