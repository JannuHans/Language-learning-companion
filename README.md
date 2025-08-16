# 🌍 Language Learning Companion

A **powerful AI-powered language learning application** that helps you learn new languages through interactive conversations with AI tutors. Built with Python Flask and powered by Google's Gemini AI, this app provides a personalized language learning experience.

## ✨ What This App Does

### 🎯 **Core Purpose**
- **Interactive Language Learning**: Practice speaking, listening, and conversing in your target language
- **AI Tutors**: Choose from multiple AI tutors with different personalities and teaching styles
- **Real-time Conversations**: Have natural conversations with AI tutors that adapt to your skill level
- **Multi-language Support**: Learn any language supported by Gemini AI (Spanish, French, German, Italian, Portuguese, and many more)

### 🚀 **Key Features**
- **Personalized Learning**: Set your native language, target language, and skill level
- **Voice Interaction**: Record your voice and get AI responses (text-to-speech and speech-to-text)
- **Multiple Tutor Personalities**: Choose from various AI tutors (James, Sofia, Nicolas, Charlotte, etc.)
- **Adaptive Difficulty**: AI adjusts conversation complexity based on your skill level
- **Real-time Feedback**: Get instant responses and corrections from your AI tutor
- **Web-based Interface**: Easy-to-use web interface accessible from any device

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **AI Model**: Google Gemini 1.5 Pro
- **Frontend**: HTML, CSS, JavaScript (Bootstrap)
- **Audio Processing**: Web Audio API
- **Configuration**: YAML-based settings

## 📋 Prerequisites

Before you can use this app, you need:

1. **Python 3.8+** installed on your system
2. **Google Gemini API Key** - Get one from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. **Modern Web Browser** (Chrome, Firefox, Safari, Edge)

## 🚀 Installation & Setup

### **Option 1: From GitHub (Recommended)**

#### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/companion-main.git
cd companion-main
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Keys
```bash
# Copy the example configuration file
cp keys.yml.example keys.yml

# Edit keys.yml and add your Gemini API key
# Get your key from: https://makersuite.google.com/app/apikey
```

**⚠️ Important**: 
- Replace `YOUR_API_KEY_HERE` with your actual Gemini API key
- The `keys.yml` file is automatically ignored by Git for security
- Never commit your actual API keys to version control

### Step 4: Run the Application
```bash
python companion.py -k keys.yml
```

The app will start and be available at: **http://localhost:5000**

### **Option 2: Direct Download**

1. **Download the ZIP file** from GitHub releases
2. **Extract and navigate** to the folder
3. **Follow steps 2-4** from Option 1 above

### **🔐 Security Notes**

- ✅ The `keys.yml` file is automatically ignored by Git
- ✅ Use `keys.yml.example` as a template for your configuration
- ⚠️ Never commit your actual API keys to version control
- ⚠️ If you accidentally commit API keys, regenerate them immediately

## 🎮 How to Use

### 🏠 **Getting Started**

1. **Open the App**: Navigate to `http://localhost:5000` in your browser
2. **Setup Page**: Click on the setup icon or go to `/setup` to configure your learning session
3. **Configure Your Profile**:
   - Enter your name and select your gender
   - Choose your profile picture (URL)
   - Set your native language
   - Select your target language for learning
   - Choose your skill level (Beginner/Intermediate/Advanced)

### 👨‍🏫 **Selecting Your Tutor**

1. **Choose a Tutor**: Pick from available AI tutors (James, Sofia, Nicolas, Charlotte, etc.)
2. **Select Voice**: Choose the tutor's voice and speaking style
3. **Language Settings**: Set which language your tutor will speak
4. **Save Configuration**: Click "Save Changes" to store your preferences

### 💬 **Starting a Conversation**

1. **Main Chat Interface**: Return to the main page after setup
2. **Type or Speak**: 
   - Type messages in the text box, OR
   - Click the microphone to record your voice
3. **AI Response**: Your tutor will respond in the target language
4. **Continue Learning**: Keep the conversation going to practice more

### 🎵 **Audio Features**

