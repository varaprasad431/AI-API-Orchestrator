from pydantic import BaseModel

class AnalyzeRequest(BaseModel):
    text: str
    language: str = "en"
    max_tokens: int = 100


class AnalyzeResponse(BaseModel):
    summary: str
    word_count: int
    language: str