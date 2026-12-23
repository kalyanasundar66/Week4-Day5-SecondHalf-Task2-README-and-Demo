
from fastapi import FastAPI

from app.core.config import APP_NAME

from app.api.routes import router


# Initialize FastAPI application
app = FastAPI(
    title=APP_NAME,
    description=(
        "AI-powered Resume Analyzer "
        "with Job Description Matching"
    ),
    version="1.0.0"
)


# Register API routes
app.include_router(router)


@app.get("/")
def home():
    """Welcome endpoint."""

    return {
        "message": "Welcome to AI Resume Analyzer",
        "status": "Application is running",
        "documentation": "/docs"
    }
