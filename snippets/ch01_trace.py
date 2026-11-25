import re, sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("create table orders (id integer, days integer, owner text)")
conn.execute("insert into orders values (1182, 42, 'Mina')")
request = "Can I get a refund for order 1182?"
print("interface: received question")
match = re.search(r"order (\d+)", request)
print("app: parsed order id" if match else "app: missing order id")
row = conn.execute("select days, owner from orders where id=?", (int(match[1]),)).fetchone()
print("data: order found" if row else "data: order missing")
allowed = bool(row and row[0] <= 30)
print(f"policy: {'eligible' if allowed else 'outside 30 days'}")
reply = f"Order {match[1]} is {'eligible' if allowed else 'not eligible'} for a refund."
print("model: mock wording")
print(f"validator: {'PASS' if ('not eligible' in reply) == (not allowed) else 'FAIL'}")
print("log: request traced; policy decision came from code")