- **Voice Recording**: Click the microphone to record your speech
- **Text-to-Speech**: Listen to your tutor's responses
- **Auto-play**: Enable automatic audio playback for seamless learning

## ⚙️ Configuration Options

### 📁 **Configuration Files**

- **`config.yml`**: Main application settings (model, user preferences, tutor settings)
- **`keys.yml`**: API keys and sensitive configuration (keep this private!)

### 🔧 **Customizable Settings**

- **AI Model**: Gemini 1.5 Pro (configurable)
- **Temperature**: Controls response creativity (0.0 - 2.0)
- **Auto-send Recording**: Automatically send voice recordings
- **Language Pairs**: Any language combination supported by Gemini

## 🌍 **Supported Languages**

The app supports **all languages** that Gemini AI can handle, including:

- **European Languages**: English, Spanish, French, German, Italian, Portuguese, Dutch, Swedish, Norwegian, Danish, Finnish, Polish, Czech, Hungarian, Romanian, Bulgarian, Croatian, Serbian, Slovenian, Slovak, Estonian, Latvian, Lithuanian
- **Asian Languages**: Chinese (Simplified & Traditional), Japanese, Korean, Vietnamese, Thai, Indonesian, Malay, Filipino, Hindi, Bengali, Urdu, Persian, Arabic, Hebrew, Turkish
- **African Languages**: Swahili, Zulu, Afrikaans, Amharic, Yoruba, Igbo
- **And Many More**: Gemini supports 100+ languages!

## 🎯 **Learning Scenarios**

### 🗣️ **Conversation Practice**
- **Daily Chats**: Practice everyday conversations
- **Role-playing**: Simulate real-world situations
- **Question & Answer**: Ask questions and get detailed responses

### 📚 **Language Skills**
- **Vocabulary Building**: Learn new words in context
- **Grammar Practice**: Get corrections and explanations
- **Pronunciation**: Practice speaking with AI feedback
- **Listening Comprehension**: Understand spoken responses

### 🎭 **Cultural Learning**
- **Cultural Context**: Learn about customs and traditions
- **Idioms & Expressions**: Understand local language nuances
- **Formal vs Informal**: Practice different speech registers

## 🔧 **Troubleshooting**

### ❌ **Common Issues**

1. **"Gemini API key is required"**
   - Make sure you created `keys.yml` with your API key
   - Run the app with: `python companion.py -k keys.yml`

2. **"Model not found" errors**
   - The app automatically uses `gemini-1.5-pro`
   - Ensure your API key is valid and has access to Gemini

3. **Setup page not working**
   - Check that all required fields are filled
   - Ensure the app is running with proper permissions

4. **Audio not working**
   - Check browser permissions for microphone access
   - Ensure your device has working audio input/output

### 🆘 **Getting Help**

- **Check Logs**: Look at the terminal output for error messages
- **Browser Console**: Press F12 to check for JavaScript errors
- **API Status**: Verify your Gemini API key is working
- **Restart App**: Use the restart button or restart the Python process

## 🚀 **Advanced Usage**

### 🔄 **Restarting the App**
- Use the "Restart App" button in the setup page
- Or restart manually: `Ctrl+C` then `python companion.py -k keys.yml`

### 📊 **Monitoring Performance**
- Check the terminal for real-time logs
- Monitor API usage in your Google AI Studio dashboard
- Track learning progress through conversation history

### 🎨 **Customization**
- Modify `config.yml` for different settings
- Adjust tutor personalities and responses
- Customize the learning experience

## 🤝 **Contributing**

This is an open-source project! Feel free to:
- Report bugs and issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 **License**

This project is open source and available under the [MIT License](LICENSE).

## 🙏 **Acknowledgments**

- **Google Gemini AI** for providing the powerful language model
- **Flask** for the web framework
- **Open Source Community** for various libraries and tools

## 📞 **Support**

If you need help:
1. Check this README first
2. Look at the troubleshooting section
3. Check the logs for error messages
4. Ensure your API key is valid and working

---

**Happy Learning! 🌟**

Start your language learning journey today with your AI companion. Whether you're a beginner or advanced learner, this app will help you practice and improve your language skills through natural conversations.
