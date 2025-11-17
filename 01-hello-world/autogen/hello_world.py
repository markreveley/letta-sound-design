"""
AutoGen Hello World
Microsoft's conversational agent framework.
"""
import os
from autogen import AssistantAgent, UserProxyAgent

def main():
    # Configure LLM
    llm_config = {
        "model": "gpt-4-turbo-preview",
        "api_key": os.getenv("OPENAI_API_KEY"),
        "temperature": 0.7
    }
    
    # Create an assistant agent
    assistant = AssistantAgent(
        name="assistant",
        llm_config=llm_config,
        system_message="You are a helpful AI assistant."
    )
    
    # Create a user proxy (simulates user interaction)
    user_proxy = UserProxyAgent(
        name="user",
        human_input_mode="NEVER",  # No human input for this simple example
        max_consecutive_auto_reply=1,
        code_execution_config=False
    )
    
    # Initiate conversation
    user_proxy.initiate_chat(
        assistant,
        message="Hello! Introduce yourself in one sentence."
    )

if __name__ == "__main__":
    main()
