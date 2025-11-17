"""
LlamaIndex Tool-Using Agent
Demonstrates LlamaIndex function calling.
"""
import os
from llama_index.core.agent import ReActAgent
from llama_index.llms.openai import OpenAI
from llama_index.core.tools import FunctionTool
from datetime import datetime

# Define tool functions
def get_weather(location: str) -> str:
    """Get the current weather for a location"""
    return f"The weather in {location} is sunny and 72°F"

def calculate(expression: str) -> str:
    """Perform a mathematical calculation"""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

def get_current_time() -> str:
    """Get the current date and time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def main():
    # Initialize LLM
    llm = OpenAI(
        model="gpt-4-turbo-preview",
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create tools
    weather_tool = FunctionTool.from_defaults(fn=get_weather)
    calc_tool = FunctionTool.from_defaults(fn=calculate)
    time_tool = FunctionTool.from_defaults(fn=get_current_time)
    
    # Create agent
    agent = ReActAgent.from_tools(
        [weather_tool, calc_tool, time_tool],
        llm=llm,
        verbose=True
    )
    
    # Query the agent
    response = agent.chat(
        "What's the weather in San Francisco and what's 15 * 23?"
    )
    
    print(f"\nAgent: {response}")

if __name__ == "__main__":
    main()
