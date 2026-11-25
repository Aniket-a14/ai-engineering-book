import asyncio

async def main():
    work = asyncio.create_task(asyncio.sleep(10, result="late reply"))
    await asyncio.sleep(0)  # let the simulated generation start
    work.cancel()            # user barges in; stop stale generation
    try:
        await work
    except asyncio.CancelledError:
        print("generation cancelled; listening for the next turn")
        print("old turn audio discarded")
        print("state=listening")

asyncio.run(main())
