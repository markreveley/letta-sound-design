"""
AutoGen Multi-Agent System
Two agents collaborating on a problem.
"""
import os
from autogen import AssistantAgent, UserProxyAgent, GroupChat, GroupChatManager

def main():
    llm_config = {
        "model": "gpt-4-turbo-preview",
        "api_key": os.getenv("OPENAI_API_KEY")
    }
    
    # Create specialized agents
    researcher = AssistantAgent(
        name="Researcher",
        system_message="You are a research specialist. Gather information on topics.",
        llm_config=llm_config
    )
    
    analyst = AssistantAgent(
        name="Analyst",
        system_message="You are a data analyst. Analyze information and extract insights.",
        llm_config=llm_config
    )
    
    user_proxy = UserProxyAgent(
        name="User",
        human_input_mode="NEVER",
        max_consecutive_auto_reply=10,
        code_execution_config=False
    )
    
    # Create group chat
    groupchat = GroupChat(
        agents=[user_proxy, researcher, analyst],
        messages=[],
        max_round=6
    )
    
    manager = GroupChatManager(groupchat=groupchat, llm_config=llm_config)
    
    # Start conversation
    user_proxy.initiate_chat(
        manager,
        message="Research Python's asyncio library and analyze its key features."
    )

if __name__ == "__main__":
    main()
