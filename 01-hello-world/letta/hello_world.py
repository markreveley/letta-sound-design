"""
Letta Hello World
Demonstrates Letta's stateful agent with minimal configuration.
"""
import os
from letta import create_client
from letta.schemas.llm_config import LLMConfig
from letta.schemas.embedding_config import EmbeddingConfig

def main():
    # Create a Letta client
    client = create_client()
    
    # Configure LLM
    llm_config = LLMConfig(
        model="gpt-4",
        model_endpoint_type="openai",
        model_endpoint="https://api.openai.com/v1",
        context_window=8192
    )
    
    # Configure embeddings
    embedding_config = EmbeddingConfig(
        embedding_endpoint_type="openai",
        embedding_endpoint="https://api.openai.com/v1",
        embedding_model="text-embedding-ada-002",
        embedding_dim=1536,
        embedding_chunk_size=300
    )
    
    # Create an agent
    agent_state = client.create_agent(
        name="hello_world_agent",
        llm_config=llm_config,
        embedding_config=embedding_config
    )
    
    # Send a message
    response = client.user_message(
        agent_id=agent_state.id,
        message="Hello! Introduce yourself in one sentence."
    )
    
    # Print the agent's response
    for message in response.messages:
        if message.message_type == "assistant_message":
            print(f"Agent: {message.text}")
            break
    
    # Clean up - delete the agent
    client.delete_agent(agent_state.id)

if __name__ == "__main__":
    main()
