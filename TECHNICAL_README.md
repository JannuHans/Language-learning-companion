# 🔧 Technical Documentation - Akhilesh's Language Learning Companion

This document provides a comprehensive technical overview of how the language learning application works, including architecture, data flow, and implementation details.

## 🏗️ **System Architecture**

### **High-Level Overview**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Frontend  │    │   Flask Backend │    │   Gemini AI API │
│   (HTML/CSS/JS) │◄──►│   (Python)      │◄──►│   (Google)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Audio Files   │    │   Configuration │    │   AI Responses  │
│   (MP3/WAV)     │    │   (YAML)        │    │   (Text)        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### **Technology Stack**
- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5, FontAwesome)
- **Backend**: Python 3.8+, Flask web framework
- **AI Engine**: Google Gemini 1.5 Pro API
- **Audio Processing**: SpeechRecognition, gTTS, PyAudio
- **Configuration**: YAML-based settings management
- **Database**: In-memory storage with file persistence

## 📁 **Project Structure**

```
companion-main/
├── companion.py              # Main Flask application entry point
├── requirements.txt          # Python dependencies
├── config.yml               # Main configuration file
├── keys.yml                 # API keys (private)
├── README.md                # User documentation
├── TECHNICAL_README.md      # This technical documentation
├── python/                  # Core Python modules
│   ├── __init__.py
│   ├── chatbot.py          # AI conversation logic
│   ├── config.py           # Configuration management
│   ├── consts.py           # Constants and enums
│   ├── language.py         # Language detection/translation
│   ├── memory.py           # Conversation memory system
│   ├── speech.py           # Audio processing (STT/TTS)
│   ├── utils.py            # Utility functions
│   └── app_cache.py        # Application state management
├── static/                  # Static assets
│   ├── tmp/                # Temporary audio files
│   ├── bots_profile/       # AI tutor profile images
│   ├── css/                # Stylesheets
│   └── js/                 # JavaScript files
├── templates/               # HTML templates
│   ├── index.html          # Main chat interface
│   └── setup.html          # Configuration page
└── tests/                  # Test scripts
    ├── test_audio.py       # Audio functionality tests
    ├── test_setup.py       # Configuration tests
    └── test_gemini.py      # AI API tests
```

## 🔄 **Data Flow & Application Lifecycle**

### **1. Application Startup**
```python
# companion.py - Main entry point
def restart():
    global config, memory, chatbot, voices_by_features
    
    # Load configuration from YAML files
    config = Config.from_yml_file('config.yml')
    config.update_from_yml_file('keys.yml')
    
    # Initialize AI client
    gemini_client = utils.init_gemini(config)
    config.gemini.client = gemini_client
    
    # Initialize speech and language services
    speech.init_speech(config)
    language.init_language(config)
    
    # Load voice configurations
    voices_by_features = speech.voices_by_features()
```

### **2. Configuration Management**
```python
# python/config.py - Configuration class
class Config:
    def __init__(self):
        self.model = ModelConfig()
        self.user = UserConfig()
        self.bot = BotConfig()
        self.language = LanguageConfig()
        self.behavior = BehaviorConfig()
        self.gemini = GeminiConfig()
    
    @classmethod
    def from_yml_file(cls, filename: str) -> 'Config':
        # Load YAML configuration with validation
        with open(filename, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        return cls.from_dict(data)
```

### **3. AI Conversation Flow**
```python
# python/chatbot.py - Conversation management
class Chatbot:
    def get_response(self, is_initial_message: bool = False):
        # Build conversation context
        history = self._build_conversation_history()
        
        # Generate AI response using Gemini
        response = self._generate_response(history)
        
        # Stream response for real-time display
        for chunk in response:
            yield chunk.text
```

## 🎵 **Audio Processing System**

