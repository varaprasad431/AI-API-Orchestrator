# AI API Orchestrator

## Features
- Async API calls
- Retry with exponential backoff
- Pydantic validation
- FastAPI endpoints

## Endpoints
- GET /health
- GET /aggregate
- POST /analyze

## Run
uvicorn app.main:app --reload