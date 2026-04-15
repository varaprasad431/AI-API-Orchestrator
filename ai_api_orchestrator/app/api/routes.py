from fastapi import APIRouter
import asyncio
from app.models.schemas import AnalyzeRequest, AnalyzeResponse
from app.services.external_api import fetch_with_retry

router = APIRouter()

# simple health check endpoint
@router.get("/health")
async def health():
    return {"status": "OK"}

# aggregate endpoint that calls two external APIs concurrently and returns their results along with any errors
@router.get("/aggregate")
async def aggregate():
    url1 = "https://jsonplaceholder.typicode.com/posts/1"
    url2 = "https://jsonplaceholder.typicode.com/users/1"

    results = await asyncio.gather(
        fetch_with_retry(url1, "Post API"),
        fetch_with_retry(url2, "User API")
    )

    data = {}
    errors = []

    for i, result in enumerate(results):
        if result["error"]:
            errors.append(result["error"])
        else:
            data[f"api_{i+1}"] = result["data"]

    return {"data": data, "errors": errors}

#analyze endpoint that processes text and returns a summary and word count
@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    text = request.text

    summary = text[:50]
    word_count = len(text.split())

    return AnalyzeResponse(
        summary=summary,
        word_count=word_count,
        language=request.language
    )
