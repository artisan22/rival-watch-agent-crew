import os
from crewai import Agent, Task, Crew, Process
# from langchain_community.tools import SerperDevTool
from crewai_tools import SerperDevTool

# 1. Setup the Search Tool (The Agent's Eyes)
search_tool = SerperDevTool()

# 2. Define the Scout (The Researcher)
scout = Agent(
  role='Senior Market Scout',
  goal='Find the latest 3 product updates or news items for {company}',
  backstory="""You are a mercenary researcher. You find facts that others miss. 
  You are concise, accurate, and focus only on business impact.""",
  tools=[search_tool],
  allow_delegation=False,
  verbose=True # This lets you see the agent 'thinking' in the terminal
)

# 3. Define the Strategist (The Analyst)
strategist = Agent(
  role='Chief Strategy Officer',
  goal='Analyze the findings for {company} and provide a 3-point action plan.',
  backstory="""You take raw data and turn it into power. You look for 
  weaknesses and opportunities. Your tone is professional and sharp.""",
  allow_delegation=False,
  verbose=True
)

# 4. Define the Tasks
task_research = Task(
  description='Search the web for the latest news on {company}. Focus on new features or pricing.',
  expected_output='A bulleted list of the 3 most important recent updates.',
  agent=scout
)

task_analysis = Task(
  description='Based on the research, explain what this means for a competitor and give 3 recommendations.',
  expected_output='A strategic briefing formatted in Markdown.',
  agent=strategist
)

# 5. Assemble the Crew
crew = Crew(
  agents=[scout, strategist],
  tasks=[task_research, task_analysis],
  process=Process.sequential # The Scout goes first, then the Strategist
)

# 6. Kickoff the Mission
print("### MISSION STARTING ###")
result = crew.kickoff(inputs={'company': 'AWS'}) # Change 'AWS' to any company

print("\n\n########################")
print("## FINAL MERCENARY BRIEFING ##")
print("########################\n")
print(result)