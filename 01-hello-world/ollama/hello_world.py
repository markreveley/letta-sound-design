"""
Ollama Hello World
Local LLM execution without API keys.
"""
import requests
import json
import os

def main():
    # Ollama API endpoint
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model = os.getenv("OLLAMA_MODEL", "llama3.2")
    
    # Create the request
    url = f"{base_url}/api/chat"
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Hello! Introduce yourself in one sentence."
            }
        ],
        "stream": False
    }
    
    # Make the request
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        message = result["message"]["content"]
        print(f"Agent: {message}")
    else:
        print(f"Error: {response.status_code}")
        print(f"Make sure Ollama is running: ollama serve")

if __name__ == "__main__":
    main()
