# Real Estate Voice Agent

A FastAPI-based voice agent application with real-time audio streaming capabilities and a modern web interface.

## Features

- 🎤 **Real-time Audio Recording**: Capture audio from microphone with high-quality settings
- 🔌 **WebSocket Communication**: Real-time bidirectional communication between client and server
- 📊 **Audio Visualization**: Live audio frequency visualization with animated bars
- 🎨 **Modern UI**: Beautiful, responsive interface with smooth animations
- 📝 **Real-time Logging**: Live status updates and connection monitoring
- 🔄 **Audio Echo**: Server echoes back received audio data for testing
- 📱 **Mobile Responsive**: Works on both desktop and mobile devices

## Prerequisites

- Python 3.8 or higher
- Modern web browser with microphone access support
- Microphone hardware

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the FastAPI server**:
   ```bash
   python main.py
   ```
   
   Or alternatively:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

2. **Open your web browser** and navigate to:
   ```
   http://localhost:8000
   ```

3. **Allow microphone access** when prompted by your browser

## Usage

### Basic Workflow

1. **Connect**: Click the "Connect" button to establish WebSocket connection
2. **Record**: Click the microphone button to start/stop audio recording
3. **Monitor**: Watch the real-time audio visualization and status updates
4. **Disconnect**: Click "Disconnect" when finished

### Features Explained

- **Microphone Button**: Large circular button that pulses when recording
- **Audio Visualizer**: Real-time frequency bars showing audio input levels
- **Status Display**: Shows current connection and recording status
- **Log Container**: Displays all system events and server communications
- **Control Buttons**: Manage connections and clear logs

### Audio Settings

The application is configured with optimal audio settings:
- Sample Rate: 16kHz
- Channels: Mono (1 channel)
- Echo Cancellation: Enabled
- Noise Suppression: Enabled
- Audio Format: WebM with Opus codec

## API Endpoints

- `GET /` - Main application interface
- `GET /health` - Health check endpoint
- `WS /ws` - WebSocket endpoint for real-time communication

## WebSocket Message Types

### Client to Server
- `audio_start` - Begin audio streaming
- `audio_data` - Send audio chunk data
- `audio_stop` - Stop audio streaming
- `message` - Send text message

### Server to Client
- `status` - Status update message
- `audio_echo` - Echo of received audio data
- `message` - Text message response

## Development

### Project Structure
```
real_estate_voice_agent/
├── main.py              # FastAPI server
├── requirements.txt     # Python dependencies
├── static/             # Static files
│   └── index.html      # Main UI
└── README.md           # This file
```

### Customization

- **Audio Processing**: Modify the `handleServerMessage` function in `main.py` to process audio data
- **UI Styling**: Edit the CSS in `static/index.html` to customize appearance
- **Audio Settings**: Adjust audio parameters in the `getUserMedia` call

### Adding Voice AI

To integrate with voice AI services:

1. **Speech-to-Text**: Process audio data in the `audio_data` handler
2. **AI Processing**: Add your AI logic in the message handlers
3. **Text-to-Speech**: Send audio responses back to the client

## Troubleshooting

### Common Issues

1. **Microphone Access Denied**
   - Check browser permissions
   - Ensure microphone is not used by other applications

2. **WebSocket Connection Failed**
   - Verify server is running on correct port
   - Check firewall settings

3. **Audio Not Recording**
   - Check browser console for errors
   - Verify microphone hardware is working

### Browser Compatibility

- **Chrome/Edge**: Full support
- **Firefox**: Full support
- **Safari**: Limited WebSocket support
- **Mobile Browsers**: Varies by platform

## Security Notes

- This is a development/demo application
- WebSocket connections are not encrypted (use WSS in production)
- Audio data is transmitted in base64 format
- Consider implementing authentication for production use

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.
