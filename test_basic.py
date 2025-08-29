#!/usr/bin/env python3
"""
Basic test to verify the chat_repl.py syntax and structure
"""

def test_imports():
    """Test that all required modules can be imported (except openai)"""
    import os
    import sys
    import json
    from typing import List, Dict
    print("✅ Basic imports successful")

def test_file_structure():
    """Test that the main file exists and has the expected structure"""
    with open('chat_repl.py', 'r') as f:
        content = f.read()
    
    required_elements = [
        'class ChatREPL',
        'def __init__',
        'def get_response',
        'def run',
        'def main',
        'if __name__ == "__main__"'
    ]
    
    for element in required_elements:
        if element not in content:
            print(f"❌ Missing: {element}")
            return False
        else:
            print(f"✅ Found: {element}")
    
    return True

def test_help_functionality():
    """Test that help text is properly defined"""
    with open('chat_repl.py', 'r') as f:
        content = f.read()
    
    help_commands = ['/help', '/clear', '/save', '/load', '/quit', '/exit']
    
    for command in help_commands:
        if command in content:
            print(f"✅ Command documented: {command}")
        else:
            print(f"⚠️  Command may be missing: {command}")

if __name__ == "__main__":
    print("🧪 Testing Mini LLM Chat REPL")
    print("=" * 40)
    
    test_imports()
    print()
    
    if test_file_structure():
        print("✅ File structure test passed")
    else:
        print("❌ File structure test failed")
    print()
    
    test_help_functionality()
    print()
    
    print("🎉 Basic tests completed!")
    print("\n📝 To fully test the REPL:")
    print("1. Install requirements: pip install -r requirements.txt")
    print("2. Set OPENAI_API_KEY environment variable")
    print("3. Run: python chat_repl.py")