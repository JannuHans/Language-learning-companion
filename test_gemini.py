#!/usr/bin/env python3
"""
Test script for Gemini API integration
"""

import google.generativeai as genai
import yaml

def test_gemini_api():
    """Test if Gemini API is working"""
    try:
        # Load API key
        with open('keys.yml', 'r') as f:
            keys = yaml.safe_load(f)
        
        api_key = keys['gemini']['api_key']
        print(f"✅ API Key loaded: {api_key[:20]}...")
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        
        # List available models
        print("📋 Available models:")
        for m in genai.list_models():
            print(f"  - {m.name}")
        
        # Try different model names
        model_names = ['gemini-1.5-pro', 'gemini-1.5-flash', 'gemini-pro']
        
        for model_name in model_names:
            try:
                print(f"\n🧪 Testing model: {model_name}")
                model = genai.GenerativeModel(model_name)
                print(f"✅ Model {model_name} initialized")
                
                # Test simple generation
                response = model.generate_content("Say 'Hello, Gemini is working!' in 5 words or less.")
                print(f"✅ Test response: {response.text}")
                
                # Test chat
                chat = model.start_chat(history=[])
                response = chat.send_message("Hi, I'm testing the chat functionality. Please respond with 'Chat is working!'")
                print(f"✅ Chat response: {response.text}")
                
                print(f"\n🎉 Model {model_name} is working correctly!")
                return model_name
                
            except Exception as e:
                print(f"❌ Model {model_name} failed: {e}")
                continue
        
        print("\n❌ No working models found")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Gemini API Integration...")
    working_model = test_gemini_api()
    if working_model:
        print(f"\n💡 Use model: {working_model}")
