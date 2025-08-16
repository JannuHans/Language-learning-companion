#!/usr/bin/env python3
"""
Test script to verify setup configuration
"""

import yaml
from python.config import Config

def test_setup_config():
    """Test if the setup configuration is working"""
    try:
        print("🧪 Testing Setup Configuration...")
        
        # Load current config
        config = Config.from_yml_file('config.yml')
        print(f"✅ Current config loaded")
        print(f"   Model: {config.model.name}")
        print(f"   User: {config.user.name}")
        print(f"   Bot: {config.user.bot}")
        print(f"   Learning Language: {config.language.learning}")
        print(f"   Native Language: {config.language.native}")
        
        # Test if config can be updated
        test_data = {
            "model": {"name": "gemini-1.5-pro", "temperature": 0.7},
            "user": {"name": "TestUser", "image": "/static/user.png", "gender": "male"},
            "bot": {"name": "TestTutor", "image": "/static/bots_profile/nicolas.png", "gender": "male", "voice": "en-US-Standard-A"},
            "language": {"native": "en", "learning": "fr", "level": "beginner"},
            "behavior": {"auto_send_recording": False}
        }
        
        # Save test config
        with open('test_config.yml', 'w') as f:
            yaml.dump(test_data, f, allow_unicode=True)
        print("✅ Test config saved")
        
        # Load test config
        test_config = Config.from_yml_file('test_config.yml')
        print(f"✅ Test config loaded: {test_config.model.name}")
        
        # Clean up
        import os
        os.remove('test_config.yml')
        print("✅ Test config cleaned up")
        
        print("\n🎉 Setup configuration is working correctly!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_setup_config()