### **Speech-to-Text (STT)**
```python
# python/speech.py - Speech recognition
def speech2text(filename: str, language: str) -> str:
    try:
        # Initialize Google Speech Recognition
        recognizer = sr.Recognizer()
        
        # Load audio file
        with sr.AudioFile(filename) as source:
            audio_data = recognizer.record(source)
        
        # Perform recognition with language-specific settings
        lang_map = {'en': 'en-US', 'es': 'es-ES', 'fr': 'fr-FR'}
        recognizer_lang = lang_map.get(language, 'en-US')
        
        # Convert speech to text
        text = recognizer.recognize_google(audio_data, language=recognizer_lang)
        return text
        
    except sr.UnknownValueError:
        return "Sorry, I couldn't understand what you said."
```

### **Text-to-Speech (TTS)**
```python
# python/speech.py - Text-to-speech generation
def text2speech(text: str, filename: str, voice: Optional[dict] = None) -> str:
    try:
        # Extract language from voice configuration
        if voice and 'language_code' in voice:
            lang_code = voice['language_code'].split('-')[0]
        else:
            lang_code = 'en'
        
        # Create gTTS object and generate audio
        tts = gTTS(text=text, lang=lang_code, slow=False)
        tts.save(filename)
        
        return filename
        
    except Exception as e:
        # Fallback to text file if TTS fails
        with open(filename, "w") as f:
            f.write(f"TTS error for: {text}")
        return filename
```

### **Audio File Management**
```python
# python/utils.py - Audio file handling
def bot_text_to_speech(text: str, message_index: int, counter: int, voice: Optional[dict] = None) -> str:
    # Generate unique filename for audio
    filename = os.path.join(TEMP_DIR, f"bot_speech_{message_index}_{counter}.mp3")
    
    # Convert text to speech
    speech.text2speech(text, filename, voice=voice)
    
    return filename
```

## 🤖 **AI Integration (Gemini)**

### **API Configuration**
```python
# python/utils.py - Gemini API setup
def init_gemini(config: Config):
    # Extract API key from configuration
    gemini_config = config.get("gemini", {})
    api_key = gemini_config.get('api_key', None)
    
    if not api_key:
        raise ValueError("Gemini API key is required")
    
    # Configure Gemini client
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-1.5-pro')
```

### **Conversation Generation**
```python
# python/chatbot.py - AI response generation
def _generate_response(self, history: List[Dict[str, str]]):
    try:
        # Convert history to Gemini format
        gemini_messages = []
        for msg in history:
            if msg["role"] == "system":
                gemini_messages.append({"role": "user", "parts": [msg["content"]]})
            else:
                gemini_messages.append({"role": msg["role"], "parts": [msg["content"]]})
        
        # Create chat session
        chat = self.client.start_chat(history=gemini_messages[:-1] if len(gemini_messages) > 1 else [])
        
        # Get streaming response
        response = chat.send_message(
            gemini_messages[-1]["parts"][0],
            stream=True
        )
        
        # Yield response chunks
        for chunk in response:
            yield chunk.text
            
    except Exception as e:
        yield f"Error generating response: {str(e)}"
```

## 🌍 **Language & Localization System**

### **Language Detection**
```python
# python/language.py - Language processing
def detect_language(text: str) -> str:
    # Pattern-based language detection
    # This is a simplified implementation
    text_lower = text.lower()
    
    if any(word in text_lower for word in ['hola', 'gracias', 'por favor']):
        return 'es'  # Spanish
    elif any(word in text_lower for word in ['bonjour', 'merci', 's\'il vous plaît']):
        return 'fr'  # French
    elif any(word in text_lower for word in ['hallo', 'danke', 'bitte']):
        return 'de'  # German
    else:
        return 'en'  # Default to English
```

### **Voice Configuration**
```python
# python/speech.py - Voice management
def voices_by_features() -> Dict[str, Dict[str, List[str]]]:
    # Comprehensive voice configuration for multiple languages
    voices_dict = {
        "en-US": {
            "male": ["en-US-Standard-A", "en-US-Standard-B"],
            "female": ["en-US-Standard-C", "en-US-Standard-D"]
        },
        "es-ES": {
            "male": ["es-ES-Standard-A"],
            "female": ["es-ES-Standard-B"]
        },
        # ... more languages
    }
    return voices_dict
```

