import google.generativeai as genai
from typing import Dict, List, Optional
from python.config import Config
import os
import subprocess
import tempfile
import speech_recognition as sr
from gtts import gTTS
import io

# Initialize Gemini client
gemini_client = None


def init_speech(config: Config, credentials: Optional[dict] = None) -> None:
    """
    Initialize Gemini client for speech-to-text

    :param config: Config
    :param credentials: Gemini API key
    """
    global gemini_client
    gemini_client = config.gemini.client


def get_voice_object(voice_name: str, language_code: str) -> dict:
    """
    Create a voice object for TTS

    :param voice_name: voice name
    :param language_code: language code and locale (i.e. 'en-US')
    :return: a voice object
    """
    return {"name": voice_name, "language_code": language_code}


def speech2text(filename: str, language: str) -> str:
    """
    Convert mp3 filename containing recording to text using speech recognition

    :param filename: mp3 filename with recording
    :param language: ISO 639-1 code of the language spoken in the recording.
                     If None, STT service will try to figure it out, by it might hurt performances
    :return: transcribed text
    """
    try:
        # Initialize recognizer
        recognizer = sr.Recognizer()
        
        # Load the audio file
        with sr.AudioFile(filename) as source:
            # Read the audio data
            audio_data = recognizer.record(source)
            
            # Convert speech to text
            # Map language codes to recognizer language
            lang_map = {
                'en': 'en-US',
                'es': 'es-ES', 
                'fr': 'fr-FR',
                'de': 'de-DE',
                'it': 'it-IT',
                'pt': 'pt-PT',
                'ja': 'ja-JP',
                'ko': 'ko-KR',
                'zh': 'zh-CN',
                'ru': 'ru-RU'
            }
            
            recognizer_lang = lang_map.get(language, 'en-US')
            
            # Perform the recognition
            text = recognizer.recognize_google(audio_data, language=recognizer_lang)
            return text
            
    except sr.UnknownValueError:
        return "Sorry, I couldn't understand what you said. Please try again."
    except sr.RequestError as e:
        return f"Speech recognition service error: {e}"
    except Exception as e:
        return f"Error processing audio: {e}"


def text2speech(text: str, filename: str, voice: Optional[dict] = None) -> str:
    """
    Convert text to speech using gTTS

    :param text: text to be converted
    :param filename: mp3 file with saved speech audio
    :param voice: an optional alternative voice, instead of the default one
    :return: filename
    """
    try:
        # Extract language from voice object or use default
        if voice and 'language_code' in voice:
            lang_code = voice['language_code'].split('-')[0]  # Extract 'en' from 'en-US'
        else:
            lang_code = 'en'  # Default to English
        
        # Create gTTS object
        tts = gTTS(text=text, lang=lang_code, slow=False)
        
        # Save to file
        tts.save(filename)
        
        return filename
        
    except Exception as e:
        print(f"TTS Error: {e}")
        # Create a fallback file
        with open(filename, "w") as f:
            f.write(f"TTS error for: {text}")
        return filename


def voices_by_features() -> Dict[str, Dict[str, List[str]]]:
    """
    Return voices supported by TTS, by language and gender

    :return: Dict: {lang: {gender: [list of voices]}}
    """
    # Extended voice list with more languages
    voices_dict = {
        "en-US": {
            "male": ["en-US-Standard-A", "en-US-Standard-B"],
            "female": ["en-US-Standard-C", "en-US-Standard-D"]
        },
        "es-ES": {
            "male": ["es-ES-Standard-A"],
            "female": ["es-ES-Standard-B"]
        },
        "fr-FR": {
            "male": ["fr-FR-Standard-A"],
            "female": ["fr-FR-Standard-B"]
        },
        "de-DE": {
            "male": ["de-DE-Standard-A"],
            "female": ["de-DE-Standard-B"]
        },
        "it-IT": {
            "male": ["it-IT-Standard-A"],
            "female": ["it-IT-Standard-B"]
        },
        "pt-PT": {
            "male": ["pt-PT-Standard-A"],
            "female": ["pt-PT-Standard-B"]
        },
        "ja-JP": {
            "male": ["ja-JP-Standard-A"],
            "female": ["ja-JP-Standard-B"]
        },
        "ko-KR": {
            "male": ["ko-KR-Standard-A"],
            "female": ["ko-KR-Standard-B"]
        },
        "zh-CN": {
            "male": ["zh-CN-Standard-A"],
            "female": ["zh-CN-Standard-B"]
        },
        "ru-RU": {
            "male": ["ru-RU-Standard-A"],
            "female": ["ru-RU-Standard-B"]
        }
    }
    return voices_dict
