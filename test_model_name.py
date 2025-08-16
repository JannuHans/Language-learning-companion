#!/usr/bin/env python3
"""
Test script to verify the correct model name is being used
"""

import yaml
from python.config import Config
from python.utils import init_gemini

def test_model_name():
    """Test if the correct model name is being used"""
    try:
        print("🧪 Testing Model Name Configuration...")
        
        # Load config
        config = Config.from_yml_file('config.yml')
        print(f"✅ Config loaded: {config.model.name}")
        
        # Load keys
        config.update_from_yml_file('keys.yml')
        print(f"✅ Keys loaded: {config.gemini.api_key[:20]}...")
        
        # Initialize Gemini
        gemini_client = init_gemini(config)
        print(f"✅ Gemini client created")
        
        # Check what model is actually being used
        print(f"🔍 Model being used: {gemini_client.model_name}")
        
        if 'gemini-1.5-pro' in gemini_client.model_name:
            print("🎉 Correct model name is being used!")
            return True
        else:
            print(f"❌ Wrong model name: {gemini_client.model_name}")
            return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_model_name()
