from datetime import date

def refund_decision(delivered, today, limit=30):
    days = (today - delivered).days
    return days, days <= limit

days, eligible = refund_decision(date(2026, 10, 14), date(2026, 11, 25))
print(f"days since delivery: {days}")
print(f"eligible: {eligible}")
print("decision source: Python code")
