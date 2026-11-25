import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE memory(id INTEGER PRIMARY KEY, subject TEXT, key TEXT, value TEXT, source TEXT, active INT, private INT, age_days INT)")
con.execute("CREATE TABLE edge(src TEXT, relation TEXT, dst TEXT)")
def remember(subject, key, value, source, private=0, age=0):
    con.execute("UPDATE memory SET active=0 WHERE subject=? AND key=? AND active=1", (subject,key))
    con.execute("INSERT INTO memory(subject,key,value,source,active,private,age_days) VALUES(?,?,?,?,1,?,?)", (subject,key,value,source,private,age))
remember("user","work_mode","remote","message 12")
remember("user","work_mode","hybrid","message 25")
con.execute("INSERT INTO edge VALUES ('user','works_on','project A')")
rows=con.execute("SELECT value,source FROM memory WHERE active=1 AND private=0").fetchall()
print("current:", rows)
print("relation:", con.execute("SELECT relation,dst FROM edge").fetchone())
