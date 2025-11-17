"""
Baseline Hello World - Raw Anthropic API
Alternative baseline using Claude.
"""
import os
from anthropic import Anthropic

def main():
    # Initialize the Anthropic client
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    # Create a message
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=100,
        messages=[
            {"role": "user", "content": "Hello! Introduce yourself in one sentence."}
        ]
    )
    
    # Extract and print the response
    response_text = message.content[0].text
    print(f"Agent: {response_text}")

if __name__ == "__main__":
    main()
