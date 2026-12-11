# AsyncIO
# We have a module asyncIO. This is a library to write concurrent code using async/await syntax. So the syntax is like when we define the method it started this Async def Main.

import asyncio

# "async def" defines a coroutine function. Calling it does NOT run the code;
# it returns a coroutine object that must be awaited or scheduled.
async def main():
    print("Hello...")
    # "await" pauses this coroutine until the awaited task finishes.
    # While it waits, the event loop is free to run other tasks.
    # asyncio.sleep is the non-blocking version of time.sleep.
    await asyncio.sleep(1)
    print("...World")

# asyncio.run() creates the event loop, runs the coroutine until it
# finishes, then closes the loop. It is the entry point of an async program.
asyncio.run(main())

# Hello...
# ...World        <- appears after 1 second


import asyncio
import time

async def execute(delay, value):
    await asyncio.sleep(delay)    # wait without blocking the event loop
    print(value)

async def main():
    print(f"started at {time.strftime('%X')}")

    # Each await finishes completely before the next line runs,
    # so these two run sequentially: 1 second + 2 seconds = 3 seconds.
    await execute(1, "Hello")
    await execute(2, "World")

    print(f"finished at {time.strftime('%X')}")

asyncio.run(main())

# started at 10:00:00
# Hello
# World
# finished at 10:00:03     <- 3 seconds total