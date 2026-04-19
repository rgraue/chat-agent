import json
from langchain.messages import AIMessage, HumanMessage
from uuid import UUID


def extract_ai_content(input: dict):
    try:
        if input.type == "ai":
            return json.loads(input.content)
    except:
        print(f"Unable to serialize {input}")
        return ""


def log_chunk(chunk: tuple, trace: UUID):
    message = chunk[0]
    meta = chunk[1]

    if isinstance(message, AIMessage):
        print(f"{trace}::AI MESSAGE::{message.content.strip()} - {message.tool_calls}")
    if isinstance(message, HumanMessage):
        print(f"{trace}::HUMAN MESSAGE::{message.content.strip()}")
