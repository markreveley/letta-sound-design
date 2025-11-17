"""
Letta Tool-Using Agent
Demonstrates Letta's built-in tool/function system.
"""
import os
from letta import create_client
from letta.schemas.llm_config import LLMConfig
from letta.schemas.embedding_config import EmbeddingConfig
from datetime import datetime

def main():
    client = create_client()
    
    # Define custom tools as Python functions
    def get_weather(location: str) -> str:
        """Get weather for a location"""
        return f"The weather in {location} is sunny and 72°F"
    
    def calculate(expression: str) -> str:
        """Evaluate a mathematical expression"""
        try:
            result = eval(expression)
            return str(result)
        except Exception as e:
            return f"Error: {str(e)}"
    
    # Create tools in Letta
    weather_tool = client.create_tool(get_weather, tags=["weather"])
    calc_tool = client.create_tool(calculate, tags=["math"])
    
    # Configure LLM
    llm_config = LLMConfig(
        model="gpt-4",
        model_endpoint_type="openai",
        model_endpoint="https://api.openai.com/v1"
    )
    
    embedding_config = EmbeddingConfig(
        embedding_endpoint_type="openai",
        embedding_endpoint="https://api.openai.com/v1",
        embedding_model="text-embedding-ada-002"
    )
    
    # Create agent with tools
    agent_state = client.create_agent(
        name="tool_agent",
        llm_config=llm_config,
        embedding_config=embedding_config,
        tool_ids=[weather_tool.id, calc_tool.id]
    )
    
    # Send message that requires tools
    response = client.user_message(
        agent_id=agent_state.id,
        message="What's the weather in San Francisco and what's 15 * 23?"
    )
    
    # Print responses
    for message in response.messages:
        if message.message_type == "assistant_message":
            print(f"Agent: {message.text}")
    
    # Cleanup
    client.delete_agent(agent_state.id)
    client.delete_tool(weather_tool.id)
    client.delete_tool(calc_tool.id)

if __name__ == "__main__":
    main()
