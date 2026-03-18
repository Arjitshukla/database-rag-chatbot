from fastapi import APIRouter

from app.core.config import settings
from app.schemas.chat_schema import HealthResponse
from app.services.vector_store import VectorStoreService

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="ok",
        version=settings.APP_VERSION,
        vector_store_loaded=VectorStoreService.is_loaded()
    )