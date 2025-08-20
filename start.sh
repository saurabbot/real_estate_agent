#!/bin/bash

echo "🎤 Starting Real Estate Voice Agent..."
echo "======================================"

if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Creating one..."
    python3 -m venv venv
    echo "✅ Virtual environment created."
fi

echo "🔧 Activating virtual environment..."
source venv/bin/activate

if [ ! -f "venv/lib/python*/site-packages/fastapi" ]; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
    echo "✅ Dependencies installed."
fi

echo "🚀 Starting FastAPI server..."
echo "🌐 Server will be available at: http://localhost:8000"
echo "📱 Open your browser and navigate to the URL above"
echo "🔌 Make sure to click 'Connect' in the UI to establish WebSocket connection"
echo "🎤 Click the microphone button to start recording"
echo ""
echo "Press Ctrl+C to stop the server"
echo "======================================"

python run.py