## 💾 **Memory & State Management**

### **Conversation Memory**
```python
# python/memory.py - Memory system
class Memory:
    def __init__(self):
        self.messages = []
        self.user_recordings = []
        self.bot_recordings = []
    
    def add(self, role: str, message: str, user_recording: str = None, recording: List[str] = None):
        # Store message with metadata
        memory_item = {
            "role": role,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "user_recording": user_recording,
            "recording": recording or []
        }
        self.messages.append(memory_item)
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        # Convert memory to conversation format
        return [{"role": msg["role"], "content": msg["message"]} for msg in self.messages]
```

### **Application Cache**
```python
# python/app_cache.py - State management
class AppCache:
    def __init__(self):
        self.message_generator = None
        self.generated_message = ''
        self.last_sentence = ''
        self.sentences_counter = 0
        self.bot_recordings = []
        self.user_recording = ''
        self.language = 'en'
        self.text2speech_queue = Queue()
        self.play_recordings_queue = Queue()
        self.server_errors = []
        self.config_file = 'config.yml'
```

## 🔌 **Web Interface & API Endpoints**

### **Main Routes**
```python
# companion.py - Flask routes
@app.route('/')
def home():
    # Main chat interface
    # Loads user profile, bot configuration, and chat history

@app.route('/setup', methods=['GET', 'POST'])
def setup():
    # Configuration page
    # Handles both display and saving of settings

@app.route('/get_response', methods=['POST'])
def get_response():
    # Initiates AI conversation
    # Returns first message from chatbot

@app.route('/get_next_message', methods=['POST'])
def get_next_message():
    # Streams remaining AI response
    # Handles text-to-speech generation

@app.route('/transcribe_recording', methods=['POST'])
def transcribe_recording():
    # Processes voice recordings
    # Converts speech to text
```

### **Audio Processing Routes**
```python
@app.route('/play_bot_test_text', methods=['POST'])
def play_bot_test_text():
    # Generates test audio for voice selection
    # Creates MP3 file and returns URL

@app.route('/upload_recording', methods=['POST'])
def upload_recording():
    # Handles voice recording uploads
    # Saves audio files for processing

@app.route('/get_next_from_audio_queue', methods=['GET'])
def get_next_from_audio_queue():
    # Manages audio playback queue
    # Returns next audio file for frontend
```

## 🎨 **Frontend Architecture**

### **JavaScript Modules**
```javascript
// static/main.js - Main chat functionality
class ChatManager {
    constructor() {
        this.messageQueue = [];
        this.audioQueue = [];
        this.isRecording = false;
    }
    
    sendMessage(text) {
        // Send text message to backend
        // Handle response streaming
    }
    
    startVoiceRecording() {
        // Initialize audio recording
        // Handle microphone permissions
    }
    
    playAudio(audioUrl) {
        // Queue audio for playback
        // Manage audio queue
    }
}

// static/audio.js - Audio processing
class AudioManager {
    constructor() {
        this.mediaRecorder = null;
        this.audioChunks = [];
    }
    
    startRecording() {
        // Start audio recording
        // Handle audio data collection
    }
    
    stopRecording() {
        // Stop recording and process audio
        // Send to backend for transcription
    }
}
```

### **CSS Architecture**
```css
/* static/main.css - Main styles */
.chat-container {
    height: 500px;
    overflow-y: auto;
    padding: 1rem;
}

.profile-img {
    width: 60px;
    height: 60px;
    border-radius: 50%;
    object-fit: cover;
}

.tutor-option {
    transition: all 0.3s ease;
    cursor: pointer;
}

.tutor-option:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
}
```

## 🔒 **Security & Configuration**

### **API Key Management**
```yaml
# keys.yml - Secure API configuration
gemini:
  api_key: "YOUR_ACTUAL_API_KEY_HERE"
```

