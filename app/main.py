import os
import sys
from pathlib import Path

from fastapi import FastAPI

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.api.routes import router

app = FastAPI(
    title="SHL Assessment Recommendation Agent",
    description="Conversational RAG Agent for SHL Assessment Selection",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "SHL Assessment Agent is running"
    }