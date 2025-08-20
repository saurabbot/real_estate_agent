#!/usr/bin/env python3

import uvicorn
import sys
import os

def main():
    host = "0.0.0.0"
    port = 8000
    reload = True
    
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port number: {sys.argv[1]}")
            print("Usage: python run.py [port]")
            sys.exit(1)
    
    print("🎤 Starting Real Estate Voice Agent...")
    print(f"🌐 Server will be available at: http://localhost:{port}")
    print("📱 Open your browser and navigate to the URL above")
    print("🔌 Make sure to click 'Connect' in the UI to establish WebSocket connection")
    print("🎤 Click the microphone button to start recording")
    print("\nPress Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        uvicorn.run(
            "main:app",
            host=host,
            port=port,
            reload=reload,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
