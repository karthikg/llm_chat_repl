#!/usr/bin/env python3
"""
Mini LLM Chat REPL
A simple command-line interface for chatting with an LLM using OpenAI's API.
"""

import os
import sys
import json
from typing import List, Dict

try:
    import openai
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("⚠️  OpenAI library not found. Install with: pip install openai")
    
    # Mock classes for when OpenAI isn't available
    class MockOpenAI:
        def __init__(self, api_key):
            pass
        
        def chat_completions_create(self, **kwargs):
            return MockResponse()
    
    class MockResponse:
        def __init__(self):
            self.choices = [MockChoice()]
    
    class MockChoice:
        def __init__(self):
            self.message = MockMessage()
    
    class MockMessage:
        def __init__(self):
            self.content = "This is a mock response. Install the OpenAI library to use real AI responses."


class ChatREPL:
    def __init__(self, api_key: str = None, model: str = "gpt-4o-mini"):
        """Initialize the Chat REPL with OpenAI API."""
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            print("Error: OpenAI API key not found. Please set OPENAI_API_KEY environment variable.")
            sys.exit(1)
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        self.system_message = "You are a helpful AI assistant."
    
    def add_system_message(self, message: str):
        """Set or update the system message."""
        self.system_message = message
    
    def get_response(self, user_input: str) -> str:
        """Get response from the LLM."""
        try:
            # Add user message to conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            
            # Prepare messages for API call
            messages = [{"role": "system", "content": self.system_message}]
            messages.extend(self.conversation_history)
            
            # Make API call
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=1000,
                temperature=0.7
            )
            
            # Extract response content
            assistant_response = response.choices[0].message.content
            
            # Add assistant response to conversation history
            self.conversation_history.append({"role": "assistant", "content": assistant_response})
            
            return assistant_response
            
        except openai.AuthenticationError:
            return "Error: Invalid API key. Please check your OpenAI API key."
        except openai.RateLimitError as r:
            print ("Error " + {str(r)} )
            return "Error: Rate limit exceeded. Please try again later."
        except openai.APIError as e:
            return f"Error: OpenAI API error - {str(e)}"
        except Exception as e:
            return f"Error: Unexpected error - {str(e)}"
    
    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []
        print("🧹 Conversation history cleared.")
    
    def save_conversation(self, filename: str = None):
        """Save conversation to a JSON file."""
        if not filename:
            filename = f"conversation_{len(self.conversation_history)}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump({
                    "system_message": self.system_message,
                    "conversation": self.conversation_history
                }, f, indent=2)
            print(f"💾 Conversation saved to {filename}")
        except Exception as e:
            print(f"Error saving conversation: {e}")
    
    def load_conversation(self, filename: str):
        """Load conversation from a JSON file."""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            self.system_message = data.get("system_message", self.system_message)
            self.conversation_history = data.get("conversation", [])
            print(f"📂 Conversation loaded from {filename}")
        except FileNotFoundError:
            print(f"Error: File {filename} not found.")
        except Exception as e:
            print(f"Error loading conversation: {e}")
    
    def show_help(self):
        """Display help information."""
        help_text = """
🤖 Mini LLM Chat REPL - Commands:
  
  /help           - Show this help message
  /clear          - Clear conversation history
  /save [file]    - Save conversation to file
  /load <file>    - Load conversation from file
  /system <msg>   - Set system message
  /model <name>   - Change model (e.g., gpt-4, gpt-3.5-turbo)
  /history        - Show conversation history
  /quit or /exit  - Exit the REPL
  
Just type your message to chat with the AI!
        """
        print(help_text)
    
    def show_history(self):
        """Display conversation history."""
        if not self.conversation_history:
            print("📝 No conversation history.")
            return
        
        print("📝 Conversation History:")
        print("-" * 50)
        for i, message in enumerate(self.conversation_history):
            role = "👤 You" if message["role"] == "user" else "🤖 Assistant"
            print(f"{role}: {message['content'][:100]}{'...' if len(message['content']) > 100 else ''}")
        print("-" * 50)
    
    def run(self):
        """Run the REPL."""
        print("🚀 Mini LLM Chat REPL Started!")
        print(f"📡 Using model: {self.model}")
        print("💡 Type '/help' for commands or just start chatting!")
        print("=" * 50)
        
        while True:
            try:
                user_input = input("\n👤 You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.startswith('/'):
                    command_parts = user_input[1:].split(' ', 1)
                    command = command_parts[0].lower()
                    args = command_parts[1] if len(command_parts) > 1 else ""
                    
                    if command in ['quit', 'exit']:
                        print("👋 Goodbye!")
                        break
                    elif command == 'help':
                        self.show_help()
                    elif command == 'clear':
                        self.clear_history()
                    elif command == 'save':
                        self.save_conversation(args if args else None)
                    elif command == 'load':
                        if args:
                            self.load_conversation(args)
                        else:
                            print("Error: Please specify a filename to load.")
                    elif command == 'system':
                        if args:
                            self.add_system_message(args)
                            print(f"🔧 System message updated: {args}")
                        else:
                            print(f"🔧 Current system message: {self.system_message}")
                    elif command == 'model':
                        if args:
                            self.model = args
                            print(f"📡 Model changed to: {self.model}")
                        else:
                            print(f"📡 Current model: {self.model}")
                    elif command == 'history':
                        self.show_history()
                    else:
                        print(f"❓ Unknown command: /{command}. Type '/help' for available commands.")
                    
                    continue
                
                # Get AI response
                print("\n🤖 Assistant: ", end="", flush=True)
                response = self.get_response(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Interrupted. Use '/quit' to exit gracefully.")
                continue
            except EOFError:
                print("\n👋 Goodbye!")
                break


def main():
    """Main function to run the Chat REPL."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Mini LLM Chat REPL")
    parser.add_argument("--model", default="gpt-3.5-turbo", help="OpenAI model to use")
    parser.add_argument("--api-key", help="OpenAI API key (or set OPENAI_API_KEY env var)")
    
    args = parser.parse_args()
    
    repl = ChatREPL(api_key=args.api_key, model=args.model)
    repl.run()


if __name__ == "__main__":
    main()