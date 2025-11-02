# AgentGPT Chat Agent using Agno.ai

An interactive chat agent built with the Agno.ai agentic framework that can handle various assignments including research, code generation, file operations, and general question answering.

## Features

- **Interactive CLI Interface**: Chat naturally with the agent through a command-line interface
- **Web Research**: Search and gather information from the web using DuckDuckGo
- **Code Execution**: Execute Python code to perform calculations and data analysis
- **File Operations**: Read, write, and manage files
- **Persistent Memory**: Maintains conversation history using SQLite database
- **Multiple Model Support**: Works with both OpenAI (GPT) and Anthropic (Claude) models
- **Streaming Responses**: Get real-time responses as the agent thinks and generates answers

## Prerequisites

- Python 3.10 or higher
- An API key from either:
  - [OpenAI](https://platform.openai.com/api-keys) (for GPT models)
  - [Anthropic](https://console.anthropic.com/) (for Claude models)

## Installation

1. **Navigate to the chat agent directory:**
   ```bash
   cd agno-chat-agent
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key:**

   Option 1: Using environment variables
   ```bash
   export OPENAI_API_KEY="your-openai-api-key-here"
   # OR
   export ANTHROPIC_API_KEY="your-anthropic-api-key-here"
   ```

   Option 2: Using a .env file
   ```bash
   cp .env.example .env
   # Edit .env and add your API key
   ```

## Usage

### Starting the Chat Agent

Run the chat agent:
```bash
python chat_agent.py
```

Or make it executable and run directly:
```bash
chmod +x chat_agent.py
./chat_agent.py
```

### Commands

Once the agent is running, you can use the following commands:

- **Chat**: Simply type your message and press Enter
- **exit** or **quit**: End the chat session
- **clear**: Clear the conversation history
- **help**: Show help information

### Example Conversations

#### Research and Information Gathering
```
You: Search for the latest developments in quantum computing

Agent: [Uses web search to find current information about quantum computing]
```

#### Code Generation
```
You: Write a Python function to calculate the fibonacci sequence up to n terms

Agent: [Generates a clean, well-documented fibonacci function]
```

#### File Operations
```
You: List all Python files in the current directory

Agent: [Uses file tools to list .py files]
```

#### Mathematical Calculations
```
You: Calculate the sum of all prime numbers between 1 and 100

Agent: [Uses Python tools to compute the result]
```

#### General Questions
```
You: Explain how neural networks work

Agent: [Provides a clear explanation of neural networks]
```

## Configuration

You can customize the agent's behavior by modifying the `ChatAgentConfig` in `chat_agent.py`:

```python
config = ChatAgentConfig(
    model_provider="openai",      # or "anthropic"
    model_id="gpt-4o-mini",        # or "claude-3-5-sonnet-20241022"
    db_path="chat_agent.db",       # Database file location
    enable_web_search=True,        # Enable/disable web search
    enable_file_ops=True,          # Enable/disable file operations
    enable_code_execution=True,    # Enable/disable code execution
    enable_shell=False             # Enable/disable shell commands (security risk)
)
```

## Architecture

The chat agent is built using the following components:

- **Agno Agent**: Core agent with reasoning capabilities
- **Model**: OpenAI GPT or Anthropic Claude for language understanding
- **Tools**:
  - `DuckDuckGoTools`: Web search capabilities
  - `FileTools`: File system operations
  - `PythonTools`: Code execution in a sandboxed environment
  - `ShellTools`: (Optional) Shell command execution
- **Database**: SQLite for persistent conversation history

## Security Considerations

- **Shell Commands**: Disabled by default as they can be a security risk
- **File Operations**: Limited to the agent's working directory
- **Code Execution**: Runs in a controlled environment but exercise caution
- **API Keys**: Never commit your API keys to version control

## Troubleshooting

### "No API key found" Error
- Make sure you've set either `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` environment variable
- Check that your .env file is in the same directory as chat_agent.py
- Verify your API key is valid and has sufficient credits

### Import Errors
- Ensure you're using Python 3.10 or higher
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Make sure your virtual environment is activated

### Database Errors
- Delete the `chat_agent.db` file and restart the agent
- Check file permissions in the working directory

## Advanced Usage

### Using as a Library

You can also use the chat agent as a library in your own Python code:

```python
from chat_agent import create_chat_agent, ChatAgentConfig

# Create configuration
config = ChatAgentConfig(
    model_provider="openai",
    model_id="gpt-4o-mini"
)

# Create agent
agent = create_chat_agent(config)

# Get a response
response = agent.run("What is the weather like today?")
print(response.content)
```

### Customizing Tools

You can add custom tools by extending the agent configuration:

```python
from agno.tools.custom import CustomTool

tools = [
    DuckDuckGoTools(),
    FileTools(),
    CustomTool(),  # Your custom tool
]

agent = Agent(
    name="Custom Agent",
    tools=tools,
    # ... other config
)
```

## Resources

- [Agno Documentation](https://docs.agno.com)
- [Agno GitHub Repository](https://github.com/agno-agi/agno)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Anthropic API Documentation](https://docs.anthropic.com)

## License

This chat agent implementation is part of the AgentGPT project. Please refer to the main project's LICENSE file for licensing information.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests to improve the chat agent.

## Support

If you encounter any issues or have questions:
1. Check the Troubleshooting section above
2. Review the [Agno documentation](https://docs.agno.com)
3. Open an issue in the AgentGPT repository
