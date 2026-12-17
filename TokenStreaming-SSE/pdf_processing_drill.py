from collections.abc import AsyncIterable
import asyncio

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent
from pydantic import BaseModel

app = FastAPI()

# # make a pydantic model 
# class PDF(BaseModel):
#     content : str
# Pydantic Model Not useful for now without a POST request 
    
@app.get("/process/stream", response_class=EventSourceResponse)
async def process_pdf() -> AsyncIterable[ServerSentEvent]:
        
    stages = [
        "Uploading",
        "Extracting",
        "Cleaning",
        "Analyzing",
        "generating report",
    ]
    
    for i,stage in enumerate(stages, start=1):
        yield ServerSentEvent(
            data= {"stage": stage, "progress": 20 * i},
            event="progress",
            id= str(i),
            retry=2000
        )
        
        await asyncio.sleep(1)
    
    yield ServerSentEvent(
        data = {"status" : "Success"},
        event = "complete",
        id="6"
    )
        