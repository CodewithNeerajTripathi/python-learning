import asyncio

async def make_tea():
    print("Tea: milk on stove")
    await asyncio.sleep(3)
    print("Tea: ready")

async def make_toast():
    print("Toast: bread in toaster")
    await asyncio.sleep(5)
    print("Toast: ready")

async def main():
    await asyncio.gather(make_tea(), make_toast())

asyncio.run(main())