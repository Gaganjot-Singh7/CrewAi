from crewai import Task,Crew
from tools import youtube_search_tool
from agent import research_agent

embedder_config_ollama={
        "provider": "ollama",
        "config": {
            "model": "embeddinggemma:300m",             
        }}

task = Task(
    description='Find and summarize the vedio ',
    expected_output='A bullet list summary of the top 5 most important AI news',
    agent=research_agent,
    tools=[youtube_search_tool]
)

# Execute the crew
crew = Crew(
    agents=[research_agent],
    tasks=[task],
    verbose=True,
    embedder=embedder_config_ollama,
)

result = crew.kickoff(inputs={"youtube_video_url": "https://www.youtube.com/watch?v=UV81LAb3x2g&ab_channel=KrishNaik"})

# Accessing the task output
task_output = task.output

print(f"Task Description: {task_output.description}")
print(f"Task Summary: {task_output.summary}")
print(f"Raw Output: {task_output.raw}")
if task_output.json_dict:
    print(f"JSON Output: {json.dumps(task_output.json_dict, indent=2)}")
if task_output.pydantic:
    print(f"Pydantic Output: {task_output.pydantic}")