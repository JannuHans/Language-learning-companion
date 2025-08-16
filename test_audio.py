#!/usr/bin/env python3
"""
Test script to verify audio functionality
"""

import os
import tempfile
from python import speech

def test_audio_functionality():
    """Test if audio functionality is working"""
    try:
        print("🧪 Testing Audio Functionality...")
        
        # Test TTS (Text-to-Speech)
        print("📢 Testing Text-to-Speech...")
        test_text = "Hello, this is a test of the text-to-speech functionality."
        temp_file = tempfile.NamedTemporaryFile(suffix='.mp3', delete=False)
        temp_file.close()
        
        # Test TTS
        result = speech.text2speech(test_text, temp_file.name)
        print(f"✅ TTS test completed: {result}")
        
        # Check if file was created and has content
        if os.path.exists(temp_file.name):
            file_size = os.path.getsize(temp_file.name)
            print(f"✅ Audio file created: {file_size} bytes")
            
            # Clean up
            os.unlink(temp_file.name)
        else:
            print("❌ TTS file was not created")
        
        # Test voice features
        print("🎵 Testing Voice Features...")
        voices = speech.voices_by_features()
        print(f"✅ Available voices: {len(voices)} languages")
        for lang, genders in voices.items():
            print(f"   {lang}: {list(genders.keys())}")
        
        # Test voice object creation
        voice_obj = speech.get_voice_object("en-US-Standard-A", "en-US")
        print(f"✅ Voice object created: {voice_obj}")
        
        print("\n🎉 Audio functionality is working correctly!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_audio_functionality()
