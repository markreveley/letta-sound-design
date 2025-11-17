"""
Baseline Memory Agent - Manual conversation history management
"""
import os
from openai import OpenAI

def main():
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Manual conversation history
    conversation_history = [
        {"role": "system", "content": "You are a helpful assistant with memory."}
    ]
    
    # Multi-turn conversation
    user_messages = [
        "My name is Alice and I love Python programming.",
        "What's my name?",
        "What programming language do I like?"
    ]
    
    for user_msg in user_messages:
        print(f"User: {user_msg}")
        conversation_history.append({"role": "user", "content": user_msg})
        
        response = client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=conversation_history
        )
        
        assistant_msg = response.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": assistant_msg})
        print(f"Agent: {assistant_msg}\n")

if __name__ == "__main__":
    main()
