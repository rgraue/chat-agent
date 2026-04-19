from agent import agent
from fastapi import FastAPI, responses
import uvicorn
from utils import log_chunk
from pydantic import BaseModel
from langchain.messages import AIMessage
import uuid

api = FastAPI()


class ChatRequest(BaseModel):
    role: str
    content: str


@api.post("/chat", response_class=responses.StreamingResponse)
async def chat(body: ChatRequest):
    trace = uuid.uuid4()
    print(f"{trace}::INPUT::{body}")
    for chunk in agent.stream(
        {"messages": [body.model_dump()]}, stream_mode="messages"
    ):
        log_chunk(chunk, trace)
        if isinstance(chunk[0], AIMessage):
            yield chunk[0].content


def run_server():
    uvicorn.run(api, host='0.0.0.0')
