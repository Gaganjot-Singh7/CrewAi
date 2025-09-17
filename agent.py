from crewai import Agent,LLM
from tools import youtube_search_tool


# Add tools to agent
# research_agent = Agent({
#     "role":"AI Technology Researcher",
#     "goal":"Research the latest AI developments",
#     "memory":True, 
#     "llm":LLM(model="ollama/phi:latest", base_url="http://localhost:11434"),
#     "respect_context_window":True,
#     "tools":[youtube_search_tool],
#     "verbose":True
# }
# )

# Add tools to agent
research_agent = Agent(
    role="AI Technology Researcher",
    goal="Research the latest AI developments",
    memory=True, 
    backstory="You are an expert researcher, skilled in finding and summarizing recent developments in AI using online tools and sources.",
    llm=LLM(model="ollama/phi:latest", base_url="http://localhost:11434"),
    respect_context_window=True,
    tools=[youtube_search_tool],
    verbose=True
)