#!/usr/bin/env python3
"""Compute gold answers with pandas and write questions.jsonl.

Needs pandas (not part of the stdlib). Run with the examples venv:
    python make_questions.py
The independent plain-Python check is verify_gold.py.
"""
import json
import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
CANON = {"northwest": "North West", "nwest": "North West", "northeast": "North East",
         "neast": "North East", "southeast": "South East", "seast": "South East",
         "southwest": "South West", "swest": "South West", "london": "London",
         "midlands": "Midlands", "scotland": "Scotland", "wales": "Wales"}


def clean_orders():
    df = pd.read_csv(HERE / "orders.csv", keep_default_na=False, dtype=str)
    df = df.drop_duplicates(subset="order_id", keep="first")
    df["quantity"] = df["quantity"].astype(int)
    df = df[df["quantity"] > 0].copy()
    df["unit_price"] = df["unit_price"].astype(float)
    df["discount"] = df["discount"].replace("", "0").astype(float)
    df["customer_segment"] = df["customer_segment"].replace("", "Unknown")
    df["region"] = df["region"].map(lambda s: CANON[re.sub(r"[^a-z]", "", s.lower())])
    iso = df["order_date"].str.match(r"^\d{4}-\d{2}-\d{2}$")
    d = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    d[iso] = pd.to_datetime(df.loc[iso, "order_date"], format="%Y-%m-%d")
    d[~iso] = pd.to_datetime(df.loc[~iso, "order_date"], format="%d/%m/%Y")
    df["order_date"] = d
    df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
    df["is_returned"] = df["returned"].eq("yes")
    return df


def main():
    raw = pd.read_csv(HERE / "orders.csv", keep_default_na=False, dtype=str)
    cust = pd.read_csv(HERE / "customers.csv", keep_default_na=False, dtype=str)
    df = clean_orders()
    Q = []

    def add(question, cleaning, answer, kind, tol=0):
        Q.append({"id": f"s{len(Q) + 1:02d}", "question": question, "cleaning": cleaning,
                  "answer_type": kind, "tolerance": tol, "gold_answer": answer})

    add("How many data rows (excluding the header) does orders.csv contain as delivered?",
        "raw", int(len(raw)), "integer")
    add("How many order_id values appear more than once in the raw orders.csv?",
        "raw", int((raw["order_id"].value_counts() > 1).sum()), "integer")
    add("How many orders remain after cleaning?", "clean", int(len(df)), "integer")
    add("How many distinct region labels appear in the raw orders.csv, counting case and spelling variants as different?",
        "raw", int(raw["region"].nunique()), "integer")
    add("How many raw order rows have an empty customer_segment?",
        "raw", int((raw["customer_segment"] == "").sum()), "integer")
    add("What is the total revenue (quantity x unit_price x (1 - discount)) over all cleaned orders, in pounds to 2 decimal places?",
        "clean", round(float(df["revenue"].sum()), 2), "number", 0.01)
    by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    add("Which region has the highest total revenue after cleaning, and what is that revenue to 2 decimal places?",
        "clean", {"region": by_region.index[0], "revenue": round(float(by_region.iloc[0]), 2)},
        "object", 0.01)
    units = df.groupby("product")["quantity"].sum().sort_values(ascending=False)
    add("Which product sold the most units after cleaning, and how many units?",
        "clean", {"product": units.index[0], "units": int(units.iloc[0])}, "object")
    rec = df.loc[df["discount"] > 0, "discount"]
    add("What is the mean discount (as a fraction, 4 decimal places) among cleaned orders that have a recorded discount greater than zero?",
        "clean", round(float(rec.mean()), 4), "number", 0.0001)
    add("What percentage of cleaned orders were returned, to 2 decimal places?",
        "clean", round(float(df["is_returned"].mean() * 100), 2), "number", 0.01)
    rr = (df.groupby("customer_segment")["is_returned"].mean() * 100).sort_values(ascending=False)
    add("Which customer_segment (excluding 'Unknown') has the highest return rate after cleaning, and what is the rate in percent to 2 decimal places?",
        "clean", {"segment": rr.drop("Unknown", errors="ignore").index[0],
                  "return_rate_percent": round(float(rr.drop("Unknown", errors="ignore").iloc[0]), 2)},
        "object", 0.01)
    monthly = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum()
    add("Which calendar month of 2025 has the highest revenue after cleaning (give YYYY-MM)?",
        "clean", str(monthly.idxmax()), "string")
    q4 = df[df["order_date"] >= "2025-10-01"]["revenue"].sum()
    add("What is the cleaned revenue for Q4 2025 (1 October to 31 December), to 2 decimal places?",
        "clean", round(float(q4), 2), "number", 0.01)
    ent = df[df["customer_segment"] == "Enterprise"]
    add("What is the average revenue per order for Enterprise orders after cleaning, to 2 decimal places?",
        "clean", round(float(ent["revenue"].mean()), 2), "number", 0.01)
    pub = cust[(cust["segment"] == "Public Sector") & (cust["credit_limit"] != "")]
    add("In customers.csv, what is the mean credit_limit of Public Sector customers that have a credit limit recorded, to 2 decimal places?",
        "raw", round(float(pub["credit_limit"].astype(float).mean()), 2), "number", 0.01)

    with open(HERE / "questions.jsonl", "w", encoding="utf-8") as f:
        for q in Q:
            f.write(json.dumps(q, ensure_ascii=False) + "\n")
    print(f"wrote {len(Q)} questions")


if __name__ == "__main__":
    main()
