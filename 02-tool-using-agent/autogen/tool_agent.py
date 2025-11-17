"""
AutoGen Tool-Using Agent
Microsoft AutoGen with function registration.
"""
import os
from autogen import AssistantAgent, UserProxyAgent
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

def main():
    # Configure LLM
    llm_config = {
        "model": "gpt-4-turbo-preview",
        "api_key": os.getenv("OPENAI_API_KEY"),
        "functions": [
            {
                "name": "get_weather",
                "description": "Get the current weather for a location",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "The city and state, e.g. San Francisco, CA"
                        }
                    },
                    "required": ["location"]
                }
            },
            {
                "name": "calculate",
                "description": "Perform a mathematical calculation",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "The mathematical expression to evaluate"
                        }
                    },
                    "required": ["expression"]
                }
            }
        ]
    }
    
    # Create assistant agent
    assistant = AssistantAgent(
        name="assistant",
        llm_config=llm_config,
        system_message="You are a helpful AI assistant with access to tools."
    )
    
    # Create user proxy with function execution
    user_proxy = UserProxyAgent(
        name="user",
        human_input_mode="NEVER",
        max_consecutive_auto_reply=10,
        code_execution_config=False,
        function_map={
            "get_weather": get_weather,
            "calculate": calculate
        }
    )
    
    # Initiate conversation
    user_proxy.initiate_chat(
        assistant,
        message="What's the weather in San Francisco and what's 15 * 23?"
    )

if __name__ == "__main__":
    main()
