import os
from crewai import Agent, Task, Crew, Process
from crewai import LLM
from crewai_tools import WebsiteSearchTool
from dotenv import load_dotenv

load_dotenv()

webSearch = WebsiteSearchTool()

ollama_llm = LLM(
    model="ollama/gemma4",                 # prefix MUST be "ollama/"
    base_url="http://localhost:11434",
)

# Attributes:
    # agent_executor: An instance of the CrewAgentExecutor class.
    # role: The role of the agent.
    # goal: The objective of the agent.
    # backstory: The backstory of the agent.
    # llm: The language model that will run the agent.
    # max_iter: Maximum number of iterations for an agent to execute a task.
    # memory: Whether the agent should have memory or not.
    # max_rpm: Maximum number of requests per minute for the agent execution to be respected.
    # verbose: Whether the agent execution should be in verbose mode.
    # allow_delegation: Whether the agent is allowed to delegate tasks to other agents.
    # tools: Tools at agents disposal

researcher = Agent(
    role = "Senior Research Analyst (AI)",
    goal = "Uncover latest news on the AI {topic}",
    max_iter = 3,
    backstory = "You are expert analyst in AI and known for breaking / finding ground breaking research.",
    tools = [webSearch],
    verbose=True,
    allow_delegation = False,
)

writer = Agent(
    role = "Technical Content Writer",
    goal = "Your goal is to produce articles based on the inputs provided on AI {topic}",
    max_iter = 3,
    backstory = "You are expert content writer in field of AI and known for writing simple, interesting & catchy articles for your viewers / bloggers.",
    verbose=True,
    allow_delegation = False,
)

reviewer = Agent(
    role = "Expert Reviewer of Technical Content",
    goal = "Review & approve the articles provided by Writer.",
    max_iter = 3,
    backstory = "You are an expert reviewer of the content produced & known for checking all articles thorougly before approving.",
    verbose=True,
    allow_delegation = False,
    llm=ollama_llm
)

# 2. Define Tasks for the agents
task1 = Task(
  description='Conduct a comprehensive analysis of {topic}.',
  expected_output='A full report on the latest 3 trends.',
  agent=researcher
)

task2 = Task(
  description='Using the insights provided, write a blog post about {topic}.',
  expected_output='A 200-word blog post in markdown format.',
  agent=writer
)

task3 = Task(
    description='Review the blog post created & approve on {topic}',
    expected_output='Approve the report if its around 200-words, factually correct & no grammetical mistakes.',
    agent=reviewer
)

crew = Crew(
    agents=[researcher, writer, reviewer],
    tasks=[task1, task2, task3],
    process=Process.sequential
)

result = crew.kickoff(inputs={'topic': 'Artificial Intelligence in 2026'})
print(result)