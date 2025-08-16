#!/usr/bin/env python3
"""
Test script for configuration loading
"""

import yaml
from python.config import Config

def test_config_loading():
    """Test if configuration files load correctly"""
    try:
        # Test keys.yml
        print("🔑 Testing keys.yml...")
        with open('keys.yml', 'r') as f:
            keys = yaml.safe_load(f)
        print(f"✅ Keys loaded: {keys['gemini']['api_key'][:20]}...")
        
        # Test config.yml
        print("\n⚙️ Testing config.yml...")
        with open('config.yml', 'r') as f:
            config_data = yaml.safe_load(f)
        print(f"✅ Config loaded: {config_data['model']['name']}")
        
        # Test Config class
        print("\n🧪 Testing Config class...")
        config = Config.from_yml_file('config.yml')
        print(f"✅ Config class created: {config.model.name}")
        
        # Test with keys
        config.update_from_yml_file('keys.yml')
        print(f"✅ Keys merged: {config.gemini.api_key[:20]}...")
        
        print("\n🎉 All configuration tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Configuration Loading...")
    test_config_loading()
