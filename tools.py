from crewai_tools import YoutubeVideoSearchTool
from crewai import LLM

# embedder_config_ollama={
#         "provider": "ollama",
#         "config": {
#             "model": "embeddinggemma:300m",             
#         }}

youtube_search_tool = YoutubeVideoSearchTool(
    # llm=LLM(model="ollama/phi:latest", base_url="http://localhost:11434"),
    # embedder=embedder_config_ollama

     config=dict(
            llm=dict(
                provider="ollama",
                config=dict(
                    model="phi:latest", # Or your preferred Ollama LLM for summarization
                ),
            ),
            embedder=dict(
                provider="ollama",
                config=dict(
                    model="embeddinggemma:300m", # Specify your Ollama embedding model
                    # task_type="retrieval_document", # Optional: depending on your model and use case
                ),
            ),
        )


)