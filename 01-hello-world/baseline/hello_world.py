"""
Baseline Hello World - Raw OpenAI API
No framework, just direct API calls for comparison.
"""
import os
from openai import OpenAI

def main():
    # Initialize the OpenAI client
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Create a simple chat completion
    response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello! Introduce yourself in one sentence."}
        ],
        max_tokens=100
    )
    
    # Extract and print the response
    message = response.choices[0].message.content
    print(f"Agent: {message}")

if __name__ == "__main__":
    main()
