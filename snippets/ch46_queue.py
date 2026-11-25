import asyncio

async def main():
    queue = asyncio.Queue(maxsize=2)
    await queue.put("job-1")
    await queue.put("job-2")
    print(f"queued={queue.qsize()} capacity={queue.maxsize}")
    print(f"worker received={await queue.get()}")
    print(f"remaining={queue.qsize()}")

asyncio.run(main())
