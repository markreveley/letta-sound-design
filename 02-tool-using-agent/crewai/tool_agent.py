"""
CrewAI Tool-Using Agent
Demonstrates CrewAI tools integration.
"""
import os
from crewai import Agent, Task, Crew
from crewai_tools import tool
from langchain_openai import ChatOpenAI
from datetime import datetime

# Define tools
@tool("Weather Tool")
def get_weather(location: str) -> str:
    """Get the current weather for a location"""
    return f"The weather in {location} is sunny and 72°F"

@tool("Calculator Tool")
def calculate(expression: str) -> str:
    """Perform a mathematical calculation"""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4-turbo-preview",
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create agent with tools
    agent = Agent(
        role="Information Assistant",
        goal="Provide accurate information using available tools",
        backstory="You are an AI assistant with access to weather and calculation tools.",
        tools=[get_weather, calculate],
        llm=llm,
        verbose=True
    )
    
    # Create task
    task = Task(
        description="Find out the weather in San Francisco and calculate 15 * 23",
        agent=agent,
        expected_output="Weather information and calculation result"
    )
    
    # Create and execute crew
    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True
    )
    
    result = crew.kickoff()
    print(f"\nAgent: {result}")

if __name__ == "__main__":
    main()
