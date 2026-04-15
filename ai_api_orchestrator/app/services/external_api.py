import httpx
import asyncio

async def fetch_with_retry(url, name):
    retries = 3
    delay = 1

    async with httpx.AsyncClient(timeout=5.0) as client:
        for attempt in range(retries):
            try:
                response = await client.get(url)
                return {"data": response.json(), "error": None}

            except Exception as e:
                if attempt < retries - 1:
                    await asyncio.sleep(delay)
                    delay *= 2
                else:
                    return {"data": None, "error": f"{name} failed"}