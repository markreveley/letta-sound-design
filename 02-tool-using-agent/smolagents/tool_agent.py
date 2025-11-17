"""
smolagents Tool-Using Agent
HuggingFace smolagents with custom tools.
"""
import os
from smolagents import CodeAgent, HfApiModel, tool
from datetime import datetime

# Define tools using decorators
@tool
def get_weather(location: str) -> str:
    """Get the current weather for a location
    
    Args:
        location: The city and state, e.g. San Francisco, CA
    """
    return f"The weather in {location} is sunny and 72°F"

@tool
def calculate(expression: str) -> str:
    """Perform a mathematical calculation
    
    Args:
        expression: The mathematical expression to evaluate
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def get_current_time() -> str:
    """Get the current date and time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def main():
    # Initialize model
    model = HfApiModel(token=os.getenv("HF_TOKEN"))
    
    # Create agent with tools
    agent = CodeAgent(
        tools=[get_weather, calculate, get_current_time],
        model=model,
        max_steps=5
    )
    
    # Run agent with a query that requires tools
    result = agent.run(
        "What's the weather in San Francisco and what's 15 * 23?"
    )
    
    print(f"Agent: {result}")

if __name__ == "__main__":
    main()
