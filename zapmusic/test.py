import asyncio
import aiohttp
async def fetch_url(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.text()
async def process_urls():
    urls = ["https://example.com", "https://example.org", "https://example.net"]
    
    data = await asyncio.gather(*(fetch_url(url) for url in urls))
    
    for i, content in enumerate(data):
        print(f"Processed URL {i+1} with data length: {len(content)}")
asyncio.run(process_urls())





from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
app = FastAPI()
@app.websocket("/chat")
async def chat(websocket: WebSocket):
    await websocket.accept()
    while True:
        message = await websocket.receive_text()
        reply = process_message(message)
        await websocket.send_text(f"AI reply: {reply}")
def process_message(msg):
    return f"AI reply to: {msg}"





from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Message(BaseModel):
    message: str
@app.post("/api/get-reply")
async def get_reply(data: Message):
    reply = process_message(data.message)
    return {"reply": reply}
def process_message(msg):
    return f"AI reply to: {msg}"
