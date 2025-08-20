# 🎤 Real Estate Voice Agent - Demo Guide

## Quick Start Demo

### 1. Start the Application
```bash
# Option 1: Use the startup script (recommended)
./start.sh

# Option 2: Manual startup
source venv/bin/activate
python run.py
```

### 2. Open Your Browser
Navigate to: **http://localhost:8000**

### 3. Test the Application

#### Step 1: Connect
- Click the **"Connect"** button
- You should see: "Connected to server" in the status
- The log will show: "Connected to WebSocket server"

#### Step 2: Test Microphone
- Click the **🎤 microphone button**
- Allow microphone access when prompted
- Watch the audio visualizer bars move
- The button will pulse and show "Recording..."

#### Step 3: Speak into Microphone
- Say something like: "Hello, this is a test"
- Watch the real-time audio visualization
- Check the logs for audio data transmission

#### Step 4: Stop Recording
- Click the microphone button again
- Recording will stop
- Status returns to "Connected to server"

### 4. What You'll See

#### Audio Visualization
- 20 animated bars showing frequency levels
- Bars move in real-time based on your voice
- Smooth animations and responsive design

#### Real-time Logging
- Connection status updates
- Audio start/stop notifications
- Server response messages
- Audio data transmission confirmations

#### WebSocket Communication
- Real-time bidirectional communication
- Audio data streaming at 100ms intervals
- Server echo responses for testing

### 5. Test Different Scenarios

#### Test 1: Basic Communication
- Connect and send a text message
- Verify server responds with echo

#### Test 2: Audio Streaming
- Start recording and speak continuously
- Watch audio data being transmitted
- Check server logs for audio chunks

#### Test 3: Connection Management
- Disconnect and reconnect
- Test multiple browser tabs
- Verify proper cleanup

### 6. Expected Results

✅ **Connection**: WebSocket establishes successfully  
✅ **Microphone**: Browser requests and gets microphone access  
✅ **Recording**: Audio capture starts and visualizer activates  
✅ **Streaming**: Audio data transmits to server every 100ms  
✅ **Echo**: Server responds with audio data confirmation  
✅ **UI**: Smooth animations and responsive controls  

### 7. Troubleshooting

#### If Microphone Doesn't Work
- Check browser permissions
- Ensure microphone isn't used by other apps
- Try refreshing the page

#### If Connection Fails
- Verify server is running on port 8000
- Check browser console for errors
- Ensure no firewall blocking

#### If Audio Visualization is Static
- Check microphone permissions
- Verify audio input is working
- Try speaking louder or closer to mic

### 8. Next Steps

Once you've verified everything works:

1. **Customize Audio Processing**: Modify `main.py` to add speech-to-text
2. **Add AI Integration**: Connect to voice AI services
3. **Enhance UI**: Add more controls and visualizations
4. **Production Ready**: Add authentication and security

### 9. Technical Details

- **Audio Format**: WebM with Opus codec
- **Sample Rate**: 16kHz
- **Channels**: Mono (1 channel)
- **Streaming**: 100ms chunks via WebSocket
- **Encoding**: Base64 for transmission
- **Browser Support**: Chrome, Firefox, Edge, Safari

---

🎉 **Congratulations!** You've successfully tested a real-time audio streaming application with FastAPI and WebSockets!
