from langchain.agents import create_agent
from langchain_ollama import ChatOllama
import os
from tools import get_local_time, get_local_date

MODEL = "cogito:3b"
OLLAMA_HOST = (
    os.getenv("OlLAMA_HOST")
    if os.getenv("OLLAMA_HOST") is not None
    else "http://oryn.local:11434"
)

llm = ChatOllama(
    model=MODEL,
    base_url="http://oryn.local:11434",
)

agent = create_agent(
    model=llm, system_prompt="You a helpful assistant", tools=[get_local_time, get_local_date]
)
