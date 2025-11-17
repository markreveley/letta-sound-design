"""
CrewAI Multi-Agent System
Demonstrates a team of agents working together on a research task.
"""
import os
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI

def main():
    llm = ChatOpenAI(model="gpt-4-turbo-preview", api_key=os.getenv("OPENAI_API_KEY"))
    
    # Create specialized agents
    researcher = Agent(
        role="Research Specialist",
        goal="Gather comprehensive information on topics",
        backstory="You are an expert at finding and synthesizing information.",
        llm=llm,
        verbose=True
    )
    
    analyst = Agent(
        role="Data Analyst",
        goal="Analyze information and extract insights",
        backstory="You excel at finding patterns and drawing conclusions.",
        llm=llm,
        verbose=True
    )
    
    writer = Agent(
        role="Technical Writer",
        goal="Create clear, comprehensive documentation",
        backstory="You are skilled at explaining complex topics clearly.",
        llm=llm,
        verbose=True
    )
    
    # Create tasks
    research_task = Task(
        description="Research the key features of Python's asyncio library",
        agent=researcher,
        expected_output="A comprehensive overview of asyncio features"
    )
    
    analysis_task = Task(
        description="Analyze the research and identify the most important concepts",
        agent=analyst,
        expected_output="Key insights and important concepts",
        context=[research_task]
    )
    
    writing_task = Task(
        description="Write a brief tutorial based on the analysis",
        agent=writer,
        expected_output="A concise tutorial document",
        context=[research_task, analysis_task]
    )
    
    # Create crew
    crew = Crew(
        agents=[researcher, analyst, writer],
        tasks=[research_task, analysis_task, writing_task],
        verbose=True
    )
    
    # Execute
    result = crew.kickoff()
    print(f"\n\nFinal Result:\n{result}")

if __name__ == "__main__":
    main()
