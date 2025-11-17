"""
LlamaIndex Hello World
Demonstrates LlamaIndex's query engine pattern.
"""
import os
from llama_index.core import Settings
from llama_index.llms.openai import OpenAI
from llama_index.core.llms import ChatMessage

def main():
    # Configure LlamaIndex settings
    Settings.llm = OpenAI(
        model="gpt-4-turbo-preview",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.7
    )
    
    # Create a simple chat
    messages = [
        ChatMessage(role="system", content="You are a helpful assistant."),
        ChatMessage(role="user", content="Hello! Introduce yourself in one sentence.")
    ]
    
    # Get response
    response = Settings.llm.chat(messages)
    
    print(f"Agent: {response.message.content}")

if __name__ == "__main__":
    main()
