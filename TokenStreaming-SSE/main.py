import asyncio
from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse

app = FastAPI()

@app.get("/stream", response_class=EventSourceResponse)
async def stream_messages() -> AsyncIterable[str]:
    
    messages = [
        "Hello",
        "Welcome to FastAPI",
        "I am learning SSE"
    ]
    
    for message in messages:
        yield message
        await asyncio.sleep(1)

## using yield instead of return 

## return sends a final result and ends the function
## yield produces one item and pauses execution, allowing the next item to be produced later

## here , every yield produces another event in the stream