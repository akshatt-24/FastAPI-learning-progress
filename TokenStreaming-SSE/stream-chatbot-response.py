from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent
from pydantic import BaseModel
import asyncio

app = FastAPI()

class Prompt(BaseModel):
    text : str
    
@app.post("/chat/stream", response_class=EventSourceResponse)
async def chat(prompt : Prompt) -> AsyncIterable[ServerSentEvent]:
    words = prompt.text.split()
    
    for word in words:
        yield ServerSentEvent(
            data=word,
            event="token"
        )
        await asyncio.sleep(0.3)
        
    yield ServerSentEvent(
        raw_data="[DONE]",
        event="done"
    )