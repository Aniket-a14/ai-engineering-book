import asyncio

async def check(name, item):
    await asyncio.sleep(0)
    return {"worker": name, "item": item, "ok": True}

async def main():
    jobs = [check(f"w{i}", task) for i, task in enumerate(["dates", "totals", "citations"])]
    results = await asyncio.gather(*jobs, return_exceptions=True)
    good = [r["item"] for r in results if isinstance(r, dict) and r["ok"]]
    print("completed:", len(good), "of", len(jobs))
    print("checks:", ",".join(good))
    print("events:", len(results))

asyncio.run(main())
