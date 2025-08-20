from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import json
import asyncio
import logging
from typing import List
import openai
import base64
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    raise ValueError("OPENAI_API_KEY environment variable is required")

app = FastAPI(title="Real Estate Voice Agent", version="1.0.0")

app.mount("/static", StaticFiles(directory="static"), name="static")

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.audio_chunks = {}

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        self.audio_chunks[websocket] = []
        logger.info(f"Client connected. Total connections: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        if websocket in self.audio_chunks:
            del self.audio_chunks[websocket]
        logger.info(f"Client disconnected. Total connections: {len(self.active_connections)}")

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Error broadcasting message: {e}")
                if connection in self.active_connections:
                    self.active_connections.remove(connection)

manager = ConnectionManager()

async def transcribe_audio(audio_chunks: List[bytes]) -> str:
    try:
        if not audio_chunks:
            return "No audio data received"
        
        combined_audio = b''.join(audio_chunks)
        logger.info(f"Combined audio size: {len(combined_audio)} bytes")
        
        with open("temp_audio.webm", "wb") as f:
            f.write(combined_audio)
        
        with open("temp_audio.webm", "rb") as f:
            transcript = openai.Audio.transcribe(
                "whisper-1",
                f,
                response_format="text"
            )
        
        os.remove("temp_audio.webm")
        return transcript.strip()
        
    except Exception as e:
        logger.error(f"Transcription error: {e}")
        return f"Error transcribing: {str(e)}"

@app.get("/", response_class=HTMLResponse)
async def get():
    with open("static/index.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            if message_data["type"] == "audio_start":
                logger.info("Audio stream started")
                await manager.send_personal_message(
                    json.dumps({"type": "status", "message": "Audio stream started"}), 
                    websocket
                )
                
            elif message_data["type"] == "audio_data":
                audio_data = message_data["data"]
                logger.info(f"Received audio chunk of size: {len(audio_data)}")
                
                manager.audio_chunks[websocket].append(base64.b64decode(audio_data))
                
            elif message_data["type"] == "audio_stop":
                logger.info("Audio stream stopped")
                transcript = await transcribe_audio(manager.audio_chunks[websocket])
                logger.info(f"Transcribed text: {transcript}")
                
                await manager.send_personal_message(
                    json.dumps({
                        "type": "transcript", 
                        "text": transcript,
                        "timestamp": message_data.get("timestamp", "")
                    }), 
                    websocket
                )
                
            elif message_data["type"] == "message":
                logger.info(f"Received message: {message_data['text']}")
                await manager.send_personal_message(
                    json.dumps({
                        "type": "message", 
                        "text": f"Echo: {message_data['text']}"
                    }), 
                    websocket
                )
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "connections": len(manager.active_connections)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
