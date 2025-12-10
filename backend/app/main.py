import os
import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Query
from .db import database
from .api import router as api_router
from .mqtt_consumer import start_mqtt_loop
from .auth import get_current_user

app = FastAPI(title='Inventory IoT Backend')
app.include_router(api_router, prefix='/api')

@app.on_event('startup')
async def startup():
    await database.connect()
    # start mqtt loop
    start_mqtt_loop()

@app.on_event('shutdown')
async def shutdown():
    await database.disconnect()

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
    async def broadcast(self, message: dict):
        for conn in list(self.active_connections):
            try:
                await conn.send_json(message)
            except Exception:
                self.disconnect(conn)

manager = ConnectionManager()

@app.websocket('/ws')
async def websocket_endpoint(websocket: WebSocket, token: str = Query(None)):
    if not token:
        await websocket.close(code=1008)
        return
    try:
        user = await get_current_user(token)
    except Exception:
        await websocket.close(code=1008)
        return
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
