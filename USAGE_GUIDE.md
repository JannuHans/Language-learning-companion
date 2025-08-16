# 🚀 Language Learning Companion - Complete Usage Guide

## 📋 Table of Contents
1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Using the Web Interface](#using-the-web-interface)
6. [Troubleshooting](#troubleshooting)
7. [Customization](#customization)
8. [API Usage](#api-usage)

---

## 🚀 Quick Start

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Run the app**: `python companion.py -k keys.yml`
3. **Open browser**: Go to `http://localhost:5000`
4. **Setup**: Visit `/setup` to configure your session
5. **Start learning**: Begin practicing languages with your AI tutor!

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- A Gemini API key

### Step-by-Step Installation

```bash
# 1. Clone or download the project
# 2. Navigate to the project directory
cd companion-main

# 3. Install dependencies
pip install -r requirements.txt

# 4. Verify installation
python -c "import google.generativeai; print('Installation successful!')"
```

---

## ⚙️ Configuration

### 1. API Key Setup
Your Gemini API key is already configured in `keys.yml`:
```yaml
gemini:
  api_key: "AIzaSyB9KSN5Tsn-wZua99GtnxnjCstAITw3L-U"
```

### 2. Main Configuration (`config.yml`)
```yaml
model:
  name: "gemini-pro"          # Gemini model to use
  temperature: 0.7             # Creativity level (0.0-1.0)

user:
  name: "Student"              # Your name
  image: "/static/user.png"    # Your profile picture
  gender: "male"               # Your gender

bot:
  name: "Nicolas"              # Tutor's name
  image: "/static/bots_profile/nicolas.png"  # Tutor's picture
  gender: "male"               # Tutor's gender
  voice: "en-US-Standard-A"    # Voice for TTS

language:
  native: "en"                 # Your native language
  learning: "es"               # Language you want to learn
  level: "beginner"            # Your current level

behavior:
  auto_send_recording: false   # Auto-send audio recordings
```

### 3. Available Tutors
**Male Tutors**: Nicolas, James, Michael, Mario, Henry
**Female Tutors**: Renée, Charlotte, Sofia, Kate, Marie

### 4. Supported Languages
- **Learning Languages**: English, Spanish, French, German, Italian, Portuguese, and more
- **Native Languages**: All major languages supported

---

## 🏃‍♂️ Running the Application

### Basic Run
```bash
python companion.py -k keys.yml
```

### With Custom Config
```bash
python companion.py -c my_config.yml -k keys.yml
```

### Command Line Options
- `-c, --config`: Configuration file (default: `config.yml`)
- `-k, --keys`: API keys file (default: none)

---

## 🌐 Using the Web Interface

### 1. Homepage (`/`)
- **Restart**: Click restart button to reload configuration
- **Session Management**: View current session status
- **Error Display**: See any server errors

### 2. Setup Page (`/setup`)
Configure your learning session:

#### Model Settings
- **Model Name**: Choose Gemini model (default: gemini-pro)
- **Temperature**: Set creativity level (0.0 = focused, 1.0 = creative)

#### User Profile
- **Name**: Enter your name
- **Profile Image**: URL to your profile picture
- **Gender**: Select your gender

#### Tutor Selection
- **Tutor**: Choose from available tutors
- **Voice**: Select voice for text-to-speech
- **Language**: Choose learning language

#### Language Settings
- **Native Language**: Your first language
- **Learning Language**: Language you want to practice
- **Level**: Beginner, Intermediate, or Advanced

### 3. Chat Interface
- **Type Messages**: Send text messages to your tutor
- **Audio Recording**: Record voice messages (if enabled)
- **Translation**: Get translations between languages
- **Session History**: View conversation history

---

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. API Key Errors
```
ValueError: Gemini API key is required
```
**Solution**: 
- Check `keys.yml` file exists
- Verify API key is correct
- Run with `-k keys.yml` parameter

#### 2. Import Errors
```
ModuleNotFoundError: No module named 'google.generativeai'
```
**Solution**: 
```bash
pip install google-generativeai
```

#### 3. Port Already in Use
```
Address already in use
```
**Solution**: 
- Change port in `companion.py` (line ~470)
- Kill existing process using port 5000

#### 4. Configuration File Not Found
```
Config file not found. Go to /setup to configure the app.
```
**Solution**: 
- Create `config.yml` file
- Run setup page at `/setup`

#### 5. Gemini API Errors
```
google.generativeai.types.BlockedPromptException
```
**Solution**: 
- Check your API key permissions
- Verify Gemini API is enabled in Google Cloud Console

### Debug Mode
Enable debug logging by modifying `companion.py`:
```python
app.run(debug=True)
```

---

## 🎨 Customization

### 1. Adding New Tutors
Edit `python/consts.py`:
```python
MALE_TUTORS = [
    "Nicolas",
    "James",
    "Michael",
    "Mario",
    "Henry",
    "YourNewTutor"  # Add here
]
```

### 2. Customizing Prompts
Edit `python/chatbot.py`:
```python
SYSTEM_PROMPT = """Your custom prompt here..."""
```

### 3. Adding New Languages
Edit `python/consts.py`:
```python
INPUT_LANGUAGES = [
    "English",
    "Spanish",
    "YourNewLanguage"  # Add here
]
```

### 4. Custom Voice Settings
Edit `python/speech.py`:
```python
def voices_by_features():
    voices_dict = {
        "your-lang": {
            "male": ["your-voice-1", "your-voice-2"],
            "female": ["your-voice-3", "your-voice-4"]
        }
    }
    return voices_dict
```

---

## 🔌 API Usage

### 1. Chat Endpoints
- `POST /get_response`: Get AI tutor response
- `POST /get_next_message`: Stream response chunks
- `POST /store_message`: Save message to memory

### 2. Audio Endpoints
- `POST /upload_recording`: Upload audio recording
- `POST /transcribe_recording`: Convert speech to text
- `POST /play_bot_recording`: Play bot audio response

### 3. Language Endpoints
- `POST /translate_text`: Translate text between languages
- `POST /user_message_info`: Get message metadata
- `POST /set_language`: Set recording language

### 4. Session Management
- `GET /save_session`: Save current session
- `GET /load_session`: Load previous session
- `GET /memory`: View conversation memory

---

## 📱 Mobile Usage

The web interface is responsive and works on mobile devices:
- **Touch-friendly**: Optimized for touch screens
- **Responsive design**: Adapts to different screen sizes
- **Audio support**: Works with mobile audio recording

---

## 🔒 Security Notes

- **API Key**: Keep your `keys.yml` file secure
- **Environment Variables**: Use `$ENV_VAR` syntax for sensitive data
- **HTTPS**: For production, enable HTTPS
- **Access Control**: Consider adding authentication

---

## 🚀 Performance Tips

1. **Temperature**: Lower values (0.1-0.3) for focused responses
2. **Session Length**: Keep sessions manageable for better performance
3. **Audio Files**: Use compressed audio formats for faster uploads
4. **Memory**: Monitor memory usage for long sessions

---

## 📞 Support

### Getting Help
1. Check this usage guide
2. Review error messages in the web interface
3. Check server logs in the terminal
4. Verify API key and configuration

### Common Commands
```bash
# Check Python version
python --version

# Check installed packages
pip list

# Test Gemini API
python -c "import google.generativeai as genai; genai.configure(api_key='YOUR_KEY'); print('API working!')"

# Run with verbose output
python companion.py -k keys.yml --verbose
```

---

## 🎯 Next Steps

1. **Start Learning**: Begin your first language session
2. **Customize**: Adjust settings to your preferences
3. **Explore**: Try different tutors and languages
4. **Enhance**: Add your own features and improvements

---

**Happy Learning! 🌍✨**

Your AI language tutor is ready to help you master new languages using the power of Gemini AI!
