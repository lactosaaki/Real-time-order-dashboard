import asyncpg
import asyncio

async def listen_to_db(manager):

    conn = await asyncpg.connect(
    user="sakshimunde",
    database="realtime_orders",
    host="localhost"
)
    

    async def callback(connection, pid, channel, payload):
        print("Received:", payload)
        await manager.broadcast(payload)

    await conn.add_listener('order_changes', callback)

    while True:
        await asyncio.sleep(1)