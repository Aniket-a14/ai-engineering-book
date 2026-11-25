import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE chunks(id TEXT PRIMARY KEY, body TEXT, team TEXT, version INT)")
def put(key, body, team, version):
    con.execute("INSERT OR REPLACE INTO chunks VALUES (?, ?, ?, ?)", (key, body, team, version))
put("leave", "Manager approves annual leave", "people", 1)
put("remote", "Remote work is allowed two days", "people", 2)
rows = con.execute("SELECT id, body FROM chunks WHERE team=? AND version=?", ("people", 2)).fetchall()
print("filtered IDs:", [row[0] for row in rows])
put("remote", "Remote work is allowed three days", "people", 3)
print("updated version:", con.execute("SELECT version FROM chunks WHERE id='remote'").fetchone()[0])
con.execute("DELETE FROM chunks WHERE id='leave'")
print("remaining:", con.execute("SELECT COUNT(*) FROM chunks").fetchone()[0])
