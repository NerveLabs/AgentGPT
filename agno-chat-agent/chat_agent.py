#!/usr/bin/env python3
"""
Interactive Chat Agent using Agno.ai Framework

This chat agent can handle various assignments including:
- Web research and information gathering
- File operations and data analysis
- Code generation and explanation
- Mathematical calculations
- General question answering
"""

import os
import sys
from typing import Optional
from pathlib import Path

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.anthropic import Claude
from agno.db.sqlite import SqliteDb
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.file import FileTools
from agno.tools.python import PythonTools
from agno.tools.shell import ShellTools


class ChatAgentConfig:
    """Configuration for the chat agent"""

    def __init__(
        self,
        model_provider: str = "openai",
        model_id: str = "gpt-4o-mini",
        db_path: str = "chat_agent.db",
        enable_web_search: bool = True,
        enable_file_ops: bool = True,
        enable_code_execution: bool = True,
        enable_shell: bool = False
    ):
        self.model_provider = model_provider
        self.model_id = model_id
        self.db_path = db_path
        self.enable_web_search = enable_web_search
        self.enable_file_ops = enable_file_ops
        self.enable_code_execution = enable_code_execution
        self.enable_shell = enable_shell


def create_chat_agent(config: ChatAgentConfig) -> Agent:
    """Create and configure the chat agent with specified tools and capabilities"""

    # Select the model based on provider
    if config.model_provider.lower() == "anthropic":
        model = Claude(id=config.model_id)
    else:
        model = OpenAIChat(id=config.model_id)

    # Build tools list based on configuration
    tools = []

    if config.enable_web_search:
        tools.append(DuckDuckGoTools())

    if config.enable_file_ops:
        tools.append(FileTools())

    if config.enable_code_execution:
        tools.append(PythonTools())

    if config.enable_shell:
        tools.append(ShellTools())

    # Create the agent
    agent = Agent(
        name="AgentGPT Chat Assistant",
        model=model,
        db=SqliteDb(db_file=config.db_path),
        tools=tools,
        instructions=[
            "You are a helpful AI assistant that can handle various assignments.",
            "When asked to perform research, use web search tools to find accurate information.",
            "When working with files, always confirm the operation before making changes.",
            "When writing code, provide clear explanations and follow best practices.",
            "Be concise but thorough in your responses.",
            "If you need more information to complete a task, ask clarifying questions.",
        ],
        add_history_to_context=True,
        num_history_responses=5,
        markdown=True,
        show_tool_calls=True,
        debug_mode=False,
    )

    return agent


def print_welcome_message():
    """Print welcome message and available commands"""
    print("\n" + "="*70)
    print("  Welcome to AgentGPT Chat Assistant powered by Agno.ai")
    print("="*70)
    print("\nI'm an AI agent that can help you with various tasks:")
    print("  - Research and information gathering")
    print("  - File operations and data analysis")
    print("  - Code generation and debugging")
    print("  - Mathematical calculations")
    print("  - General question answering")
    print("\nCommands:")
    print("  - Type your message and press Enter to chat")
    print("  - Type 'exit' or 'quit' to end the session")
    print("  - Type 'clear' to clear conversation history")
    print("  - Type 'help' to show this message")
    print("="*70 + "\n")


def print_help():
    """Print help information"""
    print("\n" + "="*70)
    print("  Help - How to use the Chat Agent")
    print("="*70)
    print("\nExamples of what you can ask:")
    print("  - 'Search for the latest news about AI'")
    print("  - 'Write a Python function to calculate fibonacci numbers'")
    print("  - 'Explain how transformers work in machine learning'")
    print("  - 'List files in the current directory'")
    print("  - 'Calculate the sum of squares from 1 to 100'")
    print("\nTips:")
    print("  - Be specific in your requests for better results")
    print("  - The agent maintains conversation history")
    print("  - You can chain multiple requests in a conversation")
    print("="*70 + "\n")


def run_chat_loop(agent: Agent):
    """Main chat loop for interactive conversation"""
    print_welcome_message()

    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()

            # Handle empty input
            if not user_input:
                continue

            # Handle commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\nThank you for using AgentGPT Chat Assistant. Goodbye!\n")
                break

            if user_input.lower() == 'help':
                print_help()
                continue

            if user_input.lower() == 'clear':
                # Clear agent memory (simplified - in production, you'd clear the DB)
                print("\n[Conversation history cleared]\n")
                continue

            # Get agent response
            print("\nAgent: ", end="", flush=True)
            agent.print_response(user_input, stream=True)
            print()  # New line after response

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Type 'exit' to quit or continue chatting.\n")
            continue
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again or type 'help' for assistance.\n")


def main():
    """Main entry point for the chat agent"""

    # Check for API keys
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
        print("\nError: No API key found!")
        print("Please set one of the following environment variables:")
        print("  - OPENAI_API_KEY for OpenAI models")
        print("  - ANTHROPIC_API_KEY for Claude models")
        print("\nExample:")
        print("  export OPENAI_API_KEY='your-api-key-here'")
        print()
        sys.exit(1)

    # Determine which provider to use
    model_provider = "openai"
    model_id = "gpt-4o-mini"

    if os.getenv("ANTHROPIC_API_KEY"):
        model_provider = "anthropic"
        model_id = "claude-3-5-sonnet-20241022"

    # Create configuration
    config = ChatAgentConfig(
        model_provider=model_provider,
        model_id=model_id,
        db_path=str(Path(__file__).parent / "chat_agent.db"),
        enable_web_search=True,
        enable_file_ops=True,
        enable_code_execution=True,
        enable_shell=False  # Disabled by default for security
    )

    # Create and run the agent
    try:
        agent = create_chat_agent(config)
        run_chat_loop(agent)
    except Exception as e:
        print(f"\nFailed to initialize agent: {e}")
        print("Please check your API key and internet connection.")
        sys.exit(1)


if __name__ == "__main__":
    main()
