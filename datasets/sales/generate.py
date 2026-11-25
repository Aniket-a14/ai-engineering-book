#!/usr/bin/env python3
"""Generate the synthetic sales dataset (stdlib only, fixed seed).

Writes orders.csv (~2,000 rows) and customers.csv (300 rows) next to this file,
with a few deliberate data-quality problems documented in README.md.
Everything is fictional.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 20251125
HERE = Path(__file__).resolve().parent
rng = random.Random(SEED)

REGIONS = ["North West", "North East", "Midlands", "South East", "South West",
           "London", "Scotland", "Wales"]
REGION_WEIGHTS = [14, 8, 16, 18, 10, 20, 8, 6]
SEGMENTS = ["Small Business", "Enterprise", "Public Sector", "Online Retailer"]
SEGMENT_WEIGHTS = [40, 20, 15, 25]
RETURN_RATE = {"Small Business": 0.04, "Enterprise": 0.03, "Public Sector": 0.02,
               "Online Retailer": 0.12}
PRODUCTS = {  # product: base unit price (GBP)
    "Corrugated Box S": 0.85, "Corrugated Box M": 1.20, "Corrugated Box L": 1.75,
    "Packing Tape": 2.40, "Bubble Wrap Roll": 14.50, "Void Fill Paper": 9.90,
    "Label Roll": 6.25, "Pallet Wrap": 11.80,
}
PRODUCT_WEIGHTS = [22, 18, 12, 14, 8, 8, 10, 8]
# Month weights for 2025 (peak in Oct to Dec)
MONTH_WEIGHTS = [7, 6, 7, 7, 8, 7, 8, 8, 9, 10, 12, 11]
START = date(2025, 1, 1)

# Messy spellings used for the deliberate region problem.
REGION_VARIANTS = {
    "North West": ["north west", "NORTH WEST", "Northwest", "N. West"],
    "North East": ["north east", "N. East"],
    "South East": ["south east", "S. East"],
    "South West": ["S. West", "south west"],
    "London": ["london", "LONDON"],
    "Midlands": ["midlands", "Midlands "],
}


def pick_date():
    month = rng.choices(range(1, 13), weights=MONTH_WEIGHTS)[0]
    first = date(2025, month, 1)
    nxt = date(2025 + month // 12, month % 12 + 1, 1)
    days = (nxt - first).days
    return first + timedelta(days=rng.randrange(days))


def make_orders(n=2000):
    rows = []
    for i in range(1, n + 1):
        d = pick_date()
        product = rng.choices(list(PRODUCTS), weights=PRODUCT_WEIGHTS)[0]
        price = PRODUCTS[product]
        if d >= date(2025, 7, 1):  # price rise in the second half of the year
            price = round(price * 1.05, 2)
        segment = rng.choices(SEGMENTS, weights=SEGMENT_WEIGHTS)[0]
        if segment == "Enterprise":
            qty = rng.choice([50, 100, 200, 250, 500, 1000])
        elif segment == "Online Retailer":
            qty = rng.choice([20, 50, 100, 150, 300])
        elif segment == "Public Sector":
            qty = rng.choice([10, 25, 50, 100])
        else:
            qty = rng.choice([1, 2, 5, 10, 20, 25, 50])
        if product in ("Bubble Wrap Roll", "Void Fill Paper", "Label Roll", "Pallet Wrap"):
            qty = max(1, qty // 10)
        discount = rng.choices([0.0, 0.05, 0.10, 0.15, 0.20],
                               weights=[45, 20, 18, 12, 5])[0]
        if segment == "Enterprise" and rng.random() < 0.5:
            discount = max(discount, 0.10)
        returned = "yes" if rng.random() < RETURN_RATE[segment] else "no"
        rows.append({
            "order_id": f"ORD-{10000 + i}",
            "order_date": d.isoformat(),
            "region": rng.choices(REGIONS, weights=REGION_WEIGHTS)[0],
            "product": product,
            "quantity": qty,
            "unit_price": f"{price:.2f}",
            "discount": f"{discount:.2f}",
            "customer_segment": segment,
            "returned": returned,
        })
    return rows


def inject_problems(rows):
    n = len(rows)
    # 1. Missing values: discount (28 rows) and customer_segment (19 rows).
    for idx in rng.sample(range(n), 28):
        rows[idx]["discount"] = ""
    for idx in rng.sample(range(n), 19):
        rows[idx]["customer_segment"] = ""
    # 2. Inconsistent region spelling (about 40 rows).
    candidates = [r for r in rows if r["region"] in REGION_VARIANTS]
    for r in rng.sample(candidates, 40):
        r["region"] = rng.choice(REGION_VARIANTS[r["region"]])
    # 3. One negative quantity (data-entry error).
    rows[rng.randrange(n)]["quantity"] = -3
    # 4. One date in DD/MM/YYYY format (day > 12 so it is unambiguous).
    while True:
        r = rows[rng.randrange(n)]
        y, m, d = r["order_date"].split("-")
        if int(d) > 12 and r["quantity"] != -3:
            r["order_date"] = f"{d}/{m}/{y}"
            break
    # 5. One duplicated order_id (an exact duplicate row inserted at a random place).
    src = rows[rng.randrange(n)]
    rows.insert(rng.randrange(n), dict(src))
    return rows


FIRST = ["Alder", "Birchfield", "Copper", "Dunmore", "Elm", "Fenwick", "Garnet",
         "Hollin", "Ironbridge", "Juniper", "Kestrel", "Linden", "Marlow", "Nettle",
         "Oakhurst", "Pennine", "Quarry", "Rowan", "Saltmarsh", "Thistle"]
SECOND = ["Supplies", "Trading", "Works", "Stores", "Goods", "Foods", "Crafts",
          "Print", "Distribution", "Services"]


def make_customers(n=300):
    rows = []
    for i in range(1, n + 1):
        segment = rng.choices(SEGMENTS, weights=SEGMENT_WEIGHTS)[0]
        base = {"Small Business": 5000, "Enterprise": 60000,
                "Public Sector": 30000, "Online Retailer": 15000}[segment]
        signup = date(2019, 1, 1) + timedelta(days=rng.randrange(365 * 6))
        rows.append({
            "customer_id": f"CUS-{1000 + i}",
            "company_name": f"{rng.choice(FIRST)} {rng.choice(SECOND)} {i:03d}",
            "segment": segment,
            "region": rng.choices(REGIONS, weights=REGION_WEIGHTS)[0],
            "signup_date": signup.isoformat(),
            "credit_limit": int(base * rng.uniform(0.5, 2.0) // 100 * 100),
        })
    # deliberate problems: a few missing regions and credit limits
    for idx in rng.sample(range(n), 6):
        rows[idx]["region"] = ""
    for idx in rng.sample(range(n), 4):
        rows[idx]["credit_limit"] = ""
    return rows


def write(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    orders = inject_problems(make_orders())
    write(HERE / "orders.csv", orders,
          ["order_id", "order_date", "region", "product", "quantity", "unit_price",
           "discount", "customer_segment", "returned"])
    customers = make_customers()
    write(HERE / "customers.csv", customers,
          ["customer_id", "company_name", "segment", "region", "signup_date", "credit_limit"])
    print(f"orders.csv: {len(orders)} rows; customers.csv: {len(customers)} rows")


if __name__ == "__main__":
    main()
