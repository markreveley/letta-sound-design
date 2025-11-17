"""
smolagents Hello World
HuggingFace's lightweight agent framework.
"""
import os
from smolagents import CodeAgent, HfApiModel

def main():
    # Initialize the model
    model = HfApiModel(token=os.getenv("HF_TOKEN"))
    
    # Create a simple agent (no tools for hello world)
    agent = CodeAgent(
        tools=[],
        model=model,
        max_steps=1
    )
    
    # Run the agent with a simple prompt
    result = agent.run("Hello! Introduce yourself in one sentence.")
    
    print(f"Agent: {result}")

if __name__ == "__main__":
    main()
