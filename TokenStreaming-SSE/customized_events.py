import asyncio
from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse,ServerSentEvent 

app = FastAPI()

@app.get("/updates",response_class=EventSourceResponse)
async def updates() -> AsyncIterable[ServerSentEvent]:
    
    for i in range(1, 4):
        
        yield ServerSentEvent(
            data={'progress':i*25}, # data: automatically JSON Encoded
            event='progress', 
            id=str(i),
            retry=5000  # suggested reconnection delay (5 seconds = 5000 ms)
        )
        
        await asyncio.sleep(1)
        