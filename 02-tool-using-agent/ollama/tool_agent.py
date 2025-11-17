"""
Ollama Tool-Using Agent
Note: Tool/function calling support varies by Ollama model.
This example shows the pattern, but may require specific models.
"""
import os
import requests
import json
from datetime import datetime

# Define tools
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

def main():
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model = os.getenv("OLLAMA_MODEL", "llama3.2")
    
    # Note: Not all Ollama models support function calling
    # This is a simplified example
    url = f"{base_url}/api/chat"
    
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. When you need information, describe what you need clearly."
        },
        {
            "role": "user",
            "content": "What's the weather in San Francisco and what's 15 * 23?"
        }
    ]
    
    payload = {
        "model": model,
        "messages": messages,
        "stream": False
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        message = result["message"]["content"]
        print(f"Agent: {message}")
        print("\nNote: Ollama's function calling support varies by model.")
        print("For full tool support, consider using models that support function calling.")
    else:
        print(f"Error: {response.status_code}")

if __name__ == "__main__":
    main()
