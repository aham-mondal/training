# AsyncIO
# We have a module asyncIO. This is a library to write concurrent code using async/await syntax. So the syntax is like when we define the method it started this Async def Main.

import asyncio

async def main():
    print("Hello...")
    await asyncio.sleep(1)
    print("...World")

asyncio.run(main())


import asyncio
import time

async def execute(delay, value):
    await asyncio.sleep(delay)
    print(value)

async def main():
    print(f"started at {time.strftime('%X')}")

    await execute(1, "Hello")
    await execute(2, "World")

    print(f"finished at {time.strftime('%X')}")

asyncio.run(main())