#!/usr/bin/env python3

import asyncio
import websockets
import json
import time
import base64
import numpy as np

async def test_websocket_connection():
    uri = "ws://localhost:8000/ws"
    
    try:
        print("🔌 Connecting to WebSocket server...")
        async with websockets.connect(uri) as websocket:
            print("✅ Connected successfully!")
            
            test_message = {
                "type": "message",
                "text": "Hello from test script!"
            }
            
            print("📤 Sending test message...")
            await websocket.send(json.dumps(test_message))
            
            response = await websocket.recv()
            print(f"📥 Received response: {response}")
            
            print("🎤 Testing audio start...")
            await websocket.send(json.dumps({
                "type": "audio_start",
                "timestamp": int(time.time() * 1000)
            }))
            
            response = await websocket.recv()
            print(f"📥 Audio start response: {response}")
            
            print("🎵 Testing audio data transmission...")
            dummy_audio = np.random.bytes(1024)
            dummy_audio_b64 = base64.b64encode(dummy_audio).decode('utf-8')
            
            await websocket.send(json.dumps({
                "type": "audio_data",
                "data": dummy_audio_b64,
                "timestamp": int(time.time() * 1000)
            }))
            
            response = await websocket.recv()
            print(f"📥 Audio data response: {response}")
            
            print("⏹️ Testing audio stop...")
            await websocket.send(json.dumps({
                "type": "audio_stop",
                "timestamp": int(time.time() * 1000)
            }))
            
            response = await websocket.recv()
            print(f"📥 Audio stop response: {response}")
            
            print("✅ All tests completed successfully!")
            
    except websockets.exceptions.ConnectionRefused:
        print("❌ Connection refused. Make sure the server is running on port 8000.")
    except Exception as e:
        print(f"❌ Error during testing: {e}")

def test_audio_processing():
    print("\n🎵 Testing audio processing...")
    
    test_data = b"Hello, this is test audio data!"
    encoded = base64.b64encode(test_data).decode('utf-8')
    decoded = base64.b64decode(encoded)
    
    if decoded == test_data:
        print("✅ Base64 encoding/decoding works correctly")
    else:
        print("❌ Base64 encoding/decoding failed")
    
    try:
        audio_samples = np.random.randn(16000)
        print(f"✅ Generated {len(audio_samples)} audio samples")
        print(f"   Sample rate: 16kHz")
        print(f"   Duration: {len(audio_samples) / 16000:.2f} seconds")
    except Exception as e:
        print(f"❌ Audio generation failed: {e}")

def main():
    print("🧪 Real Estate Voice Agent - Test Suite")
    print("=" * 50)
    
    test_audio_processing()
    
    print("\n" + "=" * 50)
    print("Testing WebSocket connection...")
    print("Make sure the server is running with: python run.py")
    
    try:
        asyncio.run(test_websocket_connection())
    except KeyboardInterrupt:
        print("\n🛑 Testing interrupted by user")
    except Exception as e:
        print(f"❌ Testing failed: {e}")

if __name__ == "__main__":
    main()
