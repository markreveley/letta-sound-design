"""
LlamaIndex Memory Agent - Chat memory
"""
import os
from llama_index.core.memory import ChatMemoryBuffer
from llama_index.core.agent import ReActAgent
from llama_index.llms.openai import OpenAI

def main():
    llm = OpenAI(model="gpt-4-turbo-preview", api_key=os.getenv("OPENAI_API_KEY"))
    memory = ChatMemoryBuffer.from_defaults(token_limit=3000)
    
    agent = ReActAgent.from_tools([], llm=llm, memory=memory, verbose=True)
    
    messages = [
        "My name is Alice and I love Python programming.",
        "What's my name?",
        "What programming language do I like?"
    ]
    
    for msg in messages:
        print(f"User: {msg}")
        response = agent.chat(msg)
        print(f"Agent: {response}\n")

if __name__ == "__main__":
    main()
