from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.core.config import settings
from app.api.documents import router as documents_router

app = FastAPI(
    title=settings.app_name,
    description="AI-powered document processing and analysis platform",
    version="1.0.0",
    debug=settings.debug,
)

app.include_router(auth_router)
app.include_router(documents_router)


@app.get("/")
async def root():
    return {
        "message": settings.app_name,
        "status": "running",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
