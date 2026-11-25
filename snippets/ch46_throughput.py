import asyncio
import time

async def run(workers):
    start = time.perf_counter()
    gate = asyncio.Semaphore(workers)
    async def task():
        async with gate:
            await asyncio.sleep(0.02)
    await asyncio.gather(*(task() for _ in range(8)))
    return time.perf_counter() - start

async def main():
    for workers in (1, 2, 4):
        elapsed = await run(workers)
        print(f"workers={workers} simulated_tasks_per_second={8 / elapsed:.1f}")

asyncio.run(main())
