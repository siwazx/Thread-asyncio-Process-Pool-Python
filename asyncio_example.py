import asyncio

async def fetch_data(task_name):
    print(f"Start {task_name}")
    await asyncio.sleep(2)
    print(f"End {task_name}")

async def main():
    tasks = [
        fetch_data("Task 1"),
        fetch_data("Task 2"),
        fetch_data("Task 3")
    ]

    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())