"""
CrewAI Hello World
Demonstrates CrewAI's single-agent task pattern.
"""
import os
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI

def main():
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4-turbo-preview",
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create an agent
    agent = Agent(
        role="Assistant",
        goal="Provide helpful responses",
        backstory="You are a friendly AI assistant.",
        llm=llm,
        verbose=False
    )
    
    # Create a task
    task = Task(
        description="Introduce yourself in one sentence.",
        agent=agent,
        expected_output="A one-sentence introduction"
    )
    
    # Create a crew and execute
    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=False
    )
    
    result = crew.kickoff()
    print(f"Agent: {result}")

if __name__ == "__main__":
    main()
