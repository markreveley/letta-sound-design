"""
LangChain Tool-Using Agent
Demonstrates LangChain's tool and agent system.
"""
import os
from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_functions_agent, AgentExecutor
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from datetime import datetime

# Define tools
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
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4-turbo-preview",
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0
    )
    
    # Create tools list
    tools = [get_weather, calculate, get_current_time]
    
    # Create prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant with access to tools."),
        ("user", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ])
    
    # Create agent
    agent = create_openai_functions_agent(llm, tools, prompt)
    
    # Create agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True
    )
    
    # Run the agent
    result = agent_executor.invoke({
        "input": "What's the weather in San Francisco and what's 15 * 23?"
    })
    
    print(f"\nAgent: {result['output']}")

if __name__ == "__main__":
    main()
