from fastapi import FastAPI, WebSocket
from websocket_manager import ConnectionManager
import asyncio
from db_listener import listen_to_db

app = FastAPI()

manager = ConnectionManager()

# HOME ROUTE
@app.get("/")
def home():
    return {"message": "Server Running"}

# WEBSOCKET ROUTE
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            await websocket.receive_text()
    except:
        manager.disconnect(websocket)

# STARTUP EVENT
@app.on_event("startup")
async def startup_event():
    asyncio.create_task(listen_to_db(manager))