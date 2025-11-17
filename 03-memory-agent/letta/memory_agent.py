"""
Letta Memory Agent - Built-in persistent memory
"""
import os
from letta import create_client
from letta.schemas.llm_config import LLMConfig
from letta.schemas.embedding_config import EmbeddingConfig

def main():
    client = create_client()
    
    # Letta has built-in memory management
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
    
    agent_state = client.create_agent(
        name="memory_agent",
        llm_config=llm_config,
        embedding_config=embedding_config
    )
    
    # Multi-turn conversation - memory is automatic
    messages = [
        "My name is Alice and I love Python programming.",
        "What's my name?",
        "What programming language do I like?"
    ]
    
    for msg in messages:
        print(f"User: {msg}")
        response = client.user_message(agent_id=agent_state.id, message=msg)
        
        for message in response.messages:
            if message.message_type == "assistant_message":
                print(f"Agent: {message.text}\n")
                break
    
    client.delete_agent(agent_state.id)

if __name__ == "__main__":
    main()
