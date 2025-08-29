# Mini LLM Chat REPL

A simple command-line REPL (Read-Eval-Print Loop) interface for chatting with Large Language Models using OpenAI's API.

## Features

- 💬 Interactive chat with OpenAI's GPT models
- 📝 Conversation history management
- 💾 Save and load conversations
- 🔧 Configurable system messages
- 📡 Switch between different models
- 🎨 Clean, emoji-enhanced interface
- ⚡ Error handling and graceful exits

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```
   
   Or pass it as a command-line argument (see Usage below).

## Usage

### Basic Usage
```bash
python chat_repl.py
```

### Advanced Usage
```bash
# Use a specific model
python chat_repl.py --model gpt-4

# Pass API key directly
python chat_repl.py --api-key your-api-key-here

# Combine options
python chat_repl.py --model gpt-4 --api-key your-api-key-here
```

## Commands

Once the REPL is running, you can use these commands:

- `/help` - Show help message with all commands
- `/clear` - Clear conversation history
- `/save [filename]` - Save conversation to JSON file
- `/load <filename>` - Load conversation from JSON file
- `/system <message>` - Set or view system message
- `/model <name>` - Change the AI model (e.g., gpt-4, gpt-3.5-turbo)
- `/history` - Show conversation history
- `/quit` or `/exit` - Exit the REPL

## Example Session

```
🚀 Mini LLM Chat REPL Started!
📡 Using model: gpt-3.5-turbo
💡 Type '/help' for commands or just start chatting!
==================================================

👤 You: Hello! What's the weather like today?

🤖 Assistant: I don't have access to real-time weather data, but I'd be happy to help you find current weather information! You could:

1. Check a weather app on your phone
2. Visit weather.com or your local weather service website
3. Ask a voice assistant like Siri or Google Assistant

Is there anything else I can help you with?

👤 You: /save my_chat.json
💾 Conversation saved to my_chat.json

👤 You: /quit
👋 Goodbye!
```

## Configuration

### Supported Models
- `gpt-3.5-turbo` (default)
- `gpt-4`
- `gpt-4-turbo-preview`
- Any other OpenAI chat model

### Environment Variables
- `OPENAI_API_KEY` - Your OpenAI API key

## Error Handling

The REPL gracefully handles:
- Invalid API keys
- Rate limiting
- Network errors
- Keyboard interrupts (Ctrl+C)
- Invalid commands

## File Structure

```
llm_chat_repl/
├── chat_repl.py      # Main REPL implementation
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

## Requirements

- Python 3.7+
- OpenAI Python library
- Valid OpenAI API key

## License

This project is open source and available under the MIT License.