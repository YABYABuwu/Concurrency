import asyncio


async def do_work(name, delay):
    print(f"Task {name} started, waiting {delay} seconds...")
    await asyncio.sleep(delay)
    print(f"Task {name} finished after {delay} seconds.")


async def main():
    tasks = [do_work("A", 2), do_work("B", 1), do_work("C", 3)]
    await asyncio.gather(*tasks)
    print("All tasks completed.")


if __name__ == "__main__":
    asyncio.run(main())
