# Language Learning Companion - Gemini Version

This is a modified version of the Language Learning Companion that uses only the Gemini API instead of multiple external APIs.

## Features

- **Chat with AI Tutor**: Practice languages with an AI tutor using Gemini
- **Language Learning**: Supports multiple languages for learning
- **Simple Setup**: Only requires a Gemini API key
- **Web Interface**: Easy-to-use web UI for language practice

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**:
   - Your Gemini API key is already configured in `keys.yml`
   - The API key is: `AIzaSyB9KSN5Tsn-wZua99GtnxnjCstAITw3L-U`

3. **Run the Application**:
   ```bash
   python companion.py
   ```

4. **Access the Web Interface**:
   - Open your browser and go to: `http://localhost:5000`
   - Go to `/setup` to configure your learning session
   - Start practicing languages!

## Configuration

- **config.yml**: Main application configuration
- **keys.yml**: API keys (keep this secure)

## What's Different from Original

- ✅ **Gemini API**: Uses Google's Gemini for chat completions
- ❌ **No OpenAI**: Removed OpenAI dependency
- ❌ **No Google Cloud**: Removed Google Cloud Translate and Text-to-Speech
- ⚠️ **Limited TTS**: Text-to-speech is simplified (placeholder)
- ⚠️ **Limited STT**: Speech-to-text is simplified (placeholder)

## Future Improvements

You can enhance this by:
1. Integrating Gemini's audio capabilities when available
2. Adding free TTS services like gTTS or pyttsx3
3. Implementing better language detection algorithms

## Troubleshooting

- **API Key Error**: Make sure your Gemini API key is valid
- **Import Errors**: Ensure all dependencies are installed
- **Port Issues**: Change the port in companion.py if 5000 is busy

## Support

This is a modified version for educational purposes. The original project can be found on GitHub.
