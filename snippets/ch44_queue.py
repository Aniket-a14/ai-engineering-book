import asyncio

async def main():
    queue = asyncio.Queue(maxsize=2)
    await queue.put("job-1")
    await queue.put("job-2")
    print(f"queued={queue.qsize()} capacity={queue.maxsize}")
    job = await queue.get()
    queue.task_done()
    print(f"claimed={job}")
    print(f"remaining={queue.qsize()}")

asyncio.run(main())