### **Configuration Validation**
```python
# python/config.py - Configuration validation
def validate_config(config_dict: dict) -> bool:
    required_fields = [
        'model.name', 'user.name', 'bot.name', 
        'language.native', 'language.learning'
    ]
    
    for field in required_fields:
        if not get_nested_value(config_dict, field):
            return False
    
    return True
```

## 🧪 **Testing & Quality Assurance**

### **Test Scripts**
```python
# tests/test_audio.py - Audio functionality testing
def test_audio_functionality():
    # Test TTS generation
    # Verify file creation
    # Check voice features
    
# tests/test_setup.py - Configuration testing
def test_setup_config():
    # Test config loading
    # Verify YAML parsing
    # Check configuration updates
    
# tests/test_gemini.py - AI API testing
def test_gemini_connectivity():
    # Test API key validation
    # Verify model access
    # Check response generation
```

### **Error Handling**
```python
# Global error handling in Flask
@app.errorhandler(Exception)
def handle_exception(e):
    # Log error details
    app.logger.error(f"Unhandled exception: {str(e)}")
    
    # Return user-friendly error message
    return jsonify({
        'error': 'An unexpected error occurred',
        'details': str(e) if app.debug else 'Please try again later'
    }), 500
```

## 🚀 **Deployment & Performance**

### **Development Server**
```bash
# Local development
python companion.py -k keys.yml

# Production considerations
export FLASK_ENV=production
export FLASK_DEBUG=0
gunicorn -w 4 -b 0.0.0.0:5000 companion:app
```

### **Performance Optimizations**
- **Audio Caching**: Temporary audio files stored in `static/tmp/`
- **Memory Management**: In-memory conversation storage with cleanup
- **Streaming Responses**: Real-time AI response streaming
- **Queue Management**: Audio playback queue for smooth experience

### **Scalability Considerations**
- **Stateless Design**: Minimal server-side state
- **File Cleanup**: Automatic temporary file removal
- **Memory Limits**: Configurable conversation history limits
- **API Rate Limiting**: Respect Gemini API quotas

## 🔧 **Troubleshooting & Debugging**

### **Common Issues**
1. **Audio Not Working**: Check microphone permissions and PyAudio installation
2. **API Errors**: Verify Gemini API key and model access
3. **Configuration Issues**: Check YAML syntax and required fields
4. **File Path Errors**: Ensure `static/tmp/` directory exists

### **Debug Mode**
```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Check application state
print(f"Config loaded: {config.model.name}")
print(f"Gemini client: {config.gemini.client}")
print(f"Voices available: {len(voices_by_features)}")
```

### **Log Analysis**
```bash
# Monitor application logs
tail -f companion.log

# Check for specific errors
grep "ERROR" companion.log

# Monitor API calls
grep "Gemini" companion.log
```

## 📚 **API Reference**

### **Gemini API Integration**
- **Model**: `gemini-1.5-pro`
- **Streaming**: Enabled for real-time responses
- **Context Length**: Up to 1M tokens
- **Rate Limits**: Respect Google's API quotas

### **Speech Recognition API**
- **Provider**: Google Speech Recognition (free tier)
- **Languages**: 100+ supported languages
- **Audio Formats**: WAV, MP3, FLAC
- **Accuracy**: High for clear speech

### **Text-to-Speech API**
- **Provider**: Google Text-to-Speech (gTTS)
- **Languages**: 100+ supported languages
- **Voice Quality**: Natural-sounding speech
- **Output Format**: MP3 files

## 🔮 **Future Enhancements**

### **Planned Features**
- **Offline Mode**: Local AI models for privacy
- **Multi-user Support**: User authentication and profiles
- **Progress Tracking**: Learning analytics and metrics
- **Custom Tutors**: User-defined AI personalities
- **Mobile App**: Native mobile applications

### **Technical Improvements**
- **Database Integration**: Persistent conversation storage
- **WebSocket Support**: Real-time bidirectional communication
- **Microservices**: Modular architecture for scalability
- **Containerization**: Docker support for easy deployment

---

**This technical documentation provides a comprehensive overview of the application's architecture and implementation. For user-facing documentation, see `README.md`.** 🚀
