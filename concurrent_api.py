from fastapi import FastAPI
import httpx
import asyncio
import time

app = FastAPI()


# 1. Sequential helper function

async def fetch_sequential(client, urls):
    results = []

    for url in urls:
        response = await client.get(url)

        # Raise exception for HTTP errors (4xx, 5xx)
        response.raise_for_status()

        results.append(response.json())

    return results


# 2. Concurrent helper function

async def fetch_concurrent(client, urls):

    responses = await asyncio.gather(
        *(client.get(url) for url in urls)
    )

    results = []

    for response in responses:
        response.raise_for_status()
        results.append(response.json())

    return results


# 3. URLs

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]


# 4. Sequential endpoint

@app.get('/sequential')
async def sequential_endpoint():

    async with httpx.AsyncClient() as client:
        start = time.perf_counter()

        results = await fetch_sequential(client, urls)

        elapsed = time.perf_counter() - start

    return {
        "execution": "sequential",
        "latency_seconds": round(elapsed, 4),
        "results": results
    }


# 5. Concurrent endpoint

@app.get('/concurrent')
async def concurrent_endpoint():

    async with httpx.AsyncClient() as client:
        start = time.perf_counter()

        results = await fetch_concurrent(client, urls)

        elapsed = time.perf_counter() - start

    return {
        "execution": "concurrent",
        "latency_seconds": round(elapsed, 4),
        "results": results
    }
    
## OUTPUT :

## "execution": "sequential",
## "latency_seconds": 0.4778  (result not included)

## "execution": "concurrent",
## "latency_seconds": 0.5305   (result not included)

## Concurrent is 11% slower than sequential