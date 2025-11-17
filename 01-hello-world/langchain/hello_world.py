"""
LangChain Hello World
Demonstrates LangChain's simplest possible agent.
"""
import os
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

def main():
    # Initialize the LLM
    llm = ChatOpenAI(
        model="gpt-4-turbo-preview",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.7
    )
    
    # Create messages
    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content="Hello! Introduce yourself in one sentence.")
    ]
    
    # Get response
    response = llm.invoke(messages)
    
    print(f"Agent: {response.content}")

if __name__ == "__main__":
    main()
